#include "global_def.h"
#include "usart.h"

extern osMutexId_t status_mutexHandle;
extern SystemState_t g_system_state;
extern Motor_t g_motors[MOTOR_NUM];

/* 数据帧规划 (8个字节， 对应CAN的8字节数据帧) */
// 用一个8元素的数组来存， 每个元素(字节)的用途如下:
// Data[0]: 控制模式 + 电机模式 + 选中电机
// Data[1]: 雨水 + 红外1-4状态
// Data[2]: 车窗1的开度百分比 (0-100)
// Data[3]: 车窗2的开度百分比 (0-100)
// Data[4]: 车窗3的开度百分比 (0-100)
// Data[5]: 车窗4的开度百分比 (0-100)
// Data[6]: 系统时间戳高字节 (用来观察数据是否在更新)
// Data[7]: 系统时间戳低字节

void Uart_CommProcess(void)
{
  uint8_t TX_Data[8]={0};
  
  SystemState_t local_state;
  
  if(osMutexAcquire(status_mutexHandle,50)!=osOK)
    return;
  local_state=g_system_state;
  osMutexRelease(status_mutexHandle);
  
  TX_Data[0] = 0;
  TX_Data[0]=(local_state.last_cmd.ctrl_mode&0x03)<<6;// 控制模式放到第7、6位
  TX_Data[0]=(local_state.last_cmd.ctrl_mode&0x03)<<4;// 电机模式放5、4位
  TX_Data[0]=(local_state.last_cmd.ctrl_mode-1)&0x03;//选中电机放1、0位
  
  TX_Data[1] = 0;
  if(local_state.sensor.rain_detected)// 最高位放雨水状态, 低4位放4个红外状态
    TX_Data[1]|=0x80;
  
  for(uint8_t i=0;i<INFRARED_NUM;i++)
  {
    if(local_state.sensor.infrared[i]==0)
      TX_Data[1]|=(0x01<<i);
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
  
  HAL_UART_Transmit(&huart1,TX_Data,8,100);
}

