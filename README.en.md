# English Version of Project README

## 📖 Project Introduction

This project implements an **Automotive Window Controller** with **Multi-mode Control, Active Safety Protection, and Intelligent Decision-Making**. It is not only a fully functional embedded system but also records a complete engineering journey of "development - iteration - problem-solving" in practice.

- **Core Functions**: Supports three control modes (**Manual, Bluetooth, Voice**), with core features including **Infrared Anti-pinch, Rain-Activated Automatic Window Closing, and Stepper Motor PID Speed Regulation**.
- **Unique Value**: The project includes **two hardware versions**:
  - **`V1 Stable Version`**: Fully tested with all functions stable and reliable, which can be directly reproduced.
  - **`V2 Exploration Version`**: A hardware upgrade solution integrated with CAN Bus, but with unresolved driver challenges — **open-sourced for hardware enthusiasts to research and overcome**.
- **Professional Practice**: At the software level, it fully implements FreeRTOS-based multi-task scheduling and custom communication protocols, and demonstrates the data interaction standards of vehicle networks through **UART-simulated CAN Data Stream**.

---

## 🗺️ Project Navigation & Quick Start

If you are new to this project, please read the following in order:

### 1. For Developers Who Only Want to Understand or Quickly Reproduce

👉 **Go directly to the [Firmware_Firmware](./固件_Firmware) directory**
It contains all **stable and workable** hardware designs, firmware source codes, and documentation. You can quickly build a fully functional intelligent window controller based on this.

### 2. For Developers Who Wish to Conduct In-Depth Research or Challenge Hardware

- **Explore Hardware Upgrades**: Check [V2_Development_Board](./V2_开发板) to learn about the optimized design and unresolved challenges of the V2 version.
- **Understand Communication Protocols**: Read [Detailed Communication Protocol](./通信协议详解.md) to learn about the data formats inside and outside the system.
- **Review the Full Development Process**: Read [Intelligent Window Controller Project Introduction](./智能车窗控制器项目介绍.md) and [Development Logs & Reflections](./开发日志与反思.md) to understand the complete thinking and decision-making process of the project from conception to launch.
  
  ### 3. Compilation & Burning (V1 Stable Version)
1. **Environment**: Install Keil MDK-ARM (or STM32CubeIDE) and the corresponding STM32 chip support package.
2. **Open Project**: Enter [V1_Main_Controller](./V1_主控制器) and open the `.uvprojx` or `.ioc` project file.
3. **Compile**: According to your development board model, you may need to adjust a small number of pin macro definitions in `main.h`, then compile.
4. **Burning & Testing**: Use tools like ST-Link to burn the firmware, and connect the hardware for testing according to the detailed documentation in `V1_Stable_Release`.

---

## 🧩 System Architecture & Technical Details

### Software Architecture

The system adopts **FreeRTOS** for task scheduling, achieving a modular design with high cohesion and low coupling.

```mermaid
graph TD
 A[Button/Bluetooth/Voice Input] --> B(Control Decision Task);
 C[ADC Sensor Data] --> B;
 B --> D{Safety Logic Judgment};
 D -- Normal --> E[Motor Control Task];
 D -- Anti-pinch/Rain --> F[Emergency Stop/Window Closing];
 E --> G[PID Speed Regulation & GPIO Driver];
 B --> H[Status Packaging Task];
 H --> I[UART Output Status Data Frame];
```

### Notes on Nomenclature

- The directory names (e.g., `./固件_Firmware`, `./V2_开发板`) retain their original Chinese names to ensure consistency with the project file structure; you can rename them as needed (e.g., `./Firmware`, `./V2_Development_Board`).
- The document names (e.g., `通信协议详解.md`) are also kept in Chinese; their English translations are recommended as `Detailed_Communication_Protocol.md`, `Intelligent_Window_Controller_Project_Intro.md`, `Development_Logs_Reflections.md`.

Software architecture description

#### Installation

1. xxxx
2. xxxx
3. xxxx

#### Instructions

1. xxxx
2. xxxx
3. xxxx

#### Contribution

1. Fork the repository
2. Create Feat_xxx branch
3. Commit your code
4. Create Pull Request

#### Gitee Feature

1. You can use Readme\_XXX.md to support different languages, such as Readme\_en.md, Readme\_zh.md
2. Gitee blog [blog.gitee.com](https://blog.gitee.com)
3. Explore open source project [https://gitee.com/explore](https://gitee.com/explore)
4. The most valuable open source project [GVP](https://gitee.com/gvp)
5. The manual of Gitee [https://gitee.com/help](https://gitee.com/help)
6. The most popular members  [https://gitee.com/gitee-stars/](https://gitee.com/gitee-stars/)
