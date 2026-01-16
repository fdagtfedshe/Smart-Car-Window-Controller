#include "motor_task.h"
#include "global_def.h"


Motor_t g_motors[MOTOR_NUM];

void MOTOR1_Rhythm_4_2_4(uint8_t step)
{
    switch(step)
    {
        case 0:break;
        case 1:
        {
            HAL_GPIO_WritePin(GPIOB,GPIO_PIN_11|GPIO_PIN_8,GPIO_PIN_RESET);
            HAL_GPIO_WritePin(GPIOB,GPIO_PIN_10|GPIO_PIN_9,GPIO_PIN_SET);
            break;
        }
        case 2:
        {
            HAL_GPIO_WritePin(GPIOB,GPIO_PIN_11|GPIO_PIN_10,GPIO_PIN_RESET);
            HAL_GPIO_WritePin(GPIOB,GPIO_PIN_9|GPIO_PIN_8,GPIO_PIN_SET);
            break;
        }
        case 3:
        {
            HAL_GPIO_WritePin(GPIOB,GPIO_PIN_10|GPIO_PIN_9,GPIO_PIN_RESET);
            HAL_GPIO_WritePin(GPIOB,GPIO_PIN_11|GPIO_PIN_8,GPIO_PIN_SET);
            break;
        }
        case 4:
        {
            HAL_GPIO_WritePin(GPIOB,GPIO_PIN_9|GPIO_PIN_8,GPIO_PIN_RESET);
            HAL_GPIO_WritePin(GPIOB,GPIO_PIN_10|GPIO_PIN_11,GPIO_PIN_SET);
            break;
        }
    }
   
}

void MOTOR2_Rhythm_4_2_4(uint8_t step)
{
   switch(step)
    {
        case 0:break;
        case 1:
        {
            HAL_GPIO_WritePin(GPIOB,GPIO_PIN_15|GPIO_PIN_12,GPIO_PIN_RESET);
            HAL_GPIO_WritePin(GPIOB,GPIO_PIN_14|GPIO_PIN_13,GPIO_PIN_SET);
            break;
        }
        case 2:
        {
            HAL_GPIO_WritePin(GPIOB,GPIO_PIN_14|GPIO_PIN_15,GPIO_PIN_RESET);
            HAL_GPIO_WritePin(GPIOB,GPIO_PIN_13|GPIO_PIN_12,GPIO_PIN_SET);
            break;
        }
        case 3:
        {
            HAL_GPIO_WritePin(GPIOB,GPIO_PIN_13|GPIO_PIN_14,GPIO_PIN_RESET);
            HAL_GPIO_WritePin(GPIOB,GPIO_PIN_15|GPIO_PIN_12,GPIO_PIN_SET);
            break;
        }
        case 4:
        {
            HAL_GPIO_WritePin(GPIOB,GPIO_PIN_12|GPIO_PIN_13,GPIO_PIN_RESET);
            HAL_GPIO_WritePin(GPIOB,GPIO_PIN_15|GPIO_PIN_14,GPIO_PIN_SET);
            break;
        }
    }
   
}

void MOTOR3_Rhythm_4_2_4(uint8_t step)
{
    switch(step)
    {
        case 0:break;
        case 1:
        {
            HAL_GPIO_WritePin(GPIOB,GPIO_PIN_7,GPIO_PIN_RESET);
            HAL_GPIO_WritePin(GPIOA,GPIO_PIN_8,GPIO_PIN_RESET);
            HAL_GPIO_WritePin(GPIOA,GPIO_PIN_7,GPIO_PIN_SET);
            HAL_GPIO_WritePin(GPIOB,GPIO_PIN_6,GPIO_PIN_SET);
            break;
        }
        case 2:
        {
            HAL_GPIO_WritePin(GPIOA,GPIO_PIN_8|GPIO_PIN_7,GPIO_PIN_RESET);
            HAL_GPIO_WritePin(GPIOB,GPIO_PIN_7|GPIO_PIN_6,GPIO_PIN_SET);
            break;
        }
        case 3:
        {
            HAL_GPIO_WritePin(GPIOA,GPIO_PIN_7,GPIO_PIN_RESET);
            HAL_GPIO_WritePin(GPIOB,GPIO_PIN_6,GPIO_PIN_RESET);
            HAL_GPIO_WritePin(GPIOB,GPIO_PIN_7,GPIO_PIN_SET);
            HAL_GPIO_WritePin(GPIOA,GPIO_PIN_8,GPIO_PIN_SET);
            break;
        }
        case 4:
        {
            HAL_GPIO_WritePin(GPIOB,GPIO_PIN_6|GPIO_PIN_7,GPIO_PIN_RESET);
            HAL_GPIO_WritePin(GPIOA,GPIO_PIN_8|GPIO_PIN_7,GPIO_PIN_SET);
            break;
        }
    }
  
}
void MOTOR4_Rhythm_4_2_4(uint8_t step)
{
    switch(step)
    {
        case 0:break;
        case 1:
        {
            HAL_GPIO_WritePin(GPIOB,GPIO_PIN_5,GPIO_PIN_RESET);
            HAL_GPIO_WritePin(GPIOA,GPIO_PIN_11,GPIO_PIN_RESET);
            HAL_GPIO_WritePin(GPIOA,GPIO_PIN_12|GPIO_PIN_15,GPIO_PIN_SET);
            break;
        }
        case 2:
        {
            HAL_GPIO_WritePin(GPIOB,GPIO_PIN_5,GPIO_PIN_RESET);
            HAL_GPIO_WritePin(GPIOA,GPIO_PIN_15,GPIO_PIN_RESET);
            HAL_GPIO_WritePin(GPIOA,GPIO_PIN_12|GPIO_PIN_11,GPIO_PIN_SET);
            break;
        }
        case 3:
        {
            HAL_GPIO_WritePin(GPIOB,GPIO_PIN_5,GPIO_PIN_SET);
            HAL_GPIO_WritePin(GPIOA,GPIO_PIN_15|GPIO_PIN_12,GPIO_PIN_RESET);
            HAL_GPIO_WritePin(GPIOA,GPIO_PIN_11,GPIO_PIN_SET);
            break;
        }
        case 4:
        {
            HAL_GPIO_WritePin(GPIOB,GPIO_PIN_5,GPIO_PIN_SET);
            HAL_GPIO_WritePin(GPIOA,GPIO_PIN_11|GPIO_PIN_12,GPIO_PIN_RESET);
            HAL_GPIO_WritePin(GPIOA,GPIO_PIN_15,GPIO_PIN_SET);
            break;
        }
    }

}

void Motors_Init(void) 
{
    for(int i = 0; i < MOTOR_NUM; i++)
    {
        g_motors[i].id = i + 1;
        g_motors[i].dir = DIR_STOP;
        g_motors[i].is_moving = 0;
        g_motors[i].current_step = 0;
        g_motors[i].target_step = 0;
        g_motors[i].current_step_phase = 0;
        g_motors[i].last_step_tick = 0;
        
        // 初始化PID参数 (需要根据你的电机实测调整)
        g_motors[i].pid.target_speed = 500.0f; // 初始目标速度：200步/秒
        g_motors[i].pid.current_speed = 0.0f;
        g_motors[i].pid.kp = 0.7f;   // 比例系数，调大响应快但易震荡
        g_motors[i].pid.ki = 0.005f;  // 积分系数，消除静差
        g_motors[i].pid.kd = 0.05f;  // 微分系数，抑制超调
        g_motors[i].pid.error_sum = 0.0f;
        g_motors[i].pid.last_error = 0.0f;
        g_motors[i].pid.step_interval_ms = 2; // 初始间隔2ms (100步/秒)
    }
}

void PID_Update(PID_Controller_t*PID)
{
  
  if(PID->target_speed<1.0f)
  {
    PID->step_interval_ms = 0;
    PID->current_speed = 0.0f;
    PID->error_sum = 0.0f;
    PID->last_error = 0.0f;
    return;
  }
  //计算当前速度 (步/秒) = 1000 / 步间隔(ms)
  if(PID->step_interval_ms>0)
    PID->current_speed=1000.0f/PID->step_interval_ms;
  else
    PID->current_speed=0.0f;
  
  float error=PID->target_speed-PID->current_speed;
  PID->error_sum+=error;
  if(PID->error_sum>50.0f)PID->error_sum=50.0f;
  if(PID->error_sum<-50.0f)PID->error_sum=-50.0f;
  
  float delta_error=error-PID->last_error;
  float output=(PID->kp*error)+(PID->ki*PID->error_sum)+(PID->kd*delta_error);
  float new_interval=PID->step_interval_ms-output*0.2f;
  
  if(new_interval < 2.0f) new_interval = 2.0f;      // 最快约500步/秒
  if(new_interval > 100.0f) new_interval = 100.0f; // 最慢10步/秒
  
  PID->step_interval_ms=(uint32_t)new_interval;
  PID->last_error=error;
}

void Motor_Step_Handler(void)
{
  static uint32_t PID_UpdateCount=0;
  PID_UpdateCount++;
  if(PID_UpdateCount>=PID_UPDATE_MS)
  {
    
    for(uint8_t i=0;i<MOTOR_NUM;i++)
    {
        PID_Update(&g_motors[i].pid);
    }
    PID_UpdateCount=0;
  }
  
  uint32_t current_tick=HAL_GetTick();
  for(uint8_t i=0;i<MOTOR_NUM;i++)
  {
    Motor_t*m=&g_motors[i];
    
    if(m->dir==DIR_STOP||m->pid.step_interval_ms==0)
    {
      m->is_moving=0;
      continue;
    }
      
    if(current_tick-m->last_step_tick>=m->pid.step_interval_ms)//达到时间间隔
    {
     
      //根据方向判断相位
      if(m->dir==DIR_UP)
      {
        if(m->current_step>=MAX_STEP)
        {
          m->current_step=MAX_STEP;
          m->is_moving=0;
        }
        else
        {
          m->current_step++;
          m->is_moving=1;
        }

        if(m->current_step<MAX_STEP)
          m->current_step_phase=(m->current_step_phase+1)%4;
      }
      if(m->dir==DIR_DOWN)
      {
        if(m->current_step==0)
        {
           m->current_step=0;
           m->is_moving=0;
        }
        else
        {
           m->current_step--;
           m->is_moving=1;
        }

        if(m->current_step>0)
          m->current_step_phase=(m->current_step_phase+3)%4;
      }
      switch(m->id) 
      {
        case 1: MOTOR1_Rhythm_4_2_4(m->current_step_phase + 1); break; 
        case 2: MOTOR2_Rhythm_4_2_4(m->current_step_phase + 1); break;
        case 3: MOTOR3_Rhythm_4_2_4(m->current_step_phase + 1); break;
        case 4: MOTOR4_Rhythm_4_2_4(m->current_step_phase + 1); break;
      }
      m->last_step_tick=current_tick;
    }
  }
    
}

