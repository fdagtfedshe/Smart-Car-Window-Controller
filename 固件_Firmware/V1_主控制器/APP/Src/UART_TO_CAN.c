#include "global_def.h"
#include "usart.h"

extern osMutexId_t status_mutexHandle;
extern SystemState_t g_system_state;
extern Motor_t g_motors[MOTOR_NUM];

// CRC8/MAXIM 算法
static uint8_t crc8_calc(uint8_t *data, uint16_t len)
{
    uint8_t crc = 0x00;
    for (uint16_t i = 0; i < len; i++) 
    {
        crc ^= data[i];
        for (uint8_t j = 0; j < 8; j++) 
            crc = (crc & 0x80) ? ((crc << 1) ^ 0x31) : (crc << 1);
        
    }
    return crc;
}

// 串口总线空闲检测
static uint8_t uart_bus(void)
{//串口的接收侧和发送侧都空闲返回1
   return (__HAL_UART_GET_FLAG(&huart1,UART_FLAG_TXE)!=RESET) && (__HAL_UART_GET_FLAG(&huart1,UART_FLAG_RXNE)==RESET);
}

void UartCanInit(UART_CAN_SendHandle *handle)
{
   handle->is_pending=0;
   handle->next_send_ms=0;
   handle->retry_count=0;
}
/* 数据帧规划 (8个字节， 对应CAN的8字节数据帧) */
// 用一个8元素的数组来存， 每个元素(字节)的用途如下:
// Data[1]: 控制模式 + 电机模式 + 选中电机（控制模式（0-2）放到第7、6位，电机模式放（0-1）5、4位，选中电机放(0-3)1、0位）
// Data[2]: 雨水 + 红外1-4状态
// Data[3]: 车窗1的开度百分比 (0-100)
// Data[4]: 车窗2的开度百分比 (0-100)
// Data[5]: 车窗3的开度百分比 (0-100)
// Data[6]: 车窗4的开度百分比 (0-100)
// Data[7]: 系统时间戳高字节 (用来观察数据是否在更新)
// Data[8]: 系统时间戳低字节

void Uart_CommProcess(UART_CAN_SendHandle *handle)
{
  uint8_t TX_Data[8]={0};
  
  SystemState_t local_state;
  
  if(osMutexAcquire(status_mutexHandle,200)!=osOK)
    return;
  local_state=g_system_state;
  osMutexRelease(status_mutexHandle);
  
  uint8_t priority=((CAN_SIM_PRIORITY)&0x0f)<<4;
  
  TX_Data[0] = 0;
  TX_Data[0]|=(local_state.last_cmd.ctrl_mode&0x03)<<6;// 控制模式放到第7、6位
  TX_Data[0]|=(local_state.last_cmd.motor_mode&0x03)<<4;// 电机模式放5、4位
  if (local_state.last_cmd.target_motor_id==0xff)//所有电机选中第3位置1
    TX_Data[0]|=0x08;
  else
    TX_Data[0]|=(local_state.last_cmd.target_motor_id-1)&0x03;//选中电机放1、0位
  
  TX_Data[1] = 0;
  if(local_state.sensor.rain_detected)// 最高位放雨水状态, 低4位放4个红外状态
  {
    TX_Data[1]|=0x80;
    priority=((CAN_SIM_PRIORITY-1)&0x0f)<<4;//高四位为优先级
  }
    
  
  for(uint8_t i=0;i<INFRARED_NUM;i++)
  {
    if(local_state.sensor.infrared[i]==0)
    {
      TX_Data[1]|=(0x01<<i);
      priority=((CAN_SIM_PRIORITY-2)&0x0f)<<4;//红外防夹优先级最高
    }
      
  }
  
  // 存放4个车窗的开度百分比 (0-100)
  for(uint8_t i=0;i<4;i++)
  {
    uint8_t percentage=0;
    if(g_motors[i].current_step>0)
      percentage=(g_motors[i].current_step*100)/MAX_STEP;
    if(percentage>100)
      percentage=100;
    TX_Data[2+i]=percentage;
  }
  
  // 放一个系统运行时间的低16位
  static uint16_t tick_counter=0;
  tick_counter++;
  TX_Data[6]=(tick_counter>>8)&0xff;
  TX_Data[7]=tick_counter&0xff;
  
  if(!handle->is_pending)
  {
    handle->tx_buff[0]=priority;//帧头
    
    for(uint8_t i=1;i<9;i++)//8字节数据帧
      handle->tx_buff[i]=TX_Data[i-1];
    
    handle->tx_buff[9]=crc8_calc(handle->tx_buff,9);//crc
    
    handle->retry_count=0;
    handle->next_send_ms=HAL_GetTick();//立即尝试发送
    handle->is_pending=1;
    
  }
  
  if(!handle->is_pending)//当前没有信息等待，退出
    return;
  
  if(HAL_GetTick()<handle->next_send_ms)//没有达到达到的时间，退出
    return;
  
  if(!uart_bus())//总线忙
  {
    handle->next_send_ms=HAL_GetTick()+RETRY_INTERVAL_MS;//更新下一次发送时间，退出
    return;
  }
  
  HAL_StatusTypeDef ret=HAL_UART_Transmit(&huart1,handle->tx_buff,10,50);
  if(ret ==HAL_OK)
    handle->is_pending=0;
  else
  {
    handle->retry_count++;
    if(handle->retry_count>=CAN_RETRY_COUNT)//超过最大重传次数，丢弃
      handle->is_pending=0;
    else
      handle->next_send_ms=HAL_GetTick()+RETRY_INTERVAL_MS;//发送失败，进行重传
  }
    
  
}

