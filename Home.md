# Catalyst - Dual Brushless ESC & AFHDS 2A Receiver

## Table of Contents

<!-- START doctoc generated TOC please keep comment here to allow auto update -->
<!-- DON'T EDIT THIS SECTION, INSTEAD RE-RUN doctoc TO UPDATE -->

- [Catalyst - Dual Brushless ESC \& AFHDS 2A Receiver](#catalyst---dual-brushless-esc--afhds-2a-receiver)
  - [Table of Contents](#table-of-contents)
  - [Functional Overview](#functional-overview)
    - [Specifications](#specifications)
  - [Liability](#liability)
  - [Getting Started](#getting-started)
    - [Powering Catalyst](#powering-catalyst)
  - [Catalyst Power Configurations](#catalyst-power-configurations)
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
  - [LED Status Indicators](#led-status-indicators)
  - [Radio Firmware Upgrading](#radio-firmware-upgrading)
  - [Troubleshooting](#troubleshooting)
  - [Sample Wiring Diagrams](#sample-wiring-diagrams)
    - [Dual Brushless Drive, Single Brushless Weapon Motor](#dual-brushless-drive-single-brushless-weapon-motor)
    - [Dual Brushless Drive, Brushless Weapon Motor, BEC, and Servo](#dual-brushless-drive-brushless-weapon-motor-bec-and-servo)
  - [Soldering Catalyst](#soldering-catalyst)
    - [Secure Catalyst](#secure-catalyst)
    - [Tin Catalyst Pads and wires](#tin-catalyst-pads-and-wires)
    - [Soldering the Wires](#soldering-the-wires)
    - [Next Steps \& Precautions](#next-steps--precautions)
  - [Errata](#errata)
  - [Acknowledgements](#acknowledgements)

<!-- END doctoc generated TOC please keep comment here to allow auto update -->

## Functional Overview

<picture>
  <source 
    media="(prefers-color-scheme: dark)" 
    srcset="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/overview-mk1-dark.webp">
  <source 
    media="(prefers-color-scheme: light)" 
    srcset="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/overview-mk1-light.webp"> 
  <img 
    alt="Overview MK1"
    src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/overview-mk1-dark.webp"
    width="500">
</picture>

### Specifications

- **Input Voltage:** 2–6S(see power section for 5/6s use)
- **Dimensions:** 19 × 29 × 5 mm  
- **Weight:** 4 g  
- **Antenna:** Compact 2.4 GHz chip antenna  
- **Pads:** Castellated for easier soldering  
- **Equivalent Components:** 45 A ESCs  
- **Firmware:** AM32 ESC (preconfigured, user-configurable)  
- **Radio Protocol:** AFHDS 2A  
- **PWM Outputs:** 2 (for weapon ESCs)  
- **Supports:** Mixing and AUX switch for inverting controls  
- **Recommended Robot Weight:** 1 lb – 3 lb  

## Liability

Catalyst is intended for use by individuals with working knowledge of robotics and electronics.  
By using Catalyst, the user accepts full responsibility for proper use, installation, and maintenance.

The manufacturer and distributors are **not liable** for injuries, damages, or losses — direct or indirect — resulting from use or misuse of this product, including property damage, personal injury, or system failure.

Use of Catalyst is entirely **at the user’s own risk**.

## Getting Started

### Powering Catalyst

Use the double-sided power input solder pads to connect a 2–6 S LiPo battery pack.

<img 
  alt="image" 
  src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/powering-catalyst-battery-pads.webp"  
  width="500">


Weapon ESC power wires can also connect to these pads.

<img 
  src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/powering-catalyst-weapon-esc-wires.webp" 
  width="500">

Catalyst is able to be used with a wide range of input voltages, but for 5s-6S operation, special care must be taken to prevent damage from transient voltage spikes generated from weapon systems.

## Catalyst Power Configurations

| **Cell Count** | **Standard** | **HV** |
| :------------- | :----------- | :----- |
| 1s   | 4.20 | 4.35 |
| 2s   | 8.4 | 8.7 |
| 3s   | 12.6 | 13.05 |
| 4s   | 16.8 | 17.4 |
| 5s ⚠️ | 21 | 21.75 |
| 6s 🔥 | 25.2 | 26.1 |

> <hr/>
> ⚠️ **5S WARNING**  
> An external capacitor and spike absorber are recommended for beetle use and beyond.  
>   
> 🔥 **6S CRITICAL WARNING**  
> An external capacitor and spike absorber are required to prevent permanent damage.  
> <hr/>

### Connecting Motors

The AM32 ESC design is well suited for 1lb and 3lb robots, but has been tested in some larger bots.
- Connect motors to the three solder pads for each drive side.  
- **Top pads:** Left motor  
- **Bottom pads:** Right motor  
- Drive sides are labeled on the back for reference.

<img
  src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/connecting-motors-motor-wires.webp"  
  alt="motor_wires"
  width="500">

### PWM Outputs

Two solder pads provide PWM outputs for servos or external ESCs.  
> ⚠️ If using a servo, use a BEC — Catalyst does **not** include one.
Sample wiring diagrams are included later in the manual


## Transmitter Binding

- Catalyst enters pairing mode automatically on first power-up (blue flashing LED).  
- If already paired and no connection within 60s, it re-enters bind mode.  
- **Solid blue LED** indicates successful connection.
- **Solid red LED** only indicates radio is already paired to a transmitter. Either turn on that controller to bind it to Catalyst, or wait 60 sec to reenter binding mode (blinking blue LED)

## Driving Mode

- If the transmitter connects **>5 s** after power-up, Catalyst enters **configuration mode**.  
- To enter driving mode, move drive stick, and the motors will arm

## Transmitter Setup

Most transmitters default to **Mode 2**:  
- Left stick: Weapon (channels 3 & 4)  
- Right stick: Drive  

Map **channel 5** to an AUX switch for radio configuration and drive-invert features.  
This is usually unmapped by default — refer to your transmitter’s manual.

## Integration Considerations

- Protect Catalyst (heat shrink or Kapton tape) after wiring is verified.  
- Avoid placing Catalyst near large metal or carbon fiber surfaces.  
- Do not constrain the board such that components near edges are stressed or broken.
- Always inspect solder joints and look for shorts between pads before powering Catalyst
- Always use a short-saver on first power up after installing Catalyst. This can catch electric issues that could damage your bot.

## Channel Mapping

| **Channel** | **Function** |
|:----------|:-----------|
| 1 | Steering (Left/Right) |  
| 2 | Throttle (Forward/Backward) |  
| 3 | Weapon (PWM 1 Output) |  
| 4 | Weapon (PWM 2 Output) |  
| 5 | Invert throttle (Driving mode) / Configuration (Config mode) |  

## Failsafe

Catalyst’s MCU provides both **drive** and **weapon** failsafes.  
No transmitter setup required — loss of signal turns off all outputs.

## Radio Configuration Mode

Catalyst supports persistent radio configuration.

**To enter configuration mode:**
1. Turn transmitter **off**.  
2. Turn Catalyst **off**.  
3. Turn Catalyst **on**.  
4. After 5 s, turn transmitter **on**.  

The red LED blinks at around a 1Hz rate while in configuration mode. Once the drive stick has been moved, the Catalyst will exit configuration mode and enable its outputs.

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

## AM32 Configuration

Catalyst uses open-source **AM32 ESC firmware** and supports configuration for both left and right motors. The default configuration matches [RR’s brushless MK3/4 motors](https://repeat-robotics.com/products/repeat-mini-mk4).

If further configuration is needed, and AM32 configuration is enabled, you can configure AM32 settings by following these steps:
1. Connect AM32 Programmer signal pin to appropriate weapon PWM pad **CH3 = Right Motor ESC, CH4 = Left Motor RSC**  
   <img
   src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/am32-configuration-config-pins.webp"  
   alt="motor_wires"
   width="500">

   > **NOTE:** Only one motor can be configured at a time. Repeat steps for other motor as needed.
2. Connect AM32 Programmer GND wire to Catalyst GND pad.
3. Connect battery to Catalyst power input pads **VBAT/GND**.  
4. Connect ESC programmer to computer.
5. Power Catalyst (leave remote off).  
   - With AM32 Configuration enabled (default), the red LED will blink ~1Hz, indicating it's ready for configuration

     <img
     src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/led-am32-config-mode.webp"  
     alt="motor_wires"
     height="150">
6. Use https://am32.ca/configurator or similar, to connect to the programmer, and configure settings as desired
   - Repeat for other drive side by using other weapon PWM pad
7. Remove wires after configuration, Catalyst will startup normally once the programmer is disconnected.

> **NOTE:** If your weapon ESC or servo seems to trigger AM32 configuration mode unintentionally, you'll need to toggle off the AM32 configuration. See the [Radio Configuration Mode](#radio-configuration-mode) section for details.

## LED Status Indicators

Catalyst has two status indicators in the form of a red and a blue LED. In general, the blue LED indicates radio status and the red LED indicates power and config status. A blinking red LED corresponds to a config mode (AM32 or radio), and a blinking blue LED means no Tx connected. Both LEDs will be solid when paired and ready. 

Full details are in the table below, but the most useful things to know are:

- The blue LED will blink rapidly when it's ready to be paired
- The blue LED will be solid when the Radio is connected
- The blue LED will blink quickly once, then stay off for about 1 second when the radio is bound to a transmitter but is disconnect (e.g., transmitter is turned off)
- The red LED will blink when in config mode and is solid during normal operation
  - Config mode is entered 5 seconds after no transmitter is detected, either on power up or after losing connection

| **LED Behavior / Operational Mode**      | **Blue**                    | **Red**                   | **Example**                                                                                                                                      |
| :-------------------------------------- | :--------------------------- | :------------------------ | :--------------------------------------------------------------------------                                                                      |
| Radio Connected (Normal Use)             | Solid                       | Solid                     | <img src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/led-radio-connected-normal.webp" height="100">               |
| Radio Pairing Mode                       | Quick Blink                 | Solid                     | <img src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/led-radio-pairing-mode.webp" height="100">                   |
| Radio Connected + Radio Config Mode      | Solid                       | Slow Blink                | <img src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/led-radio-connected-and-radio-config.webp" height="100">     |
| Radio Pairing Mode + Radio Config Mode   | Quick Blink                 | Slow Blink                | <img src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/led-radio-pairing-and-radio-config.webp" height="100">       |
| Radio Disconnected + Radio Config Mode   | Quick Blink, Long Off       | Slow Blink                | <img src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/led-radio-disconnected-and-radio-config.webp" height="100">  |
| Radio Config Change Acknowledged         | Blink *N* Times<sup>1</sup> | Off                       | <img src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/led-radio-config-change-ack.webp" height="100">              |
| AM32 Config Mode                         | Off                         | Slow Blink                | <img src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/led-am32-config-mode.webp" height="100">                     |
| Catalyst Hardware Fault                  | Off                         | Quick Blink, Long Off     | <img src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/led-hardware-fault.webp" height="100">                       |

<sub><sup>1</sup>The blue LED will blink the same number of times you flipped the switch. This is to confirm your choice was registered. In the example gif, the switch was flipped 5 times so the blue LED blinks 5 times.</sub>

## Radio Firmware Upgrading

> **NOTE:** this is separate from AM32 ESC firmware upgrading, which is also possible. See the [AM32 Configuration](#am32-configuration) section for more details on upgrading AM32.

Catalyst supports user firmware updates of the radio firmware. Soldering an AM32 programmer to the PRG test point and running a SW utility (coming soon) will allow users to access bug fixes and enhancements throughout the evolution of this product. 

<!-- TODO: Make this a real image to match the style of the rest of this doc -->
<img
  src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/radio-firmware-upgrade-prg-pin.webp"  
  alt="PRG pin location"
  width="500">

## Troubleshooting

*Coming Soon*

## Sample Wiring Diagrams

### Dual Brushless Drive, Single Brushless Weapon Motor

<img 
  alt="image" 
  src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/wiring-dual-drive-single-weapon.webp"
  width="100%">

### Dual Brushless Drive, Brushless Weapon Motor, BEC, and Servo

<img 
  alt="image" 
  src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/wiring-dual-drive-weapon-bec-servo.webp"
  width="100%">

## Soldering Catalyst

Some basic info on how to be successful when soldering Catalyst and other combat-related electronics.

### Secure Catalyst

It is important to secure what you're soldering to avoid being burned or damaging parts. If using an alligator-clip style holder, please clamp it to the FET/CAP potion of the board, and not over the passives and ICs. These parts are larger and more secure to take a bit of firm pressure. Clips that are too strong could still damage catalyst, proceed with caution.

<img
  src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/20251209_232815.webp"
  alt="20251209_232815"
  width="500">

### Tin Catalyst Pads and wires

Catalyst has a high thermal mass and it is important to use enough heat to fully melt the solder, but not too much to cause damage to the solder pads or wiring. For best soldering results, tin your pads and wires first! Apply a generous amount of solder to all pads you intend to use. Trim exposed wire lengths to be similar to pad length to avoid excess shorting risks.

<img
  src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/20251209_233037.webp"
  alt="20251209_233037"
  width="500">

<img
  src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/20251209_233153.webp"
  alt="20251209_233153"
  width="500">

<img
  src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/20251209_233731.webp"
  alt="20251209_233731"
  width="500">

<img
  src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/20251209_233410.webp"
  alt="20251209_233410"
  width="500">

### Soldering the Wires

With the wires and pads tinned, all you have to do now is hold each wire to the pad, and heat it up with your soldering iron. Add flux if your solder is having a hard time flowing. You may also need to increase your heat if you're not fully melting the solder.

Some examples of fully soldered joints(leaded solder, no clean flux), minimized conductor exposure from each wire.

The battery and switch wires.

<img
  src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/20251209_233232.webp"
  alt="20251209_233232"
  width="500">

The weapon ESC wires

<img
  src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/20251209_233441.webp"
  alt="20251209_233441"
  width="500">

The drive motor wires

<img
  src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/20251209_233834.webp"
  alt="20251209_233834"
  width="500">

The weapon ESC signal wire

<img
  src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/20251209_234043.webp"
  alt="20251209_234043"
  width="500">

### Next Steps & Precautions

It's important to test your hardware before sealing everything up with tape. 
1. **Before first power on, double check for obvious short circuits between adjacent wires, and solder pads.** 
2. It is recommended to power your bot for the first time with a short-saver or some kind of over current protection. You can save Catalyst, as well as the rest of your bot if you have a short. 
3. **Please test your bot responsibly, elevate wheels off of tables or surfaces, lock weapons, place in appropriate test box, etc.** 
4. Be careful of carbon fiber parts and exposed solder joints during testing, they can cause shorts and damage your parts.
5. Once you've validated all electrical functionality, you can insulate your solder joints in a number of ways. The easiest I've found is just applying some kapton or similar tape.

<img
  src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/20251209_234154.webp"
  alt="20251209_234154"
  width="500">

<img
  src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/20251209_234206.webp"
  alt="20251209_234206"
  width="500">

## Errata

## Acknowledgements

- [Mark Robson and Malenki-Nano](https://github.com/MarkR42/malenki-nano/tree/master)  
- [AM32 Team](https://github.com/AlkaMotors/AM32-MultiRotor-ESC-firmware)
