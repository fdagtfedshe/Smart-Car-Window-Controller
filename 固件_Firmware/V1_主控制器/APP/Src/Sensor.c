#include "global_def.h"
#include "stdio.h"
#include "stdlib.h"
#include "adc.h"
#include "usart.h"


extern osMessageQueueId_t xQueueSensor;     // 传感器数据队列

void Sensor_Init(SensorData_t *Sensor)
{
  for(uint8_t i=0;i<INFRARED_NUM;i++)
    Sensor->infrared[i]=1;
  Sensor->rain_detected=0;
  Sensor->rain_adc_last_value=0;
  Sensor->rain_adc_now_value=5000;
  
  osMessageQueuePut(xQueueSensor, Sensor, 0, osWaitForever);
}

void Sensor_process(SensorData_t *Sensor)
{
  Sensor->infrared[0]= HAL_GPIO_ReadPin(GPIOA,GPIO_PIN_0);
  Sensor->infrared[1]= HAL_GPIO_ReadPin(GPIOA,GPIO_PIN_1);
  Sensor->infrared[2]= HAL_GPIO_ReadPin(GPIOA,GPIO_PIN_5);
  Sensor->infrared[3]= HAL_GPIO_ReadPin(GPIOA,GPIO_PIN_6);
  
  HAL_ADC_Start(&hadc1);
  Sensor->rain_adc_now_value=HAL_ADC_GetValue(&hadc1);
  int rain_adc_change=Sensor->rain_adc_now_value-Sensor->rain_adc_last_value;
  if(rain_adc_change<-500)
    Sensor->rain_detected=1;
  else
    Sensor->rain_detected=0;
 
  osMessageQueuePut(xQueueSensor, Sensor, 0, osWaitForever);
   Sensor->rain_adc_last_value=Sensor->rain_adc_now_value;
  
  
}