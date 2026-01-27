from PySide6.QtWidgets import QApplication, QWidget,QMessageBox,QTextEdit,QMainWindow
from Ui_Smart_Car_Window import Ui_Form
from PySide6.QtCore import QThread,Signal,Qt,QTimer
from PySide6.QtGui import QTextCharFormat,QTextCursor,QPixmap,QImage,QColor
from window_img_test import update_window_degree,RealGlassTopLeftEllipse
from PySide6.QtUiTools import QUiLoader
import serial # 串口通信核心库
import serial.tools.list_ports # 枚举串口
import sys
import threading # 串口接收线程
import time
import binascii # 16进制转换

# 定义车窗监控数据结构（用于解析后传递数据）
class WindowMonitorData:
    def __init__(self):
        # 控制模式/电机模式/选中电机
        self.ctrl_mode = 0        # 控制模式(0-2)
        self.motor_mode = 0       # 电机模式(0-1)
        self.selected_motor = 0   # 选中电机(1-4)
        # 传感器状态
        self.rain_detected = False# 雨水检测
        self.infrared_states = [False]*4 # 红外1-4状态
        # 车窗开度
        self.window_percent = [0]*4 # 车窗1-4开度百分比
        # 时间戳/校验相关
        self.timestamp = 0        # 系统时间戳(16位)
        self.crc_ok = False       # CRC校验结果
        

class MyWindow(QWidget,Ui_Form):
    recv_signal=Signal(str)# 自定义信号，用于接收线程与主线程通信
    window_monitor_signal=Signal(WindowMonitorData)# 车窗监控数据传递信号

    def __init__(self):
        super().__init__()
        self.setupUi(self)
        self.setWindowTitle('智能车窗控制系统-小蓝')

        # 串口相关初始化
        self.serial_port=None #串口对象
        self.is_serial_open=False #串口是否打开
        self.rec_thread=None #接收数据线程
        self.is_recv_thread_runing=False #接收线程运行标志

        # 车窗监控串口初始化
        self.window_serial_port = None        # 车窗监控串口对象
        self.is_window_serial_open = False   # 车窗监控串口是否打开
        self.window_rec_thread = None        # 车窗监控接收线程
        self.is_window_rec_running = False   # 车窗监控线程运行标志

        # 定时发送相关初始化
        self.timer_send=QTimer(self) #定时发送定时器
        self.timer_send.timeout.connect(self.send_data) #定时器触发发送数据

        # 初始化UI控件
        self.init_ui()
        # 绑定自定义信号
        self.recv_signal.connect(self.update_recv_text)
        self.window_monitor_signal.connect(self.update_window_monitor_ui)


    def init_ui(self):
        '''填充串口参数下拉框'''
        # 波特率
        self.comboBox_Baud.addItems(['9600','19200','38400','57600','115200'])
        self.comboBox_Baud.setCurrentText('9600')
        # 停止位
        self.comboBox_Stop.addItems(['1','1.5','2'])
        self.comboBox_Stop.setCurrentText('1')
        # 数据位
        self.comboBox_Data.addItems(['5','6','7','8'])
        self.comboBox_Data.setCurrentText('8')
        # 校验位
        self.comboBox_Check.addItems(['无','奇校验','偶校验','标记','空格'])
        self.comboBox_Check.setCurrentText('无')
        # 枚举并填充可用串口列表
        self.refresh_com_list()

        '''绑定按钮，控件事件'''
        # 打开/关闭串口按钮
        self.pushButton_Open.clicked.connect(self.toggle_serial)
        # 清空接收/发送框
        self.pushButton_SendClear.clicked.connect(lambda:self.textEdit_Send.clear())
        self.pushButton_Clear.clicked.connect(lambda:self.textEdit_Recive.clear())
        # 发送数据按钮
        self.pushButton_Send.clicked.connect(self.send_data)
        # 定时发送勾选框
        self.checkBox_TimeSend.stateChanged.connect(self.toggle_time_send)
        # DTR/RT勾选框
        self.checkBox_DTR.stateChanged.connect(self.set_dtr)
        self.checkBox_RTS.stateChanged.connect(self.set_rts)

        '''车窗监控UI初始化'''
        #填充车窗监控串口参数
        self.init_window_serial_ui()
        #绑定车窗监控按钮/控件事件
        self.pushButton_WindowOpen.clicked.connect(self.toggle_window_serial)
        self.pushButton_WindowDataClear.clicked.connect(lambda:self.textEdit_WindowData.clear())
        self.pushButton_ClearWarning.clicked.connect(lambda:self.textEdit_Warning.clear())

        '''替换车窗label为自定义玻璃效果控件'''
        window_label_names = [
        "label_window1_img",  # 主驾车窗
        "label_window2_img",  # 副驾车窗
        "label_window3_img",  # 后排左车窗
        "label_window4_img"   # 后排右车窗
        ]
        self.window_labels = []  # 保存自定义Label实例，方便后续更新

        for label_name in window_label_names:
            original_label = getattr(self, label_name, None)
            if original_label:
                # 清空原有文本，设置透明背景（避免遮挡玻璃效果）
                original_label.setText("")
                original_label.setStyleSheet("background-color: transparent;")
                # 将普通Label替换为自定义的玻璃效果Label
                original_label.__class__ = RealGlassTopLeftEllipse
                self.window_labels.append(original_label)
                # 初始化开度为0（全关状态）
                update_window_degree(original_label, 0)

    def init_window_serial_ui(self):
        '''初始化车窗监控串口按钮参数下拉框'''
        #填充串口列表
        self.refresh_window_com_list()
        #与串口参数相同
        self.comboBox_WindowBaud.addItems(['9600','19200','38400','57600','115200'])
        self.comboBox_WindowBaud.setCurrentText('9600')
        self.comboBox_WindowStop.addItems(['1','1.5','2'])
        self.comboBox_WindowStop.setCurrentText('1')
        self.comboBox_WindowData.addItems(['5','6','7','8'])
        self.comboBox_WindowData.setCurrentText('8')
        self.comboBox_WindowCheck.addItems(['无','奇校验','偶校验','标记','空格'])
        self.comboBox_WindowCheck.setCurrentText('无')
    
    def refresh_window_com_list(self):
        self.comboBox_Window_Com.clear()
        ports = serial.tools.list_ports.comports()
        for port in ports:
            self.comboBox_Window_Com.addItem(port.device)

    def toggle_window_serial(self):#车窗监控串口核心逻辑
        if not self.is_window_serial_open:
            try:
                #获取车窗监控串口参数
                com_name=self.comboBox_Window_Com.currentText()
                baud_rate=int(self.comboBox_WindowBaud.currentText())
                stop_bits=float(self.comboBox_WindowStop.currentText())
                 # 转换停止位为serial库参数
                if stop_bits == 1:
                    stop_bits = serial.STOPBITS_ONE
                elif stop_bits == 1.5:
                    stop_bits = serial.STOPBITS_ONE_POINT_FIVE
                elif stop_bits == 2:
                    stop_bits = serial.STOPBITS_TWO
                data_bits = int(self.comboBox_WindowData.currentText())
                parity = self.get_check_parity() # 复用原校验位转换函数

                self.window_serial_port=serial.Serial(
                    port=com_name,
                    baudrate=baud_rate,
                    bytesize=data_bits,
                    stopbits=stop_bits,
                    parity=parity,
                    timeout=0.1
                )

                 # 3. 启动车窗监控接收线程
                self.is_window_rec_running = True
                self.window_rec_thread = threading.Thread(target=self.window_recv_data)
                self.window_rec_thread.start()

                # 4. 更新状态和UI
                self.is_window_serial_open = True
                self.pushButton_WindowOpen.setText('停止监控')
                # 禁用车窗串口参数修改
                self.comboBox_Window_Com.setEnabled(False)
                self.comboBox_WindowBaud.setEnabled(False)
                self.comboBox_WindowStop.setEnabled(False)
                self.comboBox_WindowData.setEnabled(False)
                self.comboBox_WindowCheck.setEnabled(False)
                QMessageBox.information(self,'成功','已打开车窗监控')
            
            except Exception as e:
                QMessageBox.critical(self,'错误',f'车窗监控串口打开失败:\n{str(e)}')
                self.is_window_serial_open = False
                self.window_serial_port = None
        else:
            #关闭窗口
            try:
                self.is_window_rec_running=False                
                time.sleep(0.2)
                if self.window_serial_port and self.window_serial_port.is_open:
                    self.window_serial_port.close()
                #更新状态
                self.comboBox_Window_Com.setEnabled(True)
                self.comboBox_WindowBaud.setEnabled(True)
                self.comboBox_WindowStop.setEnabled(True)
                self.comboBox_WindowData.setEnabled(True)
                self.comboBox_WindowCheck.setEnabled(True)

                self.pushButton_WindowOpen.setText("开始监控")
                self.is_window_serial_open = False

                QMessageBox.information(self,'成功','车窗监控串口已关闭')
            except Exception as e:
                QMessageBox.critical(self,'错误',f'车窗监控串口关闭失败:\n{str(e)}')
    
    def window_recv_data(self):
        '''车窗监控串口线程'''
        self.window_rec_buf=b''
        while self.is_window_rec_running and self.window_serial_port and self.window_serial_port.is_open:
            try:
                #读取串口数据
                recv_bytes=self.window_serial_port.read(self.window_serial_port.in_waiting or 1)
                if recv_bytes:
                    self.window_rec_buf+=recv_bytes
                    while len(self.window_rec_buf) >= 10:
                        frame_bytes=self.window_rec_buf[:10]
                        self.window_rec_buf=self.window_rec_buf[10:]

                        #解析数据
                        window_data=self.parse_window_protocol(frame_bytes)
                        #将发送信号更新到主线程
                        self.window_monitor_signal.emit(window_data)

                        if self.checkBox_Time_2.isChecked():
                            time_str = time.strftime('[%Y-%m-%d %H:%M:%S] \r\n', time.localtime())
                            recv_hex = binascii.b2a_hex(recv_bytes).upper()
                            recv_hex = ' '.join([recv_hex[i:i+2].decode() for i in range(0, len(recv_hex), 2)])
                            show_str = time_str + recv_hex
                        else:
                            recv_hex = binascii.b2a_hex(recv_bytes).upper()
                            recv_hex = ' '.join([recv_hex[i:i+2].decode() for i in range(0, len(recv_hex), 2)])
                            show_str = recv_hex

                        self.textEdit_WindowData.insertPlainText(show_str + '\r\n')
                        self.textEdit_WindowData.moveCursor(self.textEdit_WindowData.textCursor().atEnd)

            except Exception as e:
                print(f'车窗监控接收数据出错：{e}')
                continue

    def parse_window_protocol(self,frame_bytes):
        #解析车窗数据，返回WindowMonitorData对象
        window_data=WindowMonitorData()
        try:
            priority_byte=frame_bytes[0]
            data_bytes=frame_bytes[1:9]
            crc_recv=frame_bytes[9]

            #校验CRC
            crc_calc=self.crc8_calc(frame_bytes[:9],9)
            window_data.crc_ok=(crc_calc==crc_recv)

            #解析8个字节的数据
            data0=data_bytes[0]
            window_data.ctrl_mode=(data0>>6)&0x03
            window_data.motor_mode=(data0>>4)&0x03
            if data0&0x08:
                window_data.selected_motor=0xff
            else:
                window_data.selected_motor=(data0&0x03)+1 

            data1=data_bytes[1]
            window_data.rain_detected=(data1&0x80)!=0
            for i in range(4):
                window_data.infrared_states[i]=(data1&(0x01<<i))!=0
            for i in range(4):
                window_data.window_percent[i]=data_bytes[2+i]
            window_data.timestamp=(data_bytes[6]<<8)|data_bytes[7]

        except Exception as e:
            print(f'协议解析出错：{e}')
        return window_data
    
    def crc8_calc(self, data, len):
        '''CRC8/MAXIM算法'''
        # 此处填充CRC8计算逻辑（和C代码一致）
        crc = 0x00
        for i in range(len):
            crc ^= data[i]
            for j in range(8):
               crc = ((crc << 1) ^ 0x31) if (crc & 0x80) else (crc << 1)
            crc &= 0xFF
        return crc
    
    def update_window_monitor_ui(self,window_data):
        #将解析后的数据更新到ui
        self.label_window1_percent.setText(f'{window_data.window_percent[0]}%')
        self.label_window2_percent.setText(f'{window_data.window_percent[1]}%')
        self.label_window3_percent.setText(f'{window_data.window_percent[2]}%')
        self.label_window4_percent.setText(f'{window_data.window_percent[3]}%')

        update_window_degree(self.label_window1_img,window_data.window_percent[0])
        update_window_degree(self.label_window2_img,window_data.window_percent[1])
        update_window_degree(self.label_window3_img,window_data.window_percent[2])
        update_window_degree(self.label_window4_img,window_data.window_percent[3])

        infrared_texts=['异常' if s else '正常' for s in window_data.infrared_states]
        self.label_window1_ir.setText(infrared_texts[0])
        self.label_window2_ir_2.setText(infrared_texts[1])
        self.label_window3_ir.setText(infrared_texts[2])
        self.label_window4_ir.setText(infrared_texts[3])

        self.label_windows_rain.setText('异常' if window_data.rain_detected else '正常')

        ctrl_mode_text={0:'手动模式',1:'蓝牙模式',2:'语音模式'}.get(window_data.ctrl_mode,'未知')
        motor_mode_text={0:'单电机控制模式',1:'多电机控制模式'}.get(window_data.motor_mode,'未知')
        self.label_contorl_mode.setText(ctrl_mode_text)
        self.label_motor_mode.setText(motor_mode_text)

        if window_data.selected_motor==0xff:
            self.label_motor_current_motor.setText('所有电机')
        else:
            self.label_motor_current_motor.setText(f'电机{window_data.selected_motor}')
        
#更新报警日志
        Warning_str=""
        if self.checkBox_ShowWarningTime.isChecked():
            Warning_str+=time.strftime('[%Y-%m-%d %H:%M:%S]\r\n',time.localtime())

        if not window_data.crc_ok:           
            Warning_str+='CRC校验失败!\r\n'
        if window_data.rain_detected:
            Warning_str+='检测到车外有雨!\r\n'
        if window_data.infrared_states[0]:
            Warning_str+='检测到主驾车窗上方有障碍物!\r\n'
        if window_data.infrared_states[1]:
            Warning_str+='检测到副驾车窗上方有障碍物!\r\n'
        if window_data.infrared_states[2]:
            Warning_str+='检测到后排左侧车窗上方有障碍物!\r\n'
        if window_data.infrared_states[3]:
            Warning_str+='检测到后排右侧车窗上方有障碍物!\r\n'
        if Warning_str:
            self.textEdit_Warning.insertPlainText(Warning_str)
            self.textEdit_Warning.moveCursor(self.textEdit_Warning.textCursor().atEnd)
                    
    def refresh_com_list(self):# 枚举并填充可用串口列表
        self.comboBox_com.clear()
        ports=serial.tools.list_ports.comports()#获取所有串口
        for port in ports:
            self.comboBox_com.addItem(port.device)

    def get_check_parity(self):#将界面选择的校验位转换为serial库识别的参数
        check_text=self.comboBox_Check.currentText()

        if check_text=='无':
            return serial.PARITY_NONE
        elif check_text=='奇校验':
            return serial.PARITY_ODD
        elif check_text=='偶校验':
            return serial.PARITY_EVEN
        elif check_text=='标记':
            return serial.PARITY_MARK
        elif check_text=='空格':
            return serial.PARITY_SPACE
        return serial.PARITY_NONE    

    def toggle_serial(self):# 打开/关闭串口
        if not self.is_serial_open:
            try:
                # 获取串口参数
                com_name=self.comboBox_com.currentText()
                baud_rate=int(self.comboBox_Baud.currentText())
                stop_bits=float(self.comboBox_Stop.currentText())

                #切换停止位为serial库参数
                if stop_bits==1:
                    stop_bits=serial.STOPBITS_ONE   
                elif stop_bits==1.5:
                    stop_bits=serial.STOPBITS_ONE_POINT_FIVE
                elif stop_bits==2:
                    stop_bits=serial.STOPBITS_TWO
                
                data_bits=int(self.comboBox_Data.currentText())
                parity=self.get_check_parity()

                # 创建串口对象
                self.serial_port=serial.Serial(
                    port=com_name,
                    baudrate=baud_rate,
                    bytesize=data_bits,
                    stopbits=stop_bits,
                    parity=parity,
                    timeout=0.1 # 超时时间
                )

                # 启动串口线程
                self.is_recv_thread_runing=True
                self.rec_thread=threading.Thread(target=self.recv_data)
                self.rec_thread.start()

                #更新状态
                self.is_serial_open=True
                self.pushButton_Open.setText('关闭串口')

                #禁用串口参数修改
                self.comboBox_com.setEnabled(False)
                self.comboBox_Baud.setEnabled(False)
                self.comboBox_Stop.setEnabled(False)
                self.comboBox_Data.setEnabled(False)
                self.comboBox_Check.setEnabled(False)
                QMessageBox.information(self,'成功','串口已打开')
            
            except Exception as e:
                QMessageBox.critical(self,'错误',f'串口打开失败:\n{str(e)}')
                self.is_serial_open=False
                self.serial_port=None
        else:#关闭串口
            try:
                self.is_recv_thread_runing=False #停止接收线程
                time.sleep(0.2)#等待接收线程结束

                #关闭串口
                if self.serial_port and self.serial_port.is_open:
                    self.serial_port.close()
                
                #停止定时发送
                self.timer_send.stop()

                #更新状态
                self.is_serial_open=False
                self.pushButton_Open.setText("打开串口")

                #开启串口参数修改
                self.comboBox_com.setEnabled(True)
                self.comboBox_Baud.setEnabled(True)
                self.comboBox_Stop.setEnabled(True)
                self.comboBox_Data.setEnabled(True)
                self.comboBox_Check.setEnabled(True)
                QMessageBox.information(self,'成功','串口已关闭')
            
            except Exception as e:
                QMessageBox.critical(self,'错误',f'串口关闭失败:\n{str(e)}')

    def recv_data(self):#串口接收数据（线程运行）
        while self.is_recv_thread_runing and self.serial_port and self.serial_port.is_open:
            try:
                recv_bytes=self.serial_port.read_all()
                if recv_bytes:
                    # 根据勾选框决定是否以16进制显示
                    if self.checkBox_HEX.isChecked():
                        recv_str=binascii.b2a_hex(recv_bytes).upper()
                        recv_str=' '.join([recv_str[i:i+2].decode() for i in range(0,len(recv_str),2)])
                    else:
                        try:
                            recv_str=recv_bytes.decode('utf-8')
                        except:
                            recv_str=recv_bytes.decode('gbk',errors='ignore')
                    
                    #时间戳
                    if self.checkBox_Time.isChecked():
                        time_str=time.strftime('[%Y-%m-%d %H:%M:%S] \r\n',time.localtime())
                        recv_str=time_str+recv_str
                    
                    # 通过信号传递数据到主线程
                    self.recv_signal.emit(recv_str)
            
            except Exception as e:
                print(f'接收数据出错：{e}')
                break

    def update_recv_text(self,recv_str):#更新接收文本框
        #追加显示，保留原来的内容
        self.textEdit_Recive.insertPlainText(recv_str)
        #滚动到最新内容
        self.textEdit_Recive.moveCursor(self.textEdit_Recive.textCursor().atEnd)

    def send_data(self):#发送数据
        if not self.is_serial_open or not self.serial_port:
            QMessageBox.warning(self,'警告','请先打开串口')
            return
        
        send_text=self.textEdit_Send.toPlainText()
        if not send_text:
            QMessageBox.warning(self,'警告','发送内容不能为空')
            return
        
        try:
            #处理16进制发送
            if self.checkBox_HEXSend.isChecked():
                send_text=send_text.replace(' ','')#除去空格
                send_text=binascii.a2b_hex(send_text)
            else:
                #文本发送
                if self.checkBox_End.isChecked():
                    send_text+='\r\n'
                send_text=send_text.encode('utf-8')#编码为字节
            
            #发送数据
            self.serial_port.write(send_text)
        
        except Exception as e:
            QMessageBox.critical(self,'错误',f'发送数据失败:\n{str(e)}')
        
    def toggle_time_send(self,state):
        if state==Qt.Checked:
            try:
                interval=int(self.lineEdit_IntervalTime.text())
                if interval<=0:
                    QMessageBox.warning(self,'警告','时间间隔必须为正整数')
                    self.checkBox_TimeSend.setChecked(False)#取消勾选
                    return
                self.timer_send.start(interval)
            
            except Exception as e:
                QMessageBox.warning(self,'警告','时间间隔输入无效')
                self.checkBox_TimeSend.setChecked(False)#取消勾选
        else:
            self.timer_send.stop()
                

    def set_dtr(self,state):
        #设置DTR引脚
        if self.is_serial_open and self.serial_port:
            self.serial_port.dtr(state==Qt.Checked)

    def set_rts(self,state):
        #设置RTS引脚
        if self.is_serial_open and self.serial_port:
            self.serial_port.rts(state==Qt.Checked)

    def close_event(self,event):
        #关闭窗口时，清理资源
        if self.is_serial_open:
            self.toggle_serial()
        self.timer_send.stop()
        event.accept()


if __name__ == '__main__':
    app = QApplication([])
    window = MyWindow()
    window.show()
    app.exec()
    
