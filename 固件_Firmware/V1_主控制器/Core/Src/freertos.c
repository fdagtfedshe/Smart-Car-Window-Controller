/* USER CODE BEGIN Header */
/**
  ******************************************************************************
  * File Name          : freertos.c
  * Description        : Code for freertos applications
  ******************************************************************************
  * @attention
  *
  * Copyright (c) 2026 STMicroelectronics.
  * All rights reserved.
  *
  * This software is licensed under terms that can be found in the LICENSE file
  * in the root directory of this software component.
  * If no LICENSE file comes with this software, it is provided AS-IS.
  *
  ******************************************************************************
  */
/* USER CODE END Header */

/* Includes ------------------------------------------------------------------*/
#include "FreeRTOS.h"
#include "task.h"
#include "main.h"
#include "cmsis_os.h"

/* Private includes ----------------------------------------------------------*/
/* USER CODE BEGIN Includes */
#include "global_def.h"
#include "motor_task.h"
#include "system.h"
#include "Sensor.h"
#include "UART_TO_CAN.H"
/* USER CODE END Includes */

/* Private typedef -----------------------------------------------------------*/
/* USER CODE BEGIN PTD */
// ===================== 全局变量声明 =====================
osMessageQueueId_t xQueueSensor;     // 传感器数据队列
osMessageQueueId_t xQueueControl;    // 控制命令队列  

SystemState_t g_system_state;
extern Motor_t g_motors[MOTOR_NUM];

/* USER CODE END PTD */

/* Private define ------------------------------------------------------------*/
/* USER CODE BEGIN PD */

/* USER CODE END PD */

/* Private macro -------------------------------------------------------------*/
/* USER CODE BEGIN PM */

/* USER CODE END PM */

/* Private variables ---------------------------------------------------------*/
/* USER CODE BEGIN Variables */

/* USER CODE END Variables */
/* Definitions for defaultTask */
osThreadId_t defaultTaskHandle;
const osThreadAttr_t defaultTask_attributes = {
  .name = "defaultTask",
  .stack_size = 128 * 4,
  .priority = (osPriority_t) osPriorityNormal,
};
/* Definitions for ControlTask */
osThreadId_t ControlTaskHandle;
const osThreadAttr_t ControlTask_attributes = {
  .name = "ControlTask",
  .stack_size = 512 * 4,
  .priority = (osPriority_t) osPriorityNormal7,
};
/* Definitions for SensorTask */
osThreadId_t SensorTaskHandle;
const osThreadAttr_t SensorTask_attributes = {
  .name = "SensorTask",
  .stack_size = 256 * 4,
  .priority = (osPriority_t) osPriorityAboveNormal7,
};
/* Definitions for CANComTask */
osThreadId_t CANComTaskHandle;
const osThreadAttr_t CANComTask_attributes = {
  .name = "CANComTask",
  .stack_size = 256 * 4,
  .priority = (osPriority_t) osPriorityLow7,
};
/* Definitions for status_mutex */
osMutexId_t status_mutexHandle;
const osMutexAttr_t status_mutex_attributes = {
  .name = "status_mutex"
};

/* Private function prototypes -----------------------------------------------*/
/* USER CODE BEGIN FunctionPrototypes */

/* USER CODE END FunctionPrototypes */

void StartDefaultTask(void *argument);
void StartControlTask(void *argument);
void StartSensorTask(void *argument);
void StartCANComTask(void *argument);

void MX_FREERTOS_Init(void); /* (MISRA C 2004 rule 8.1) */

/**
  * @brief  FreeRTOS initialization
  * @param  None
  * @retval None
  */
void MX_FREERTOS_Init(void) {
  /* USER CODE BEGIN Init */

  /* USER CODE END Init */
  /* Create the mutex(es) */
  /* creation of status_mutex */
  status_mutexHandle = osMutexNew(&status_mutex_attributes);

  /* USER CODE BEGIN RTOS_MUTEX */
  /* add mutexes, ... */
  /* USER CODE END RTOS_MUTEX */

  /* USER CODE BEGIN RTOS_SEMAPHORES */
  xQueueControl = osMessageQueueNew(10, sizeof(MotorCmd_t), NULL);
  if(xQueueControl == NULL) Error_Handler();
  
  xQueueSensor = osMessageQueueNew(8, sizeof(SensorData_t), NULL);
  if(xQueueSensor == NULL) Error_Handler();
  /* USER CODE END RTOS_SEMAPHORES */

  /* USER CODE BEGIN RTOS_TIMERS */
  /* start timers, add new ones, ... */
  /* USER CODE END RTOS_TIMERS */

  /* USER CODE BEGIN RTOS_QUEUES */
  /* add queues, ... */
  /* USER CODE END RTOS_QUEUES */

  /* Create the thread(s) */
  /* creation of defaultTask */
  defaultTaskHandle = osThreadNew(StartDefaultTask, NULL, &defaultTask_attributes);

  /* creation of ControlTask */
  ControlTaskHandle = osThreadNew(StartControlTask, NULL, &ControlTask_attributes);

  /* creation of SensorTask */
  SensorTaskHandle = osThreadNew(StartSensorTask, NULL, &SensorTask_attributes);

  /* creation of CANComTask */
  CANComTaskHandle = osThreadNew(StartCANComTask, NULL, &CANComTask_attributes);

  /* USER CODE BEGIN RTOS_THREADS */
  /* add threads, ... */
  /* USER CODE END RTOS_THREADS */

  /* USER CODE BEGIN RTOS_EVENTS */
  /* add events, ... */
  /* USER CODE END RTOS_EVENTS */

}

/* USER CODE BEGIN Header_StartDefaultTask */
/**
  * @brief  Function implementing the defaultTask thread.
  * @param  argument: Not used
  * @retval None
  */
/* USER CODE END Header_StartDefaultTask */
void StartDefaultTask(void *argument)
{
  /* USER CODE BEGIN StartDefaultTask */
   MotorCmd_t cmd = {0};
   system_init(&cmd);
  /* Infinite loop */
  for(;;)
  {
    system_process(&cmd);
    osDelay(10);
  }
  /* USER CODE END StartDefaultTask */
}

/* USER CODE BEGIN Header_StartControlTask */
/**
* @brief Function implementing the ControlTask thread.
* @param argument: Not used
* @retval None
*/
/* USER CODE END Header_StartControlTask */
void StartControlTask(void *argument)
{
  /* USER CODE BEGIN StartControlTask */
   MotorCmd_t cmd;
   osStatus_t status;
  /* Infinite loop */
  for(;;)
  {
    status=osMessageQueueGet(xQueueControl,&cmd,NULL,osWaitForever);
    
    if(status==osOK)
    {
      for(uint8_t i=0;i<MOTOR_NUM;i++)
      {
        if(cmd.target_motor_id==0xff||cmd.target_motor_id==i+1)
        {
          if(cmd.is_stop)
          {
            g_motors[i].dir=DIR_STOP;
            g_motors[i].pid.target_speed=0.0f;
          }
          else
          {
            g_motors[i].dir=cmd.dir;
            g_motors[i].pid.target_speed=MOTOR_SPEED;
          }
        }
      }
      
      if(osMutexAcquire(status_mutexHandle, 200) == osOK) // 等待最多100ms
      {
          g_system_state.last_cmd = cmd;
          osMutexRelease(status_mutexHandle); // 释放锁
      }
    }
    
    
    osDelay(10);
  }
  /* USER CODE END StartControlTask */
}

/* USER CODE BEGIN Header_StartSensorTask */
/**
* @brief Function implementing the SensorTask thread.
* @param argument: Not used
* @retval None
*/
/* USER CODE END Header_StartSensorTask */
void StartSensorTask(void *argument)
{
  /* USER CODE BEGIN StartSensorTask */
  SensorData_t sensor;
  Sensor_Init(&sensor);
  osStatus_t status;
  /* Infinite loop */
  for(;;)
  {
    Sensor_process(&sensor);
    
    status = osMessageQueuePut(xQueueSensor, &sensor, 0, 100);
    if(status==osOK)
    {
      
      if(osMutexAcquire(status_mutexHandle, 200) == osOK)
      {
          g_system_state.sensor = sensor; // 复制到全局状态
          osMutexRelease(status_mutexHandle);
      }
    }
      
    
    
    osDelay(50);
  }
  /* USER CODE END StartSensorTask */
}

/* USER CODE BEGIN Header_StartCANComTask */
/**
* @brief Function implementing the CANComTask thread.
* @param argument: Not used
* @retval None
*/
/* USER CODE END Header_StartCANComTask */
void StartCANComTask(void *argument)
{
  /* USER CODE BEGIN StartCANComTask */
  UART_CAN_SendHandle handle;
  UartCanInit(&handle);
  /* Infinite loop */
  for(;;)
  {
    Uart_CommProcess(&handle);
    osDelay(80);
  }
  /* USER CODE END StartCANComTask */
}

/* Private application code --------------------------------------------------*/
/* USER CODE BEGIN Application */

/* USER CODE END Application */

