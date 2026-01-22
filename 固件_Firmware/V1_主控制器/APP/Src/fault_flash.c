#include "global_def.h"
#include "stm32f1xx_hal_flash.h"
#include "stm32f1xx_hal_flash_ex.h"

// 擦除Flash扇区（仅擦除故障存储扇区）
static void Flash_Erase_Fault_Sector(void)
{
  FLASH_EraseInitTypeDef flash_erase;
  uint32_t error_addr;//用于擦除擦除的地址
  uint32_t fault_page_addr=FLASH_FAULT_ADDR;
  
  HAL_FLASH_Unlock();//解锁flash
  flash_erase.TypeErase=FLASH_TYPEERASE_PAGES;//按页擦除
  flash_erase.Banks=FLASH_BANK_1;
  flash_erase.PageAddress=fault_page_addr;
  flash_erase.NbPages=1;//仅擦除一页
  
  HAL_FLASHEx_Erase(&flash_erase,&error_addr);//执行擦除
  
  HAL_FLASH_Lock();//锁定flash
  
}

