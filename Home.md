# Catalyst - Dual Brushless ESC & AFHDS 2A Receiver

---

## Table of Contents
- [Functional Overview](#functional-overview)
- [Safety](#safety)
  - [Electrical Hazards](#electrical-hazards)
  - [Fire Risk](#fire-risk)
  - [Mechanical Hazards](#mechanical-hazards)
  - [Chemical and Material Safety](#chemical-and-material-safety)
- [Liability](#liability)
- [Getting Started](#getting-started)
  - [Powering Catalyst](#powering-catalyst)
  - [Connecting Motors](#connecting-motors)
  - [PWM Outputs](#pwm-outputs)
- [Transmitter Binding](#transmitter-binding)
- [Driving Mode](#driving-mode)
- [Transmitter Setup](#transmitter-setup)
- [Integration Considerations](#integration-considerations)
- [Channel Mapping](#channel-mapping)
- [Failsafe](#failsafe)
- [Radio Configuration Mode](#radio-configuration-mode)
- [Configuration Commands](#configuration-commands)
- [AM32 Configuration](#am32-configuration)
- [Troubleshooting](#troubleshooting)
- [Acknowledgements](#acknowledgements)
- [Sample Wiring Diagrams](#sample-wiring-diagrams)
- [Beta Errata](#beta-errata)

---

## Functional Overview
<img width="600" height="530" alt="image" src="https://github.com/user-attachments/assets/583253ff-303f-4d14-a775-62ed49730af3" />
<img width="600" height="530" alt="Overview MK1" src="https://github.com/user-attachments/assets/971a887c-fe59-4510-a549-be70fdd3616a" />

### Specifications
- **Input Voltage:** 2–6S(see power section for 5/6s use)
- **Dimensions:** 19 × 29 × 5 mm  
- **Weight:** 6 g  
- **Antenna:** Compact 2.4 GHz chip antenna  
- **Pads:** Castellated for easier soldering  
- **Equivalent Components:** 45 A ESCs  
- **Firmware:** AM32 ESC (preconfigured, user-configurable)  
- **Radio Protocol:** AFHDS 2A  
- **PWM Outputs:** 2 (for weapon ESCs)  
- **Supports:** Mixing and AUX switch for inverting controls  
- **Recommended Robot Weight:** 1 lb – 3 lb  

---

## Liability

Catalyst is intended for use by individuals with working knowledge of robotics and electronics.  
By using Catalyst, the user accepts full responsibility for proper use, installation, and maintenance.

The manufacturer and distributors are **not liable** for injuries, damages, or losses — direct or indirect — resulting from use or misuse of this product, including property damage, personal injury, or system failure.

Use of Catalyst is entirely **at the user’s own risk**.

---

## Getting Started

### Powering Catalyst
Use the double-sided power input solder pads to connect a 2–6 S LiPo battery pack.
Weapon ESC power wires can also connect to these pads.

Catalyst is able to be used with a wide range of input voltages, but for 5s-6S operation, special care must be taken to prevent damage from transient voltage spikes generated from weapon systems.

<img width="554" height="306" alt="image" src="https://github.com/user-attachments/assets/606b10ef-84fb-4fa2-bf51-b22634dfd80a" />
# Catalyst Power Configurations

| **Cell Count** | **Standard** | **HV** |
| :------------- | :----------- | :----- |
| **4.20** | 4.20 | 4.35 |
| **2s** | 8.4 | 8.7 |
| **3s** | 12.6 | 13.05 |
| **4s** | 16.8 | 17.4 |
| **5s** | 21 | 21.75 |
| **6s** | 25.2 | 26.1 |


IMPORTANT:
For 5s usage, an external capacitor and spike absorber are recommended for beetle use and beyond.
For 6s usage, an external capacitor and spike absorber are required to prevent permanent damage.

### Connecting Motors
The AM32 ESC design is well suited for 1lb and 3lb robots, but has been tested in some larger bots.
- Connect motors to the three solder pads for each drive side.  
- **Top pads:** Left motor  
- **Bottom pads:** Right motor  
- Drive sides are labeled on the back for reference.

### PWM Outputs
Two solder pads provide PWM outputs for servos or external ESCs.  
> ⚠️ If using a servo, use a BEC — Catalyst does **not** include one.
Sample wiring diagrams are included later in the manual

---

## Transmitter Binding

- Catalyst enters pairing mode automatically on first power-up (blue flashing LED).  
- If already paired and no connection within 90s, it re-enters bind mode.  
- **Solid blue LED** indicates successful connection.
- **Solid red LED only** indicates radio is already paired to a transmitter, connect that controller, or wait for the 90sec delay to reenter binding mode

---

## Driving Mode

- If the transmitter connects **>5 s** after power-up, Catalyst enters **configuration mode**.  
- To enter driving mode, move drive stick, and the motors will arm

---

## Transmitter Setup

Most transmitters default to **Mode 2**:  
- Left stick: Weapon (channels 3 & 4)  
- Right stick: Drive  

Map **channel 5** to an AUX switch for firmware configuration and drive-invert features.  
This is usually unmapped by default — refer to your transmitter’s manual.

---

## Integration Considerations

- Protect Catalyst (heat shrink or Kapton tape) after wiring is verified.  
- Avoid placing Catalyst near large metal or carbon fiber surfaces.  
- Do not constrain the board such that components near edges are stressed or broken.
- Always inspect solder joints and look for shorts between pads before powering Catalyst
- Always use a short-saver on first power up after installing Catalyst. This can catch electric issues that could damage your bot.

---

## Channel Mapping

| Channel | Function | Notes |
|----------|-----------|-------|
| 1 | Steering (Left/Right) |  |
| 2 | Throttle (Forward/Backward) |  |
| 3 | Weapon (PWM 1 Output) |  |
| 4 | Weapon (PWM 2 Output) |  |
| 5 | Invert throttle (Driving mode) / Configuration (Config mode) |  |

---

## Failsafe

Catalyst’s MCU provides both **drive** and **weapon** failsafes.  
No transmitter setup required — loss of signal turns off all outputs.

---

## Radio Configuration Mode

Catalyst supports persistent firmware configuration similar to the Malenki Nano.

**To enter configuration mode:**
1. Turn transmitter **off**.  
2. Turn receiver **off**.  
3. Turn receiver **on**.  
4. After 5 s, turn transmitter **on**.  

The blue LED blinks at around a 1Hz rate while in configuration mode. Once the drive stick has been moved, the Catalyst will exit configuration mode and enable its outputs.

---

## Configuration Commands

Configuration is controlled via **Channel 5** pulses (high = 2000 µs, low = 1000 µs).  
Wait 2 s after pulses; blue LED blinks to confirm.

| # of Pulses | Function | Default |
|--------------|-----------|----------|
| 1 | No effect | — |
| 2 | Toggle invert left-hand drive channel | Not inverted |
| 3 | Toggle invert right-hand drive channel | Not inverted |
| 4 | Toggle invert weapon channel 3 | Not inverted |
| 5 | Reset configuration (keep bind settings) | — |
| 6 | Toggle mixing (Ch 1 & 2 become L/R) | Mixing disabled |
| 7 | Factory reset (includes transmitter binding) | — |
| 8 | Swap channels 3 & 4 | Ch 3 → PWM 1 / Ch 4 → PWM 2 |
| 9 | Toggle AM32 Configuration | AM32 Configuration enabled |
| 10 | Toggle xxxxxxxxxxxxxxx
| 11 | Toggle servo stretching | Disabled |

---

## AM32 Configuration

Catalyst uses open-source **AM32 ESC firmware** and supports configuration for both left and right motors.

Pre-configured for RR’s brushless MK3/4 motors.  
If further configuration is needed:

1. Connect AM32 Programmer signal pin to appropriate weapon PWM pad **CH3 = Right Motor ESC, CH4 = Left Motor RSC**  
2. Connect AM32 Programmer GND wire to Catalyst GND pad.
3. Connect battery to Catalyst power input pads **VBAT/GND**.  
4. Connect ESC programmer to computer.
5. Power Catalyst (leave remote off).  
   > With AM32 Configuration enabled (default), the red LED will blink ~1Hz, indicating it's ready for configuration
6. Use https://am32.ca/configurator or similar, to connect to the programmer, and configure settings as desired
   > Repeat for other drive side by using other weapon PWM pad
7. Remove wires after configuration, Catalyst will startup normally once the programmer is disconnected.

Note: If your weapon ESC or servo seems to trigger AM32 configuration mode unintentionally, you'll need to use the firmware configuration section to toggle off the AM32 configuration. 

---

## LED Status Indicators
<img width="1020" height="124" alt="image" src="https://github.com/user-attachments/assets/00ac2cae-245a-418d-a7db-7455ca60a558" />

## Software Upgrading
Catalyst is set up so that users can update MCU firmware. Soldering an AM32 programmer to the PRG test point and running a provided SW utility will allow users to access bug fixes and enhancements throughout the evolution of this product. 



## Troubleshooting

*(Add notes here as testing continues.)*

---

## Acknowledgements

- [Mark Robson and Malenki-Nano](https://github.com/MarkR42/malenki-nano/tree/master)  
- [AM32 Team](https://github.com/AlkaMotors/AM32-MultiRotor-ESC-firmware)

---

## Sample Wiring Diagrams

### Dual Brushless Drive, Single Brushless Weapon Motor
<img width="494" height="276" alt="image" src="https://github.com/user-attachments/assets/56eb7e62-ba32-4591-8221-0f33dddd1b62" />

### Dual Brushless Drive, Brushless Weapon Motor, BEC, and Servo
<img width="491" height="277" alt="image" src="https://github.com/user-attachments/assets/6ad0bb7b-ec12-42da-b33d-defc5f038dd4" />

---

## Beta Errata

**5-21-25**  
- Second PWM pad was mapped to **channel 6** (not 4) in beta firmware.  
- If transmitter cannot remap channels, use a mix to map Ch 4 → Ch 6.

**5-22-25**  
- Motors spin ~200 rpm faster in one direction.  
- To fix drive imbalance, flip two phase wires on one motor and reverse that channel.

**5-23-25**  
- Built-in mixing is **disabled** by default; update table accordingly.

---
