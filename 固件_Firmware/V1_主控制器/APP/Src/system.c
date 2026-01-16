#include "global_def.h"
#include "system.h"
#include "usart.h"
#include "stdio.h"

extern Motor_t g_motors[MOTOR_NUM];
extern osMessageQueueId_t xQueueControl;    // 控制命令队列
extern osMessageQueueId_t xQueueSensor;     // 传感器数据队列

uint8_t up_flag,down_flag;
Key_t keytemp=NO_PUSH;

uint8_t rec_flag1,rec_flag2,Index1,Index2;
char Send1[STRING_LENGTH],Send2[STRING_LENGTH];
uint8_t Rec_Data1,Rec_Data2,UART1[STRING_LENGTH],UART2[STRING_LENGTH];

Key_t get_key()
{
	Key_t key=NO_PUSH;
	
	if(HAL_GPIO_ReadPin(GPIOB,GPIO_PIN_3)==0)key=MODE;
	if(HAL_GPIO_ReadPin(GPIOB,GPIO_PIN_4)==0)key=SINGLE;
  if(HAL_GPIO_ReadPin(GPIOC,GPIO_PIN_13)==0)key=ALL_SYNC;
  
	return key;
}

void key_loop()
{
  Key_t static now_state,last_state;
	last_state=now_state;
	now_state=get_key();
	if(last_state==MODE&&now_state==0)keytemp=MODE;
	if(last_state==SINGLE&&now_state==0)keytemp=SINGLE;
  if(last_state==ALL_SYNC&&now_state==0)keytemp=ALL_SYNC;
}


void key_process()//放在定时器扫描
{
  static uint16_t scan_tick=0,up_count=0,down_count=0;
  scan_tick++;
  
  if(scan_tick>=20)
  {
    scan_tick=0;
    key_loop();
  }
  
  if(HAL_GPIO_ReadPin(GPIOB,GPIO_PIN_0)==0)up_flag=1;
	else up_flag=0;	
	if(HAL_GPIO_ReadPin(GPIOB,GPIO_PIN_1)==0)down_flag=1;
	else down_flag=0;
  
  if(up_flag)
  {
    up_count++;
    if(up_count>=LONG_KEY_TIME)
      keytemp=MOTOR_LONG_UP;
  }
  else
  {
    if(up_count>0&&up_count<LONG_KEY_TIME)
      keytemp=MOTOR_SHORT_UP;
    up_count=0;
    

  }
  
  if(down_flag)
  {
    down_count++;
    if(down_count>=LONG_KEY_TIME)
      keytemp=MOTOR_LONG_DOWN;
  }
  else
  {
    if(down_count>0&&down_count<LONG_KEY_TIME)
      keytemp=MOTOR_SHORT_DOWN;
    down_count=0;

  }
}

void system_init(MotorCmd_t*cmd)
{
  cmd->ctrl_mode=CTRL_MODE_MANUAL;
  cmd->dir=DIR_STOP;
  cmd->is_stop=1;
  cmd->motor_mode=SINGLE;
  cmd->target_motor_id=1;
  
  HAL_UART_Receive_IT(&huart1,&Rec_Data1,1);
  HAL_UART_Receive_IT(&huart2,&Rec_Data2,1);
  sprintf(Send1,"Hi\r\n");
	HAL_UART_Transmit(&huart1,(uint8_t*)Send1,sizeof(UART1),50);
}
  

void HAL_UART_RxCpltCallback(UART_HandleTypeDef *huart)
{
  if(huart==&huart1)
  {
    rec_flag1=1;
    TIM2->CNT=0;
    
    UART1[Index1]=Rec_Data1;
    Index1++;
    Index1%=STRING_LENGTH;
    HAL_UART_Receive_IT(huart,&Rec_Data1,1);
  }
  if(huart==&huart2)
  {
    rec_flag2=1;
    TIM3->CNT=0;
    
    UART2[Index2]=Rec_Data2;
    Index2++;
    Index2%=STRING_LENGTH;
    HAL_UART_Receive_IT(huart,&Rec_Data2,1);
  }
}

void UART_Clear(uint8_t*UART,uint8_t *index)
{
  uint8_t i;
	for(i=0;i<STRING_LENGTH;i++)
	{
		UART[i]=0;
	}
	*index=0;
}

uint8_t UART_Compare(uint8_t *UART,uint8_t target)
{
  for(uint8_t i=0;i<STRING_LENGTH;i++)
  {
    if(UART[i]==target)
      return 1;
  }
  return 0;
}
void UART1_process(MotorCmd_t *cmd,SensorData_t *sensor)
{
  if(rec_flag1)
  {
    if(TIM2->CNT>15)
    {
   
      if(cmd->ctrl_mode==CTRL_MODE_BLUETOOTH)//处理蓝牙的数据
      {
        if(UART_Compare(UART1,BOOTH_MOTOR1_UP)&&sensor->infrared[0])
        {
          cmd->dir=DIR_UP;
          cmd->is_stop=0;
          cmd->target_motor_id=1;
          osMessageQueuePut(xQueueControl, cmd, 0, osWaitForever);
        }
        if(UART_Compare(UART1,BOOTH_MOTOR1_DOWN))
        {
          cmd->dir=DIR_DOWN;
          cmd->is_stop=0;
          cmd->target_motor_id=1;
          osMessageQueuePut(xQueueControl, cmd, 0, osWaitForever);
        }
        if(UART_Compare(UART1,BOOTH_MOTOR2_UP)&&sensor->infrared[1])
        {
          cmd->dir=DIR_UP;
          cmd->is_stop=0;
          cmd->target_motor_id=2;
          osMessageQueuePut(xQueueControl, cmd, 0, osWaitForever);
        }
        if(UART_Compare(UART1,BOOTH_MOTOR2_DOWN))
        {
          cmd->dir=DIR_DOWN;
          cmd->is_stop=0;
          cmd->target_motor_id=2;
          osMessageQueuePut(xQueueControl, cmd, 0, osWaitForever);
        }
        if(UART_Compare(UART1,BOOTH_MOTOR3_UP)&&sensor->infrared[2])
        {
          cmd->dir=DIR_UP;
          cmd->is_stop=0;
          cmd->target_motor_id=3;
          osMessageQueuePut(xQueueControl, cmd, 0, osWaitForever);
        }
        if(UART_Compare(UART1,BOOTH_MOTOR3_DOWN))
        {
          cmd->dir=DIR_DOWN;
          cmd->is_stop=0;
          cmd->target_motor_id=3;
          osMessageQueuePut(xQueueControl, cmd, 0, osWaitForever);
        }
        if(UART_Compare(UART1,BOOTH_MOTOR4_UP)&&sensor->infrared[3])
        {
          cmd->dir=DIR_UP;
          cmd->is_stop=0;
          cmd->target_motor_id=4;
          osMessageQueuePut(xQueueControl, cmd, 0, osWaitForever);
        }
        if(UART_Compare(UART1,BOOTH_MOTOR4_DOWN))
        {
          cmd->dir=DIR_DOWN;
          cmd->is_stop=0;
          cmd->target_motor_id=4;
          osMessageQueuePut(xQueueControl, cmd, 0, osWaitForever);
        }
        if(UART_Compare(UART1,BOOTH_ALL_UP)&&sensor->infrared[0]&&sensor->infrared[1]&&sensor->infrared[2]&&sensor->infrared[3])
        {
          cmd->dir=DIR_UP;
          cmd->is_stop=0;
          cmd->target_motor_id=0XFF;
          osMessageQueuePut(xQueueControl, cmd, 0, osWaitForever);
        }
        if(UART_Compare(UART1,BOOTH_ALL_DOWN))
        {
          cmd->dir=DIR_DOWN;
          cmd->is_stop=0;
          cmd->target_motor_id=0XFF;
          osMessageQueuePut(xQueueControl, cmd, 0, osWaitForever);
        }
      }
       rec_flag1=0;
       UART_Clear(UART1,&Index1);
     }
    }

}

void UART2_process(MotorCmd_t*cmd,SensorData_t *sensor)
{
  if(rec_flag2)
  {
    if(TIM3->CNT>20)
    {
    
      if(cmd->ctrl_mode==CTRL_MODE_VOICE)//处理语音数据
      {
        
        if(UART_Compare(UART2,VOICE_MOTOR1_UP)&&sensor->infrared[0])
        {
          cmd->dir=DIR_UP;
          cmd->is_stop=0;
          cmd->target_motor_id=1;
          osMessageQueuePut(xQueueControl, cmd, 0, osWaitForever);
        }
        if(UART_Compare(UART2,VOICE_MOTOR1_DOWN))
        {
          cmd->dir=DIR_DOWN;
          cmd->is_stop=0;
          cmd->target_motor_id=1;
          osMessageQueuePut(xQueueControl, cmd, 0, osWaitForever);
        }
        if(UART_Compare(UART2,VOICE_MOTOR2_UP)&&sensor->infrared[1])
        {
          cmd->dir=DIR_UP;
          cmd->is_stop=0;
          cmd->target_motor_id=2;
          osMessageQueuePut(xQueueControl, cmd, 0, osWaitForever);
        }
        if(UART_Compare(UART2,VOICE_MOTOR2_DOWN))
        {
          cmd->dir=DIR_DOWN;
          cmd->is_stop=0;
          cmd->target_motor_id=2;
          osMessageQueuePut(xQueueControl, cmd, 0, osWaitForever);
        }
        if(UART_Compare(UART2,VOICE_MOTOR3_UP)&&sensor->infrared[2])
        {
          cmd->dir=DIR_UP;
          cmd->is_stop=0;
          cmd->target_motor_id=3;
          osMessageQueuePut(xQueueControl, cmd, 0, osWaitForever); 
        }
        if(UART_Compare(UART2,VOICE_MOTOR3_DOWN))
        {
          cmd->dir=DIR_DOWN;
          cmd->is_stop=0;
          cmd->target_motor_id=3;
          osMessageQueuePut(xQueueControl, cmd, 0, osWaitForever); 
        }
        if(UART_Compare(UART2,VOICE_MOTOR4_UP)&&sensor->infrared[3])
        {
          cmd->dir=DIR_UP;
          cmd->is_stop=0;
          cmd->target_motor_id=4;
          osMessageQueuePut(xQueueControl, cmd, 0, osWaitForever);
        }
        if(UART_Compare(UART2,VOICE_MOTOR4_DOWN))
        {
          cmd->dir=DIR_DOWN;
          cmd->is_stop=0;
          cmd->target_motor_id=4;
          osMessageQueuePut(xQueueControl, cmd, 0, osWaitForever);
        }
        if(UART_Compare(UART2,VOICE_ALL_UP)&&sensor->infrared[0]&&sensor->infrared[1]&&sensor->infrared[2]&&sensor->infrared[3])
        {
          cmd->dir=DIR_UP;
          cmd->is_stop=0;
          cmd->target_motor_id=0XFF;
          osMessageQueuePut(xQueueControl, cmd, 0, osWaitForever); 
        }
        if(UART_Compare(UART2,VOICE_ALL_DOWN))
        {
          cmd->dir=DIR_DOWN;
          cmd->is_stop=0;
          cmd->target_motor_id=0XFF;
          osMessageQueuePut(xQueueControl, cmd, 0, osWaitForever); 
        }
      }
      rec_flag2=0;
      UART_Clear(UART2,&Index2);
    }
  }
}

void system_process(MotorCmd_t *cmd)
{
  static uint32_t short_press_timer=0;
  static uint8_t short_press_active=0;
  SensorData_t sensor;
  osStatus_t status;
  
  status=osMessageQueueGet(xQueueSensor,&sensor,NULL,osWaitForever);
  
  if(status!=osOK)
    return;
  
  if(sensor.rain_detected)
  {
    cmd->dir=DIR_UP;
    cmd->target_motor_id=0xff;
    cmd->is_stop=0;
    osMessageQueuePut(xQueueControl, cmd, 0, osWaitForever); // 发送命令
    
    sprintf(Send2,"Rain Warning!\r\n");
    HAL_UART_Transmit(&huart2,(uint8_t*)Send2,sizeof(Send2),50);
    return;
  }
  for(uint8_t i=0;i<INFRARED_NUM;i++)
  {
    if(sensor.infrared[i]==0&&g_motors[i].is_moving)
    {
      cmd->is_stop=1;
      cmd->target_motor_id=i+1;
      osMessageQueuePut(xQueueControl, cmd, 0, osWaitForever); // 发送命令
      
      sprintf(Send2,"Infrared %d Warning!\r\n",i+1);
      HAL_UART_Transmit(&huart2,(uint8_t*)Send2,sizeof(Send2),50);
      return;
    }
  }
    if(keytemp!=NO_PUSH)
    {
      if(keytemp==MODE)
      {
        cmd->ctrl_mode = (cmd->ctrl_mode + 1) % CTRL_MODE_MAX;
        cmd->dir = DIR_STOP;
        cmd->is_stop = 1;
        cmd->target_motor_id=1;
        osMessageQueuePut(xQueueControl, cmd, 0, osWaitForever); // 发送命令
        if(cmd->ctrl_mode==CTRL_MODE_MANUAL)
        {
          sprintf(Send2,"CTRL_MODE_MANUAL\r\n");
          HAL_UART_Transmit(&huart2,(uint8_t*)Send2,sizeof(Send2),50);
        }
        if(cmd->ctrl_mode==CTRL_MODE_BLUETOOTH)
        {
          sprintf(Send2,"CTRL_MODE_BLUETOOTH\r\n");
          HAL_UART_Transmit(&huart2,(uint8_t*)Send2,sizeof(Send2),50);
        }
        if(cmd->ctrl_mode==CTRL_MODE_VOICE)
        {
          sprintf(Send2,"CTRL_MODE_VOICE\r\n");
          HAL_UART_Transmit(&huart2,(uint8_t*)Send2,sizeof(Send2),50);
        }
        keytemp=NO_PUSH;
      }
      
      if(keytemp==SINGLE)
      {
        cmd->motor_mode = MOTOR_MODE_SINGLE;
        if(cmd->target_motor_id==0xff)
        {
          sprintf(Send2,"MOTOR_MODE_SINGLE\r\n");
          HAL_UART_Transmit(&huart2,(uint8_t*)Send2,sizeof(Send2),50);
          cmd->target_motor_id=1;
        }
        else
          cmd->target_motor_id = (cmd->target_motor_id % 4) + 1; 
        cmd->dir = DIR_STOP;
        cmd->is_stop = 1;
        osMessageQueuePut(xQueueControl, cmd, 0, osWaitForever); // 发送命令
        
        keytemp=NO_PUSH;
      }
      
      if(keytemp==ALL_SYNC)
      {
        cmd->motor_mode = MOTOR_MODE_ALL_SYNC;
        cmd->target_motor_id = 0xFF;
        cmd->dir = DIR_STOP;
        cmd->is_stop = 1;
        osMessageQueuePut(xQueueControl, cmd, 0, osWaitForever); // 发送命令
        sprintf(Send2,"ALL_SYNC\r\n");
        HAL_UART_Transmit(&huart2,(uint8_t*)Send2,sizeof(Send2),50);
        keytemp=NO_PUSH;
      }
      
      if(keytemp==MOTOR_SHORT_DOWN||keytemp==MOTOR_SHORT_UP)
      {
        cmd->dir=(keytemp==MOTOR_SHORT_UP)? DIR_UP:DIR_DOWN;
        if(cmd->ctrl_mode==CTRL_MODE_MANUAL)
        {
          if(cmd->dir==DIR_UP)//仅上升时进行防夹判断
          {
             if(cmd->target_motor_id!=0xff)
            {
              if(sensor.infrared[cmd->target_motor_id-1])
                  cmd->is_stop = 0;
            }
            else if(sensor.infrared[0]&&sensor.infrared[1]&&sensor.infrared[2]&&sensor.infrared[3])
              cmd->is_stop = 0;
          }
          else
            cmd->is_stop = 0;
        }
        else
          cmd->is_stop=1;
        osMessageQueuePut(xQueueControl, cmd, 0, osWaitForever);
        // 启动短按定时器
        short_press_timer = 20; 
        short_press_active = 1;
        keytemp=NO_PUSH;
      }
      
      if(keytemp==MOTOR_LONG_DOWN||keytemp==MOTOR_LONG_UP)
      {
        cmd->dir=(keytemp==MOTOR_LONG_UP)? DIR_UP:DIR_DOWN;
        if(cmd->ctrl_mode==CTRL_MODE_MANUAL&&sensor.infrared[0]&&sensor.infrared[1]&&sensor.infrared[2]&&sensor.infrared[3])
          cmd->is_stop=(up_flag||down_flag)? 0:1;
        else
          cmd->is_stop=1;
       
        if((cmd->dir==DIR_UP&&!up_flag)||(cmd->dir==DIR_DOWN&&!down_flag))
        {
          keytemp=NO_PUSH;
          cmd->dir=DIR_STOP;
        }  
         osMessageQueuePut(xQueueControl, cmd, 0, osWaitForever);
      }
    }
    
    //处理短按
    if(short_press_active)
    {
      if(short_press_timer>0)
      {
        if(cmd->dir==DIR_UP)//仅上升时进行防夹判断
        {
           if(cmd->target_motor_id!=0xff)
          {
            if(!sensor.infrared[cmd->target_motor_id-1])
                cmd->is_stop = 1;
          }
          else if(!(sensor.infrared[0]&&sensor.infrared[1]&&sensor.infrared[2]&&sensor.infrared[3]))
            cmd->is_stop = 1;
        }
        short_press_timer--;
        osMessageQueuePut(xQueueControl, cmd, 0, osWaitForever);
      }
      else
      {
        cmd->dir=DIR_STOP;
        cmd->is_stop=1;
        osMessageQueuePut(xQueueControl, cmd, 0, osWaitForever);
        short_press_active=0;
      }
      
    }
    UART1_process(cmd,&sensor);
    UART2_process(cmd,&sensor);
}
