#ifndef UART_TO_CAN
#define UART_TO_CAN

#include "global_def.h"
void Uart_CommProcess(UART_CAN_SendHandle *handle);
void UartCanInit(UART_CAN_SendHandle *handle);

#endif