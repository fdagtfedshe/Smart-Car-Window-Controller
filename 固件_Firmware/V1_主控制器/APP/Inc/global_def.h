#ifndef GLOBAL_DEF_H
#define GLOBAL_DEF_H

#include "main.h"
#include "cmsis_os2.h"  

// ===================== 系统常量 =====================
#define MOTOR_NUM                  4       // 电机数量
#define INFRARED_NUM               4       // 红外传感器数量
#define MOTOR_SPEED               500.0f   // 正常速度 (步/秒)
#define PID_UPDATE_MS              5       // PID更新周期 (ms)
#define LONG_KEY_TIME             500      // 长按时间阈值
#define MAX_STEP                  5000      //车窗高度
#define STRING_LENGTH             40       //串口缓冲数组长度
#define BOOTH_MOTOR1_UP           'A'      //蓝牙控制电机1上升
#define BOOTH_MOTOR1_DOWN         'B'      //蓝牙控制电机1下降
#define BOOTH_MOTOR2_UP           'C'      //蓝牙控制电机2上升
#define BOOTH_MOTOR2_DOWN         'D'      //蓝牙控制电机2下降
#define BOOTH_MOTOR3_UP           'E'      //蓝牙控制电机3上升
#define BOOTH_MOTOR3_DOWN         'F'      //蓝牙控制电机3下降
#define BOOTH_MOTOR4_UP           'G'      //蓝牙控制电机4上升
#define BOOTH_MOTOR4_DOWN         'H'      //蓝牙控制电机4下降
#define BOOTH_ALL_UP              'I'      //蓝牙控制所有电机上升
#define BOOTH_ALL_DOWN            'J'      //蓝牙控制所有电机下降
        
#define VOICE_MOTOR1_UP           'a'      //语音控制电机1上升
#define VOICE_MOTOR1_DOWN         'b'      //语音控制电机1下降
#define VOICE_MOTOR2_UP           'c'      //语音控制电机2上升
#define VOICE_MOTOR2_DOWN         'd'      //语音控制电机2下降
#define VOICE_MOTOR3_UP           'e'      //语音控制电机3上升
#define VOICE_MOTOR3_DOWN         'f'      //语音控制电机3下降
#define VOICE_MOTOR4_UP           'g'      //语音控制电机4上升
#define VOICE_MOTOR4_DOWN         'h'      //语音控制电机4下降
#define VOICE_ALL_UP              'i'      //语音控制所有电机上升
#define VOICE_ALL_DOWN            'j'      //语音控制所有电机下降

#define CAN_RETRY_COUNT            3       //最大重传次数
#define RETRY_INTERVAL_MS         500      //重传间隔
#define CAN_SIM_PRIORITY           4       //本帧的优先级越小越高0-15

// ===================== 枚举类型 =====================
// 控制模式枚举
typedef enum {
    CTRL_MODE_MANUAL = 0,  // 手动模式
    CTRL_MODE_BLUETOOTH,   // 蓝牙模式  
    CTRL_MODE_VOICE,       // 语音模式
    CTRL_MODE_MAX
} CtrlMode_t;

// 电机工作模式枚举
typedef enum {
    MOTOR_MODE_SINGLE = 0, // 单电机模式
    MOTOR_MODE_ALL_SYNC    // 多电机同步模式
} MotorMode_t;

// 运动方向枚举
typedef enum {
    DIR_STOP = 0,   // 停止
    DIR_UP,         // 上升
    DIR_DOWN        // 下降
} Direction_t;

typedef enum {
    NO_PUSH=0,            //无按键按下
    MOTOR_SHORT_UP,       // 上升短按
    MOTOR_SHORT_DOWN,     // 下降短按
    MODE,                 // 模式切换键
    SINGLE,               // 单电机控制模式键
    ALL_SYNC,             // 多电机控制模式键
    MOTOR_LONG_UP,        // 上升长按
    MOTOR_LONG_DOWN,      // 下降长按
} Key_t;                 

// 故障类型枚举
typedef enum {
    FAULT_NONE = 0,          // 无故障
    FAULT_IWDG_RESET = 1,    // IWDG超时复位
    FAULT_WWDG_RESET = 2,    // WWDG超时复位
    FAULT_WWDG_WINDOW = 3,   // WWDG喂狗窗口错误
    FAULT_SENSOR_ERR = 4,    // 传感器数据异常
    FAULT_MOTOR_DRIVE = 5,   // 电机驱动无响应
    FAULT_QUEUE_BLOCK = 6,   // 消息队列阻塞
    FAULT_CRC_CHECK = 7      // CAN帧CRC校验失败
} FaultType_t;
// ===================== 结构体定义 =====================
// PID参数结构体 (用于调速)
typedef struct {
    float target_speed;     // 期望速度 (步/秒)
    float current_speed;    // 当前速度 (步/秒)
    float kp, ki, kd;       // PID系数
    float error_sum;        // 误差积分
    float last_error;       // 上次误差
    uint32_t step_interval_ms; // 计算出的步间间隔(毫秒)
} PID_Controller_t;

// 单个电机状态
typedef struct {
    uint8_t id;                     // 电机ID: 1-4
    Direction_t dir;                // 当前方向
    uint8_t is_moving;              // 是否在动
    int32_t current_step;           // 当前绝对步数 (用于计算车窗位置%)
    int32_t target_step;            // 目标步数 (未来可做位置闭环)
    uint8_t current_step_phase;     // 当前步序 (0-3，对应你的函数case)
    PID_Controller_t pid;           // 这个电机的PID调速器
    uint32_t last_step_tick;        // 上次步进的时间戳(ms)
} Motor_t;

// 传感器数据结构体
typedef struct {
    uint8_t infrared[INFRARED_NUM]; // 红外数字信号0触发
    uint32_t rain_adc_now_value;    // 雨水ADC现值
    uint32_t rain_adc_last_value;  // 雨水ADC旧值
    uint8_t rain_detected;          // 1有雨,0无雨
} SensorData_t;

// 控制命令结构体
typedef struct {
    uint8_t ctrl_mode;              // 控制模式
    uint8_t motor_mode;             // 电机模式  
    uint8_t target_motor_id;        // 目标电机ID (0xFF=全部电机)
    Direction_t dir;               // 运动方向
    uint8_t is_stop;               // 是否为停止命令
} MotorCmd_t;

typedef struct {
    SensorData_t sensor;        // 传感器数据
    MotorCmd_t last_cmd;        // 最后收到的控制命令
} SystemState_t;

typedef struct {

  uint8_t tx_buff[10];
  uint8_t retry_count;         //当前重传次数
  uint32_t next_send_ms;       //下次发送时间戳
  uint8_t is_pending;            //是否有待发送数据
  
}UART_CAN_SendHandle;


#endif /* GLOBAL_DEF_H */