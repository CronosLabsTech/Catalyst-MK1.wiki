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
- [Errata](#errata)

---

## Functional Overview

<picture>
  <source 
    media="(prefers-color-scheme: dark)" 
    srcset="https://github.com/user-attachments/assets/d1989c24-7ffd-4fc4-a024-70bbd3f5037c">
  <source 
    media="(prefers-color-scheme: light)" 
    srcset="https://github.com/user-attachments/assets/7210fd55-c8af-4838-8fae-00a47d16e9fd"> 
  <img 
    alt="Overview MK1"
    src="https://github.com/user-attachments/assets/d1989c24-7ffd-4fc4-a024-70bbd3f5037c"
    width="500px"
    height="auto">
</picture>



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

<img 
  alt="image" 
  src="https://github.com/user-attachments/assets/8ea9cea2-caec-497d-be5e-4a1538accdbe"  
  width="500px"
  height="auto">


Weapon ESC power wires can also connect to these pads.
<img 
  src="https://github.com/user-attachments/assets/2b23b430-5f94-4555-836a-90603e1adcd6" 
  style="max-width: 100%; width: 100%; height: auto;">


Catalyst is able to be used with a wide range of input voltages, but for 5s-6S operation, special care must be taken to prevent damage from transient voltage spikes generated from weapon systems.

# Catalyst Power Configurations

| **Cell Count** | **Standard** | **HV** |
| :------------- | :----------- | :----- |
| 1s | 4.20 | 4.35 |
| 2s | 8.4 | 8.7 |
| 3s | 12.6 | 13.05 |
| 4s | 16.8 | 17.4 |
| 5s* | 21 | 21.75 |
| 6s** | 25.2 | 26.1 |

> ───────────────────────────────────────────  
> ⚠️ **5S WARNING**  
> An external capacitor and spike absorber are recommended for beetle use and beyond.  
>   
> 🔥 **6S CRITICAL WARNING**  
> An external capacitor and spike absorber are required to prevent permanent damage.  
> ───────────────────────────────────────────



### Connecting Motors
The AM32 ESC design is well suited for 1lb and 3lb robots, but has been tested in some larger bots.
- Connect motors to the three solder pads for each drive side.  
- **Top pads:** Left motor  
- **Bottom pads:** Right motor  
- Drive sides are labeled on the back for reference.

<img
  src="https://github.com/user-attachments/assets/66f26c02-083d-4458-9e69-f5b88d41bfdc"  
  alt="motor_wires"
  style="max-width: 100%; height: auto;">



### PWM Outputs
Two solder pads provide PWM outputs for servos or external ESCs.  
> ⚠️ If using a servo, use a BEC — Catalyst does **not** include one.
Sample wiring diagrams are included later in the manual

---

## Transmitter Binding

- Catalyst enters pairing mode automatically on first power-up (blue flashing LED).  
- If already paired and no connection within 60s, it re-enters bind mode.  
- **Solid blue LED** indicates successful connection.
- **Solid red LED** only indicates radio is already paired to a transmitter. Either turn on that controller to bind it to Catalyst, or wait 60 sec to reenter binding mode (blinking blue LED)

---

## Driving Mode

- If the transmitter connects **>5 s** after power-up, Catalyst enters **configuration mode**.  
- To enter driving mode, move drive stick, and the motors will arm

---

## Transmitter Setup

Most transmitters default to **Mode 2**:  
- Left stick: Weapon (channels 3 & 4)  
- Right stick: Drive  

Map **channel 5** to an AUX switch for radio configuration and drive-invert features.  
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

| **Channel** | **Function** |
|:----------|:-----------|
| 1 | Steering (Left/Right) |  
| 2 | Throttle (Forward/Backward) |  
| 3 | Weapon (PWM 1 Output) |  
| 4 | Weapon (PWM 2 Output) |  
| 5 | Invert throttle (Driving mode) / Configuration (Config mode) |  

---

## Failsafe

Catalyst’s MCU provides both **drive** and **weapon** failsafes.  
No transmitter setup required — loss of signal turns off all outputs.

---

## Radio Configuration Mode

Catalyst supports persistent radio configuration.

**To enter configuration mode:**
1. Turn transmitter **off**.  
2. Turn Catalyst **off**.  
3. Turn Catalyst **on**.  
4. After 5 s, turn transmitter **on**.  

The red LED blinks at around a 1Hz rate while in configuration mode. Once the drive stick has been moved, the Catalyst will exit configuration mode and enable its outputs.

---

## Configuration Commands

Configuration is controlled via **Channel 5** pulses (high = 2000 µs, low = 1000 µs).  
Wait 2 s after pulses; blue LED blinks to confirm.

| **# of Pulses** | **Function** | **Default** |
|--------------|:-----------|:----------|
| 1 | No effect | — |
| 2 | Toggle invert left-hand drive channel | Not inverted |
| 3 | Toggle invert right-hand drive channel | Not inverted |
| 4 | Toggle invert weapon channel 3 | Not inverted |
| 5 | Reset configuration (keep bind settings) | — |
| 6 | Toggle mixing<sup>1</sup> | Mixing disabled |
| 7 | Factory reset (includes transmitter binding) | — |
| 8 | Swap channels 3 & 4 | Ch 3 → PWM 1 / Ch 4 → PWM 2 |
| 9 | Toggle AM32 Configurability | Enabled, see [AM32 Configuration](#am32-configuration) |
| 10 | Toggle servo stretching<sup>2</sup> | Disabled |
| 11 | Toggle full steering sensitivity<sup>3</sup> | Disabled |

<sub><sup>1</sup>Combines throttle and steering for arcade-style drive. Applies exponential curve for smoother control. Disable if your transmitter already mixes channels or your drive system requires independent control.</sub>

<sub><sup>2</sup>Doubles the servo output range by stretching pulses from the standard 1000–2000µs to 500–2500µs (centered at 1500µs). Useful for servos or ESCs that support extended range, giving finer control or more travel.</sub>

<sub><sup>3</sup>When full steering sensitivity is disabled, steering input is halved to reduce turn speed and improve control. Enable for full 100% steering response—useful for robots that need aggressive turning or have naturally sluggish steering. Has no effect if mixing is disabled. </sub>

---

## AM32 Configuration

Catalyst uses open-source **AM32 ESC firmware** and supports configuration for both left and right motors.

Pre-configured for RR’s brushless MK3/4 motors.  


If further configuration is needed, and AM32 configuration is enabled, you can configure AM32 settings by following these steps:
1. Connect AM32 Programmer signal pin to appropriate weapon PWM pad **CH3 = Right Motor ESC, CH4 = Left Motor RSC**  
2. Connect AM32 Programmer GND wire to Catalyst GND pad.
3. Connect battery to Catalyst power input pads **VBAT/GND**.  
4. Connect ESC programmer to computer.
5. Power Catalyst (leave remote off).  
   > With AM32 Configuration enabled (default), the red LED will blink ~1Hz, indicating it's ready for configuration
6. Use https://am32.ca/configurator or similar, to connect to the programmer, and configure settings as desired
   > Repeat for other drive side by using other weapon PWM pad
7. Remove wires after configuration, Catalyst will startup normally once the programmer is disconnected.

Note: If your weapon ESC or servo seems to trigger AM32 configuration mode unintentionally, you'll need to use the radio configuration section to toggle off the AM32 configuration. 

---

## LED Status Indicators
Catalyst has two status indicators in the form of a red and a blue LED. In general, the blue LED indicates radio status and the red LED indicates power and config status. A blinking red LED corresponds to a config mode (AM32 or radio), and a blinking blue LED means no Tx connected. Both LEDs will be solid when paired and ready. 

Full details are in the table below, but the most useful things to know are:

- The blue LED will blink rapidly when it's ready to be paired
- The blue LED will be solid when the Radio is connected
- The blue LED will blink quickly once, then stay off for a period of time when the radio is bound to a transmitter, but cannot find it (usually the transmitter is turned off)
- The red LED will blink when in config mode and is solid during normal operation

| **LED Behavior / Operational Mode**      | **Blue**                  | **Red**                   | **Example**                                                                 |
| :-------------------------------------- | :------------------------ | :------------------------ | :-------------------------------------------------------------------------- |
| Radio Pairing Mode                       | Quick Blink               | Solid                     | <img src="https://github.com/user-attachments/assets/96cf45fc-d1c9-400f-8a3b-a090ec6b7b0d" height="100"> |
| Radio Pairing Mode + Radio Config Mode   | Quick Blink               | Slow Blink                | <img src="https://github.com/user-attachments/assets/d9c9be0a-7a78-4eb7-a8f4-d94aa55d070d" height="100"> |
| Radio Connected + Radio Config Mode      | Solid                     | Slow Blink                | <img src="https://github.com/user-attachments/assets/118281b5-8f1f-477a-91ea-ce08c47024e0" height="100"> |
| Radio Connected (Normal Use)             | Solid                     | Solid                     | <img src="https://github.com/user-attachments/assets/f883ba4b-09eb-4c77-947a-98d9d7323272" height="100"> |
| Radio Config Change Acknowledged         | Blink $$N$$ Times<sup>1</sup> | Off                       | <img src="https://github.com/user-attachments/assets/ca2201f0-1235-46e6-95ef-4de40eccc29e" height="100"> |
| Radio Disconnected + Radio Config Mode   | Quick Blink, Long Off     | Slow Blink                | <img src="https://github.com/user-attachments/assets/d25f4dac-b51d-4ba3-8688-4747837c4d7a" height="100"> |
| AM32 Config Mode                         | Off                       | Slow Blink                | <img src="https://github.com/user-attachments/assets/1d08dba7-64b4-4518-af42-b8c842449387" height="100"> |
| Catalyst Hardware Fault                  | Off                       | Quick Blink, Long Off     | <img src="https://github.com/user-attachments/assets/04cf2f93-9dfc-4827-bc0a-47610d465b9b" height="100"> |

<sub><sup>1</sup>The blue LED will blink the same number of times you flipped the switch. This is to confirm your choice was registered. In the example gif, the switch was flipped 5 times so the blue LED blinks 5 times.</sub>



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
<img 
  alt="image" 
  src="https://github.com/user-attachments/assets/f55bcba3-3168-4386-85a6-ef20f4774891"
  style="max-width: 100%; width: 100%; height: auto;">


### Dual Brushless Drive, Brushless Weapon Motor, BEC, and Servo

<img 
  alt="image" 
  src="https://github.com/user-attachments/assets/7f9e26ab-245b-4ee1-8ef5-ea7de1478426"
  style="max-width: 100%; width: 100%; height: auto;">


---

## Errata

---


## Soldering Catalyst
Some basic info on how to be successful when soldering Catalyst and other combat-related electronics.

### Secure Catalyst
It is important to secure what you're soldering to avoid being burned or damaging parts. If using an alligator-clip style holder, please clamp it to the FET/CAP potion of the board, and not over the passives and ICs. These parts are larger and more secure to take a bit of firm pressure. Clips that are too strong could still damage catalyst, proceed with caution.

<img
  src=https://github.com/user-attachments/assets/1ba49e4b-e121-46dd-b06b-a1aebbdf5038
  alt="20251209_232815"
  style="max-width: 100%; height: auto;">

### Tin Catalyst Pads and wires
Catalyst has a high thermal mass and it is important to use enough heat to fully melt the solder, but not too much to cause damage to the solder pads or wiring. For best soldering results, tin your pads and wires first! Apply a generous amount of solder to all pads you intend to use. Trim exposed wire lengths to be similar to pad length to avoid excess shorting risks.

<img
  src="https://github.com/user-attachments/assets/fd7c8974-e6e0-48ad-9bdb-53c5e52051d5"
  alt="20251209_233037"
  style="max-width: 100%; height: auto;">

<img
  src="https://github.com/user-attachments/assets/74c81880-fe3a-4b47-aa4b-1d2b00619f71"
  alt="20251209_233153"
  style="max-width: 100%; height: auto;">

<img
  src="https://github.com/user-attachments/assets/24df8110-8c05-47ea-aa72-8faffef8e1b3"
  alt="20251209_233731"
  style="max-width: 100%; height: auto;">

<img
  src="https://github.com/user-attachments/assets/8d264275-ec33-4058-86b5-0c5296d85fc7"
  alt="20251209_233410"
  style="max-width: 100%; height: auto;">

### Soldering the Wires
With the wires and pads tinned, all you have to do now is hold each wire to the pad, and heat it up with your soldering iron. Add flux if your solder is having a hard time flowing. You may also need to increase your heat if you're not fully melting the solder.

Some examples of fully soldered joints(leaded solder, no clean flux), minimized conductor exposure from each wire.

The battery and switch wires.
<img
  src="https://github.com/user-attachments/assets/9ad91e03-3fa1-4915-953f-215b41742c57"
  alt="20251209_233232"
  style="max-width: 100%; height: auto;">

The weapon ESC wires
<img
  src="https://github.com/user-attachments/assets/88b4e592-f562-4565-95ad-fbfddf73815c"
  alt="20251209_233441"
  style="max-width: 100%; height: auto;">

The drive motor wires
<img
  src="https://github.com/user-attachments/assets/dce17b6e-264c-40c0-9241-59839f6ed8bc"
  alt="20251209_233834"
  style="max-width: 100%; height: auto;">

The weapon ESC signal wire
<img
  src="https://github.com/user-attachments/assets/94c2529a-c473-4264-a737-eb3c33092d7b"
  alt="20251209_234043"
  style="max-width: 100%; height: auto;">

### Next Steps & Precautions
It's important to test your hardware before sealing everything up with tape. 
1. **Before first power on, double check for obvious short circuits between adjacent wires, and solder pads.** 
2. It is recommended to power your bot for the first time with a short-saver or some kind of over current protection. You can save Catalyst, as well as the rest of your bot if you have a short. 
3. **Please test your bot responsibly, elevate wheels off of tables or surfaces, lock weapons, place in appropriate test box, etc.** 
4. Be careful of carbon fiber parts and exposed solder joints during testing, they can cause shorts and damage your parts.
5. Once you've validated all electrical functionality, you can insulate your solder joints in a number of ways. The easiest I've found is just applying some kapton or similar tape.

<img
  src="https://github.com/user-attachments/assets/1e602bbe-0bc6-4128-a2f3-87dfe84d5b0b"
  alt="20251209_234154"
  style="max-width: 100%; height: auto;">

<img
  src="https://github.com/user-attachments/assets/9e373f8d-8f89-4ff9-9897-99316c227a2f"
  alt="20251209_234206"
  style="max-width: 100%; height: auto;">

