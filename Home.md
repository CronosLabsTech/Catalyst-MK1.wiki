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

### Specifications
- **Input Voltage:** 2–6S  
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

## Safety

### Electrical Hazards
Catalyst operates at voltages high enough to cause sparks or fire if misused.  
- Never short battery leads.  
- Avoid handling powered circuits unless necessary.  
- Use care when soldering — ensure ventilation and beware of hot tools and molten solder.

### Fire Risk
- Only use high-quality, undamaged LiPo batteries (2S–6S).  
- Do **not** operate near flammable materials.  
- Always supervise charging/discharging.  
- Use LiPo-safe charging bags or containers.

### Mechanical Hazards
- Do not test or operate robots where people or pets are present.  
- Secure your robot on a test stand or disable weapons during testing.  
- Spinning weapons and drives can cause injury — always test in a proper test box.

### Chemical and Material Safety
- Follow all safety instructions from battery and solder manufacturers.  
- Dispose of damaged LiPos and e-waste properly.  
- Avoid inhaling fumes from solder or burnt components.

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

<table>
  <tr style="background-color:#e0e0e0; font-weight:bold;">
    <td>Catalyst Power Configurations</td>
    <td>Standard</td>
    <td>HV</td>
  </tr>

  <tr style="font-weight:bold;">
    <td>Cell Count</td>
    <td>4.20</td>
    <td>4.35</td>
  </tr>

  <!-- Light Green Rows -->
  <tr style="background-color:#d9fdd3;">
    <td>2s</td>
    <td>8.4</td>
    <td>8.7</td>
  </tr>

  <tr style="background-color:#d9fdd3;">
    <td>3s</td>
    <td>12.6</td>
    <td>13.05</td>
  </tr>

  <tr style="background-color:#d9fdd3;">
    <td>4s</td>
    <td>16.8</td>
    <td>17.4</td>
  </tr>

  <!-- Light Yellow Row -->
  <tr style="background-color:#fff4b8;">
    <td>5s</td>
    <td>21</td>
    <td>21.75</td>
  </tr>

  <!-- Light Red Row -->
  <tr style="background-color:#ffd6d6;">
    <td>6s</td>
    <td>25.2</td>
    <td>26.1</td>
  </tr>
</table>


### Connecting Motors
The AM32 ESC design supports both 1 lb and 3 lb robots.  
- Connect motors to the three solder pads for each drive side.  
- **Top pads:** Left motor  
- **Bottom pads:** Right motor  
- Drive sides are labeled on the back for reference.

### PWM Outputs
Two solder pads provide PWM outputs for servos or external ESCs.  
> ⚠️ If using a servo, use a BEC — Catalyst does **not** include one.

---

## Transmitter Binding

- Catalyst pairs automatically on first power-up (blue flashing LED).  
- If already paired and no connection within 90 s, it re-enters bind mode.  
- **Solid blue LED** indicates successful connection.

---

## Driving Mode

- If the transmitter connects **>5 s** after power-up, Catalyst enters **configuration mode**.  
- To enter driving mode:  
  - Move drive stick, and you'll hear the motors arm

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

The blue LED blinks (~90% duty cycle) while in configuration mode.  
Mode exits once the weapon channel is centered and throttle is moved.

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

---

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
