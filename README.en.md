# Smart Car Window Controller

## 📖 Project Overview

This project implements a car window controller with **multi-mode control, active safety protection and intelligent decision-making**. It is not only a fully functional embedded system, but also records a complete engineering process of actual "development-iteration-problem solving".

- **Core Functions**: Supports three control modes of **manual, Bluetooth and voice**, with core features including **infrared anti-pinch, rain automatic window closing, and stepper motor PID speed regulation**.
- **Upper Computer Software**: A matching **PySide6 upper computer software** has been developed, which can **real-time monitor window status and sensor data, and perform control operations** via serial port, forming a complete "hardware + software" solution.
- **Unique Value**: The project includes **two hardware versions**:
  - **`V1 Stable Version`**: Fully tested with all functions stable and reliable, which can be directly reproduced.
  - **`V2 Exploration Version`**: A hardware upgrade solution integrated with CAN bus with unsolved driver challenges, **open-sourced for hardware enthusiasts to research and overcome**.
- **Professional Practice**: At the software level, it fully implements FreeRTOS-based multi-task scheduling and a custom communication protocol, and demonstrates the data interaction standard of vehicle networks through **serial port simulation of CAN data flow**.

---

## 🗺️ Project Navigation & Quick Start

If you are new to this project, please read in the following order:

### 1. For Developers Who Only Want to Understand or Reproduce Quickly

👉 **Go directly to the [Firmware](./固件_Firmware) directory**
It contains all **stable and workable** hardware designs, firmware source codes and documentation. You can quickly build a fully functional smart car window controller based on this.

### 2. For Developers Who Want to Conduct In-Depth Research or Hardware Challenges

- **Explore Hardware Upgrades**: Check [Hardware/V2_Development Board](./硬件_Hardware/V2_开发板) to learn about the optimized design and unsolved challenges of the V2 version.

- **Understand the Communication Protocol**: Read [Communication Protocol Detailed Explanation](./通信协议详解.md) to learn about the data format inside and outside the system.

- **Review the Full Development Process**: Read [Smart Car Window Controller Project Introduction](./智能车窗控制器项目介绍.md) and [Development Logs & Reflections](./开发日志与反思.md) to understand the complete thinking and decision-making process of the project from conception to launch.
  
  ### 3. For Developers Interested in GUI Development and Monitoring Software
  
  👉 **Check the [Tools/PySide6 Upper Computer](./工具_Tools/PySide6上位机) directory**
  This directory contains a cross-platform upper computer software developed based on **PySide6 (Qt for Python)**. It provides:

- **Double Serial Port Management**: Connect the debug serial port and the dedicated car window monitoring serial port at the same time.

- **Data Visualization**: Real-time display of four-way window opening (custom glass effect control), sensor status and control mode.

- **Protocol Parsing**: Automatically parse the 10-byte window status protocol frame and perform CRC verification.

- **Data Logging**: View alarm and communication logs.
  This software is an excellent example for learning **industrial control GUI development**, **serial port communication**, **multi-threading** and **data visualization**. Its detailed learning path and modular code can be found in the associated [PySide6-Learning](https://gitee.com/your-username/PySide6-Learning) repository.
  
  ### 4. Compilation & Flashing (V1 Stable Version)
1. **Environment**: Install Keil MDK-ARM (or STM32CubeIDE) and the corresponding STM32 chip support package.
2. **Open Project**: Enter [Firmware/V1_Main Controller](./固件_Firmware/V1_主控制器) and open the `.uvprojx` or `.ioc` project file.
3. **Compile**: According to your development board model, you may need to adjust a small number of pin macro definitions in `main.h`, then compile.
4. **Flash & Test**: Use tools such as ST-Link to flash the firmware, and connect the hardware for testing according to the detailed documentation in the directory.

---

## 🧩 System Architecture & Technical Details

### Software Architecture

The system adopts **FreeRTOS** for task scheduling, realizing a modular design with high cohesion and low coupling.

```mermaid
graph TD
 A[Key/Bluetooth/Voice Input] --> B(Control Decision Task);
 C[ADC Sensor Data] --> B;
 B --> D{Safety Logic Judgment};
 D -- Normal --> E[Motor Control Task];
 D -- Anti-pinch/Rain --> F[Emergency Stop/Window Closing];
 E --> G[PID Speed Regulation & GPIO Driver];
 B --> H[Status Packaging Task];
 H --> I[UART Status Data Frame Output];
 I --> J[PySide6 Upper Computer];
 J --> K[Data Visualization & User Control];
```

### Hardware Composition

| Functional Module              | Core Device/Solution                                   | Key Description                                                           |
|:------------------------------ |:------------------------------------------------------ |:------------------------------------------------------------------------- |
| **Main Controller**            | STM32F103C8T6 (V1) / STM32F103RCT6 (V2)                | Based on ARM Cortex-M3 core, running FreeRTOS                             |
| **Window Actuator**            | 4 × 28BYJ-48 Stepper Motor                             | Cooperated with ULN2003 Driver Board to simulate four-door window lifting |
| **Anti-pinch Sensor**          | 4 × Slot-type Photoelectric Switch/Infrared Pair Tube  | Real-time detection of obstacles during lifting                           |
| **Rain Sensor**                | Rain/Condensation Detection Module                     | Trigger automatic window closing logic when rain is detected              |
| **Human-Computer Interaction** | Key, HC-05 Bluetooth Module, Speech Recognition Module | Provide three control channels: manual, remote and voice                  |
| **Vehicle Network**            | UART-to-CAN Module (V2) / Serial Port Simulation (V1)  | Package window status into standard data frames for reporting             |

---

## 📄 Open Source License & Acknowledgements

This project is licensed under the **MIT Open Source License**; see the [LICENSE](./LICENSE) file for details.
All forms of communication, learning and secondary development are welcome. If you encounter problems during use or have new improvements, please submit Issues or Pull Requests.

---

**Related Projects & Learning Resources**

- **[PySide6 Learning & Practical Repository](https://gitee.com/your-username/PySide6-Learning)**: Complete development tutorials and modular code for the upper computer software of this project.

- **[Smart Device Vibration Analyzer Project Plan](./智能设备振动分析仪项目规划.md)**: The next advanced project under planning based on the technical accumulation of this project.
  
  # 
