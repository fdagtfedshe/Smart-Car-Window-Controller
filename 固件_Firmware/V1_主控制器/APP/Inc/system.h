#ifndef SYSTEM
#define SYSTEM

#include "global_def.h"

void system_process(MotorCmd_t *cmd);
void system_init(MotorCmd_t*cmd);

void key_process();//放在定时器扫描

void UART1_process(MotorCmd_t *cmd,SensorData_t *sensor);
void UART2_process(MotorCmd_t*cmd,SensorData_t *sensor);

#endif