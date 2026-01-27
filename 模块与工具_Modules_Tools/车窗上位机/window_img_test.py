import sys
from PySide6.QtWidgets import QApplication, QWidget, QLabel
from PySide6.QtGui import QPainter, QColor, QBrush, QPen, QLinearGradient, QRadialGradient
from PySide6.QtCore import Qt, QRectF, QTimer
import Ui_Smart_Car_Window  


class RealGlassTopLeftEllipse(QLabel):
    def __init__(self, parent=None):
        super().__init__(parent)
        self.opening_degree = 0  
        self.setText("")
        self.setStyleSheet("background-color: transparent;")

    def paintEvent(self, event):
        
        super().paintEvent(event)
        painter = QPainter(self)
        painter.setRenderHint(QPainter.Antialiasing)
        
        # 放大椭圆尺寸
        ellipse_size = 95
        # 绝对居中计算
        center_x = self.width() / 2
        center_y = self.height() / 2
        draw_rect = QRectF(
            center_x - ellipse_size/2,
            center_y - ellipse_size/2,
            ellipse_size,
            ellipse_size
        )

        #  绘制左上1/4椭圆外框 
        painter.setPen(QPen(QColor(50, 50, 50), 1.5))
        painter.setBrush(QBrush(QColor(235, 235, 235)))  # 外框浅灰填充
        start_angle = 180 * 16   
        span_angle = -90 * 16    
        painter.drawPie(draw_rect, start_angle, span_angle)

        # 多层渐变+高光
        glass_ratio = 1- ((self.opening_degree/2+50) / 100)  
        if glass_ratio > 0:
            # 玻璃有效区域：顶边固定，向下收缩
            glass_rect = QRectF(
                draw_rect.left(),
                draw_rect.top(),
                draw_rect.width(),
                draw_rect.height() * glass_ratio
            )

            # 多层渐变填充
            #  主渐变：浅蓝到深蓝
            main_gradient = QLinearGradient(glass_rect.left(), glass_rect.top(),
                                           glass_rect.right(), glass_rect.bottom())
            main_gradient.setColorAt(0, QColor(140, 180, 255, 180))  # 顶边浅蓝透明
            main_gradient.setColorAt(1, QColor(60, 100, 220, 210))   # 底边深蓝透明

            #  高光渐变
            highlight_gradient = QRadialGradient(
                glass_rect.left() + glass_rect.width()*0.3,  # 高光位置：左上偏右
                glass_rect.top() + glass_rect.height()*0.2,
                glass_rect.width()*0.4  # 高光范围
            )
            highlight_gradient.setColorAt(0, QColor(255, 255, 255, 80))  # 中心高光
            highlight_gradient.setColorAt(1, QColor(255, 255, 255, 0))    # 边缘透明

            # 绘制玻璃：先主渐变，再叠加高光
            painter.setPen(Qt.NoPen)
            # 裁剪到玻璃有效区域（顶边固定向下）
            painter.setClipRect(glass_rect)
            # 绘制主渐变玻璃
            painter.setBrush(QBrush(main_gradient))
            painter.drawPie(draw_rect, start_angle, span_angle)
            # 叠加高光反光
            painter.setBrush(QBrush(highlight_gradient))
            painter.drawPie(draw_rect, start_angle, span_angle)
            # 取消裁剪
            painter.setClipRect(QRectF())

# 仅手动修改开合度
def update_window_degree(window_label: RealGlassTopLeftEllipse, opening_degree: int):
    opening_degree = max(0, min(100, opening_degree))
    window_label.opening_degree = opening_degree
    window_label.update()

# 主窗口类
class SmartCarWindowMain(QWidget):
    def __init__(self):
        super().__init__()
        # 1. 初始化UI
        self.ui = Ui_Smart_Car_Window.Ui_Form()  # 替换为你的实际UI类名
        self.ui.setupUi(self)
        
        # 2. 替换所有车窗标签
        self.window_labels = []
        label_names = [
            "label_window1_img",  # 主驾
            "label_window2_img",  # 副驾
            "label_window3_img",  # 后排左
            "label_window4_img"   # 后排右
        ]
        
        for idx, label_name in enumerate(label_names):
            original_label = getattr(self.ui, label_name, None)
            if not original_label:
                continue
            original_label.setText("")
            original_label.setStyleSheet("background-color: transparent; color: transparent;")
            original_label.__class__ = RealGlassTopLeftEllipse
            self.window_labels.append(original_label)
        
        
        # 3. 初始化所有车窗为0%全关
        for label in self.window_labels:
            update_window_degree(label, 0)

if __name__ == "__main__":
    app = QApplication(sys.argv)
    main_win = SmartCarWindowMain()
    main_win.show()
    sys.exit(app.exec())