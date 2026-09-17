# Catalyst - Dual Brushless ESC & AFHDS 2A Receiver

> <hr/>
>
> ⚠️ **AM32 WEB CONFIGURATOR ISSUE**  
> A recent update to the [AM32 web configurator](https://am32.ca/configurator) broke compatibility with Catalyst's AM32 passthrough. If you want to change your Catalyst's AM32 settings and the configurator can't connect, **[update your Catalyst firmware using these instructions](Updating-Catalyst-Firmware)**.  
> This only affects users who want to change AM32 settings. The defaults work for most applications, so most users don't need to do anything.  
> Future production batches sent to our suppliers will come pre-flashed with the fixed firmware. Units already in stock at vendors may still need the update.
>
> <hr/>

## ⚠️ Production Changes

The latest batch of Catalyst is shipping with some changes to the default AM32 configuration settings. 
Use the purchase date below to determine which configuration your board likely has.

### Units purchased **before 4-1-26**
- Default motor KV: 3500KV
- AM32 Config Mode Detection: Enabled

### Units purchased **after 4-1-26**
- Default motor KV: 2060KV
- AM32 Config Mode Detection: Disabled by default
- An AM32 configuration LED behavior bug was fixed

> ⚠️ If you're unsure which version you have, we recommend verifying settings via the steps in the [AM32 Configuration](#am32-configuration).

## Table of Contents

<!-- START doctoc generated TOC please keep comment here to allow auto update -->
<!-- DON'T EDIT THIS SECTION, INSTEAD RE-RUN doctoc TO UPDATE -->


- [Liability](#liability)
- [Functional Overview](#functional-overview)
  - [Specifications](#specifications)
- [Suppliers](#suppliers)
- [Quick Start](#quick-start)
  - [1. Connect Power](#1-connect-power)
  - [2. Connect Motors](#2-connect-motors)
  - [3. PWM Outputs](#3-pwm-outputs)
  - [4. Transmitter Binding](#4-transmitter-binding)
    - [Driving Mode](#driving-mode)
    - [Rebinding](#rebinding)
  - [Sample Wiring Diagrams](#sample-wiring-diagrams)
    - [Dual Brushless Drive, Single Brushless Weapon Motor](#dual-brushless-drive-single-brushless-weapon-motor)
    - [Dual Brushless Drive, Brushless Weapon Motor, BEC, and Servo](#dual-brushless-drive-brushless-weapon-motor-bec-and-servo)
- [Channel Mapping](#channel-mapping)
- [Radio Configuration Mode](#radio-configuration-mode)
  - [Entering configuration mode](#entering-configuration-mode)
  - [Exiting configuration mode](#exiting-configuration-mode)
  - [Configuration Commands](#configuration-commands)
- [AM32 Configuration](#am32-configuration)
  - [Example Configurations (by Batch / Supplier)](#example-configurations-by-batch--supplier)
    - [Units purchased from Repeat Robotics or Palm Beach Bots after 4-1-26 (2060KV default)](#units-purchased-from-repeat-robotics-or-palm-beach-bots-after-4-1-26-2060kv-default)
    - [Units purchased from Just 'Cuz Robotics after 4-1-26 (3000kV default)](#units-purchased-from-just-cuz-robotics-after-4-1-26-3000kv-default)
    - [Units purchased from Fingertech Robotics after 4-1-26 (1500kV default)](#units-purchased-from-fingertech-robotics-after-4-1-26-1500kv-default)
- [LED Status Indicators](#led-status-indicators)
- [Battery Configurations](#battery-configurations)
- [Failsafe](#failsafe)
- [Integration Considerations](#integration-considerations)
- [Radio Firmware Upgrading](#radio-firmware-upgrading)
- [Troubleshooting](#troubleshooting)
  - [Catalyst does not enter binding mode or connect to controller](#catalyst-does-not-enter-binding-mode-or-connect-to-controller)
  - [AM32 web configurator can't connect to Catalyst](#am32-web-configurator-cant-connect-to-catalyst)
  - [Drive motors are spinning slower than expected or compared to RR DESC](#drive-motors-are-spinning-slower-than-expected-or-compared-to-rr-desc)
- [Soldering Catalyst](#soldering-catalyst)
  - [1. Secure Catalyst](#1-secure-catalyst)
  - [2. Tin Catalyst Pads and wires](#2-tin-catalyst-pads-and-wires)
  - [3. Soldering the Wires](#3-soldering-the-wires)
  - [4. Next Steps & Precautions](#4-next-steps--precautions)
- [Acknowledgements](#acknowledgements)

<!-- END doctoc generated TOC please keep comment here to allow auto update -->


## Liability

Catalyst is intended for use by individuals with working knowledge of robotics and electronics.  
By using Catalyst, the user accepts full responsibility for proper use, installation, and maintenance.

The manufacturer and distributors are **not liable** for injuries, damages, or losses — direct or indirect — resulting from use or misuse of this product, including property damage, personal injury, or system failure.

Use of Catalyst is entirely **at the user’s own risk**.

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

Catalyst combines two AM32 based brushless ESCs and an AFHDS 2A receiver into a single, lightweight, compact board. Catalyst has been designed and optimized for for 1lb and 3lb combat robots, but has been successfully tested in larger robots as well. The AM32 firmware is fully configurable and Catalyst supports firmware updates via the same tool used to configure and flash AM32.

### Specifications

- **Input Voltage:** 2–6S (see [Power Configurations](#power-configurations) for 5/6s use)
- **Dimensions:** 19 × 29 × 5 mm  [Step file](https://github.com/CronosLabsTech/Catalyst-MK1/tree/main/Mechanical)
- **Weight:** 4 g  
- **Antenna:** Compact 2.4 GHz chip antenna  
- **Pads:** Castellated for easier soldering  
- **Equivalent Components:** 45 A ESCs  
- **Firmware:** AM32 ESC (preconfigured, user-configurable)  
- **Radio Protocol:** AFHDS 2A  
- **PWM Outputs:** 2 (for weapon ESCs)  
- **Supports:** Mixing and AUX switch for inverting controls  
- **Recommended Robot Weight:** 1 lb – 3 lb  

## Suppliers

Catalyst is available through the following vendors:

- [Repeat Robotics](https://repeat-robotics.com/products/catalyst-dual-brushless-esc-with-integrated-radio?_pos=1&_psq=catakyst&_ss=e&_v=1.0)
- [Palm Beach Bots](https://palmbeachbots.com/products/catalyst-dual-brushless-esc-with-rx-afhds2a?_pos=1&_psq=catalyst&_ss=e&_v=1.0)
- [Just 'Cuz Robotics](https://justcuzrobotics.com/products/catalyst-dual-brushless-esc-with-integrated-rx-afhds2a?_pos=1&_psq=catalyst&_ss=e&_v=1.0)
- [Fingertech Robotics](https://www.fingertechrobotics.com/proddetail.php?prod=Catalyst-MK1)
- [Bristol Bot Builders](https://shop.bristolbotbuilders.com/product/catalyst/)

> ⚠️ Default configuration varies by supplier and purchase date. See [AM32 Configuration](#am32-configuration) for details.
>
> Interested in carrying Catalyst? Please reach out to us at cronoslabstech@gmail.com for vendor inquiries.

## Quick Start

### 1. Connect Power

Use the double-sided power input solder pads to connect a 2–6 S LiPo battery pack. The image below shows battery connector properly soldered to the power pads. They can be soldered on the top or bottom side of the board. 

> ⚠️ Important: Before powering, ensure Catalyst is electrically isolated from any surface or holder used during soldering. This includes carbon fiber panels, which are conductive.

> ⚠️ If using a 5S battery, we strongly recommend using the included external capacitor and a [spike absorber](https://repeat-robotics.com/products/tvs-spike-absorber-1?variant=52073405513909) to prevent damage from voltage spikes. If using a **6S battery, these components are required**.


<img 
  alt="image" 
  src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/powering-catalyst-battery-pads.webp"  
  width="500">


To improve wire management, your weapon ESC power wires can also connect to these pads. The image below shows the battery connector soldered to the top side of the board, and weapon ESC power wires soldered to the bottom side.

<img 
  src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/powering-catalyst-weapon-esc-wires.webp" 
  width="500">

### 2. Connect Motors

The motor pads are labeled **L** (left) and **R** (right) on the bottom of the board for reference. The image below shows two motors correctly soldered to the left and right motor pads. If one motor spins the wrong direction, you can swap any two of its three wires to reverse its direction *or* you can reverse them via [radio configuration](#radio-configuration-mode). By default, the left and right motors spin in opposite directions to provide uniform forward motion out of the box. 

<img
  src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/connecting-motors-motor-wires.webp"  
  alt="motor_wires"
  width="500">

### 3. PWM Outputs

Two solder pads provide PWM outputs for servos or external ESCs. These outputs are bound to channels 3 and 4 of your transmitter. [Sample Wiring Diagrams](#sample-wiring-diagrams) are provided below.

> ⚠️ If using a servo, use a BEC — Catalyst does **not** include one.

### 4. Transmitter Binding
On first power-up, Catalyst enters binding mode automatically (blue LED blinking, see below). Follow your transmitter’s instructions to bind to a new receiver.  
> **NOTE:** After 5 seconds with no transmitter connected, Catalyst enters **radio configuration mode**. The **red LED indicates configuration mode only**; **radio/binding status is exclusively indicated by the blue LED**. If the **blue LED is blinking rapidly** (as shown below), Catalyst is still searching for a transmitter to bind. See [Radio Configuration Mode](#radio-configuration-mode) for details.

<figure>
  <img
    src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/led-radio-pairing-mode.webp"
    alt="After 120s, ready to re-bind"
    width="150">
  <div>
    <sub><i>Radio pairing mode</i></sub>
  </div>
</figure>

#### Driving Mode
If the transmitter connects while in configuration mode (i.e., after 5s, red LED blinking), move the drive stick and the motors will arm.

#### Rebinding
If Catalyst is already paired to a transmitter but it cannot find it, the blue LED will blink once quickly, then stay off for about 1 second. To bind to a new transmitter, keep Catalyst powered on and searching for 120 seconds and it will re-enter binding mode.

<table>
  <tr>
    <td align="center" width="175" valign="top"> <!-- Add some extra width for github padding -->
      <div>
        <img
          src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/led-radio-disconnected-and-radio-config.webp"
          alt="Already paired, but no transmitter connected"
          width="150">
        <br>
        <sub><i>Already paired, but no transmitter connected</i></sub>
      </div>
    </td>
    <td align="center" width="175" valign="top"> <!-- Add some extra width for github padding -->
      <div>
        <img
          src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/led-radio-pairing-and-radio-config.webp"
          alt="After 120s, ready to re-bind"
          width="150">
        <br>
        <sub><i>After 120s, ready to re-bind</i></sub>
      </div>
    </td>
  </tr>
</table>

### Sample Wiring Diagrams

#### Dual Brushless Drive, Single Brushless Weapon Motor

<img 
  alt="image" 
  src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/wiring-dual-drive-single-weapon.webp"
  width="80%">

#### Dual Brushless Drive, Brushless Weapon Motor, BEC, and Servo

<img 
  alt="image" 
  src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/wiring-dual-drive-weapon-bec-servo.webp"
  width="80%">


## Channel Mapping
The table below shows Catalyst’s default channel mapping.  
> **NOTE:** Most transmitters default to **Mode 2**, defined as:  
> - Left stick: Weapon (channels 3 & 4)  
> - Right stick: Drive  

| **Channel** | **Function** |
|:----------|:-----------|
| 1 | Steering (Left/Right) |  
| 2 | Throttle (Forward/Backward) |  
| 3 | Weapon (PWM 1 Output) |  
| 4 | Weapon (PWM 2 Output) |  
| 5 | Invert throttle (in Driving Mode) / Config Select (in [Radio Configuration Mode](#radio-configuration-mode)) | 

## Radio Configuration Mode

Catalyst supports persistent radio configuration.

### Entering configuration mode

1. Turn transmitter **off**
2. After 5s, the red LED will start blinking
3. Turn transmitter **on**

> **NOTE:** Catalyst will also enter configuration mode if no transmitter is connected within 5s of power-up.

The images below shows Catalyst in radio configuration mode for both transmitter **off** and transmitter **on**.

<table cellspacing="12" cellpadding="0">
  <tr>
    <td align="center" width="175" valign="top"> <!-- Add some extra width for github padding -->
      <div>
        <img
          src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/led-radio-disconnected-and-radio-config.webp"
          alt="Already paired, but cannot find transmitter"
          width="150">
        <br>
        <sub><i>In config mode, waiting for transmitter</i></sub>
      </div>
    </td>
    <td align="center" width="175" valign="top"> <!-- Add some extra width for github padding -->
      <div>
        <img
          src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/led-radio-connected-and-radio-config.webp"
          alt="After 120s, ready to re-bind"
          width="150">
        <br>
        <sub><i>In config mode, transmitter connected</i></sub>
      </div>
    </td>
  </tr>
</table>

### Exiting configuration mode

To exit configuration mode, move the drive stick. Catalyst will exit configuration mode and enable its drivers. The red LED will turn solid, indicating normal operation.

<figure>
  <img
    src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/led-radio-connected-normal.webp"
    alt="After 120s, ready to re-bind"
    width="150">
  <div>
    <sub><i>Status LEDs when connected and armed</i></sub>
  </div>
</figure>

### Configuration Commands

Configuration is controlled via **Channel 5** pulses (high = 2000 µs, low = 1000 µs). When in configuration mode, flipping the AUX switch mapped to channel 5 the desired number of times will issue a command. The blue LED will then blink the same number of times to confirm your choice. After 2 seconds of no switch activity, the command is executed and your selection is stored.

> **NOTE:** You will likely need to map **channel 5** on your transmitter to an AUX switch for config selection. This is usually unmapped by default — refer to your transmitter’s manual.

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

Catalyst uses open-source **AM32 ESC firmware** and supports configuration for both left and right motors. 

---
### Example Configurations (by Batch / Supplier)
The following screenshots show default AM32 configurations for different Catalyst production batches and suppliers.

#### Units purchased from Repeat Robotics or Palm Beach Bots after 4-1-26 (2060KV default)

<img 
src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/AM32_defaults_after_4-1.webp" 
alt="AM32_defaults"
width="700">

[⬇️ Download configuration (.bin)](https://raw.githubusercontent.com/CronosLabsTech/Catalyst-MK1/main/AM32-Config-Archive/Catalyst_default_EEPROM_after_4-1.bin)

#### Units purchased from Just 'Cuz Robotics after 4-1-26 (3000kV default)

<img 
src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/AM32_defaults_JCR.webp" 
alt="AM32_defaults_JCR"
width="700">

[⬇️ Download configuration (.bin)](https://raw.githubusercontent.com/CronosLabsTech/Catalyst-MK1/main/AM32-Config-Archive/Catalyst_JCR_default_EEPROM.bin)
#### Units purchased from Fingertech Robotics after 4-1-26 (1500kV default)

<img 
src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/AM32_defaults_FT_after_4-1.webp" 
alt="AM32_defaults_FT"
width="700">

[⬇️ Download configuration (.bin)](https://raw.githubusercontent.com/CronosLabsTech/Catalyst-MK1/main/AM32-Config-Archive/Catalyst_FT_default_EEPROM.bin)

---
If custom configuration is needed, you can configure AM32 settings by following these steps:  

> ⚠️ **Note:** AM32 configuration mode is **disabled by default** on newer units.  
> To enable it, use **Radio Configuration Mode** and toggle AM32 configurability (**9 pulses on Channel 5**). See [Radio Configuration Mode](#radio-configuration-mode) for details.

1. Connect AM32 Programmer signal pin to appropriate weapon PWM pad **CH3 = LEFT Motor ESC, CH4 = RIGHT Motor ESC**  
   <img
   src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/am32-configuration-config-pins.webp"  
   alt="motor_wires"
   width="500">

   > **NOTE:** Only one motor can be configured at a time. Repeat steps for other motor as needed
2. Connect AM32 Programmer GND wire to Catalyst GND pad
3. Connect battery to Catalyst power input pads **VBAT/GND**
4. Connect ESC programmer to computer
5. Power Catalyst (leave remote off) 
   - When AM32 Configuration is enabled, the red LED will blink at ~1Hz, indicating it's ready for configuration

     <img
     src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/led-am32-config-mode.webp"  
     alt="motor_wires"
     height="150">
6. Use https://am32.ca/configurator or similar to connect to the programmer and configure settings as desired
   > ⚠️ **NOTE:** If the web configurator can't connect, your Catalyst needs a firmware update. See [Updating Catalyst Firmware](Updating-Catalyst-Firmware).
7. Repeat for other drive side by using other weapon PWM pad
8. Remove wires after configuration, Catalyst will startup normally once the programmer is disconnected.

> **NOTE:** If your weapon ESC or servo seems to trigger AM32 configuration mode unintentionally, you'll need to toggle off the AM32 configuration. See the [Radio Configuration Mode](#radio-configuration-mode) section for details.

## LED Status Indicators

Catalyst has two status indicators in the form of a red and a blue LED. In general, the blue LED indicates radio status and the red LED indicates power and config status. A blinking red LED corresponds to a config mode (AM32 or radio), and a blinking blue LED means no Tx connected. **Both LEDs will be solid when paired and ready**. 

Full details are in the table below, but the most useful things to know are:

- The blue LED will blink rapidly when it's ready to be paired
- The blue LED will be solid when the Radio is connected
- The blue LED will blink quickly once, then stay off for about 1 second when the radio is bound to a transmitter but is disconnect (e.g., transmitter is turned off)
  - After 120 seconds of no connection, it will re-enter pairing mode automatically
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

## Battery Configurations

The table below lists the compatible battery configurations and their full-charge voltages. Note that 5S and 6S systems can produce voltage spikes from the motors that may damage Catalyst. Appropriate protection is recommended.

| **Cell Count** | **Standard** | **HV** |
| :------------- | :----------- | :----- |
| 2s             | 8.40         | 8.70   |
| 3s             | 12.60        | 13.05  |
| 4s             | 16.80        | 17.40  |
| 5s ⚠️          | 21.00        | 21.75  |
| 6s 🔥          | 25.20        | 26.10  |

> <hr/>
> 
> ⚠️ **5S WARNING**  
> An external capacitor and [spike absorber](https://repeat-robotics.com/products/tvs-spike-absorber-1?variant=52073405513909) are recommended for beetle use and beyond.  
>   
> 🔥 **6S CRITICAL WARNING**  
> An external capacitor and [spike absorber](https://repeat-robotics.com/products/tvs-spike-absorber-1?variant=52073405513909) are required to prevent permanent damage.  
> 
> <hr/>

## Failsafe

Catalyst’s MCU provides both **drive** and **weapon** failsafes.  
No transmitter setup required — loss of signal turns off all outputs.

## Integration Considerations

- Protect Catalyst (heat shrink or Kapton tape) after wiring is verified to prevent shorts
- Avoid placing Catalyst near large metal or carbon fiber surfaces, as these can degrade radio performance
- Do not constrain the board such that components near edges are stressed or broken
- Always inspect solder joints and look for shorts between pads before powering Catalyst
- Always use a short-saver on first power up after installing Catalyst; this can catch electric issues that could damage your bot

## Radio Firmware Upgrading

> **NOTE:** this is separate from AM32 ESC firmware upgrading, which is also possible. See the [AM32 Configuration](#am32-configuration) section for more details on upgrading AM32.

Catalyst supports user firmware updates of the radio firmware. Soldering an AM32 programmer to the PRG test point and running a SW utility will allow users to access bug fixes and enhancements throughout the evolution of this product. See [Updating Catalyst Firmware](Updating-Catalyst-Firmware) for step-by-step instructions.

<!-- TODO: Make this a real image to match the style of the rest of this doc -->
<img
  src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/radio-firmware-upgrade-prg-pin.webp"  
  alt="PRG pin location"
  width="500">

## Troubleshooting

### Catalyst does not enter binding mode or connect to controller

If you see the red LED blinking slowly, Catalyst thinks you are trying to enter AM32 config mode for one of the drive channels. AM32 config mode detection is enabled by default, and some weapon ESC's may have a pullup resistor on the PWM input pin, the same mechanism we use to detect the AM32 Programmer. 

You can confirm this by disconnecting your weapon ESC signal wire from Catalyst and power your board. You should see it start up in binding mode or waiting to connect to your controller (if you paired before wiring your weapon ESC). If this works for you, we need to disable AM32 config detection first.

1. Disconnect weapon ESC signal wire and bind controller to Catalyst.
2. Assign a toggle switch to channel 5 on your controller, and turn it off.
3. Power up Catalyst, with your bot's wheels elevated if wired in the bot.
4. After 5 seconds of Catalyst being powered on, you'll see the red LED start to blink, indicating firmware configuration mode. 
5. Turn on your controller, and flip your CH5 switch off->on 9 times. Once finished, The blue LED will blink 9 times back at you. 
6. AM32 config mode detection is disabled. If you wish to make configuration changes to your drive ESC's, you will need to re-enable this feature by repeating this process. 

### AM32 web configurator can't connect to Catalyst

A recent update to the AM32 web configurator broke compatibility with Catalyst's AM32 passthrough. This only matters if you want to change AM32 settings; the defaults work for most applications. To fix this, update your Catalyst firmware by following the [Updating Catalyst Firmware](Updating-Catalyst-Firmware) instructions.

### Drive motors are spinning slower than expected or compared to RR DESC

If you notice that your drive motors are spinning slower than expected, you likely need to configure Catalyst's AM32 settings to match the KV of your drive motors. Catalyst ships preconfigured for the Repeat Mini MK3/MK4s, at 3500kV, and significant KV mis-matches will result in slower than desired drive speeds.

To update Catalyst's KV setting to match your motors, please follow the instructions outlined in the [AM32 Configuration](#am32-configuration) section.

Some common drive motors and their respective KV ratings are included below for reference:

- Repeat Robotics
  - Tangent Drive 1406 - Antweight drive motor - 1500kV
  - Tangent Drive 2207 - Beetleweight drive motor - 1200kV
  - Compact 1806 - Beetleweight planateary gearmotor - 2300kV
  - Max 2006 Beetleweight planatary gearmotor - 2100kV
  - Pro 2006/2207 - Beetleweight planatary gearmotor - 1900kV, or 2500kV


- FingerTech
  - Mega Spark - Beetleweight drive motor - 750kV, or 1500kV, or 2300kV


- Just Cuz Robotics
  - Blitz Pro 2306  - Beetleweight drive motor - 3s=325kV, 6s=650kV


## Soldering Catalyst

This section provides basic info on how to be successful when soldering Catalyst and other combat-related electronics.

### 1. Secure Catalyst

It is important to secure what you're soldering to avoid being burned or damaging parts. If using an alligator-clip style holder, **please clamp it to the FET/CAP portion of the board** (shown below), and not over the passives and ICs. These parts are larger and more secure to take a bit of firm pressure. Clips that are too strong could still damage catalyst, proceed with caution.

**When using alligator clips, be sure to use rubber jaws or wrap them with electrical tape to avoid damage to the board. Never power Catalyst when the board is held this way, as the metal teeth could puncture the insulation and short out components.**

<img
  src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/20251209_232815.webp"
  alt="20251209_232815"
  width="500">

### 2. Tin Catalyst Pads and wires

Catalyst has a high thermal mass and it is important to use enough heat to fully melt the solder, but not too much to cause damage to the solder pads or wiring. **For best soldering results, tin your pads and wires first!** Apply a generous amount of solder to all pads you intend to use. Trim exposed wire lengths to be similar to pad length to avoid excess shorting risks.

<figure>
  <img
    src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/20251209_233037.webp"
    alt="Properly tinned pads"
    width="500">
  <div>
    <i>Properly tinned pads</i>
  </div>
</figure>
<br>

<figure>
  <img
    src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/20251209_233153.webp"
    alt="Properly tinned pads"
    width="500">
  <div>
    <i>Properly tinned battery wires</i>
  </div>
</figure>  
<br>

<figure>
  <img
    src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/20251209_233731.webp"
    alt="Properly tinned pads"
    width="500">
  <div>
    <i>Properly tinned wires closeup</i>
  </div>
</figure>
<br>

<figure>
  <img
    src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/20251209_233410.webp"
    alt="Properly tinned pads"
    width="500">
  <div>
    <i>Properly tinned motor wires</i>
  </div>
</figure>

### 3. Soldering the Wires

With the wires and pads tinned, all you have to do now is hold each wire to the pad, and heat it up with your soldering iron. Add flux if your solder is having a hard time flowing. You may also need to increase your heat if you're not **fully** melting the solder.

Some examples of correctly soldered joints (leaded solder, no clean flux), with minimized conductor exposure from each wire.

<figure>
  <img
    src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/20251209_233232.webp"
    alt="Properly tinned pads"
    width="500">
  <div>
    <i>The battery and switch wires</i>
  </div>
</figure>
<br>

<figure>
  <img
    src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/20251209_233441.webp"
    alt="Properly tinned pads"
    width="500">
  <div>
    <i>The weapon ESC wires</i>
  </div>
</figure>
<br>

<figure>
  <img
    src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/20251209_233834.webp"
    alt="Properly tinned pads"
    width="500">
  <div>
    <i>The drive motor wires</i>
  </div>
</figure>
<br>

<figure>
  <img
    src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/20251209_234043.webp"
    alt="Properly tinned pads"
    width="500">
  <div>
    <i>The weapon ESC signal wire</i>
  </div>
</figure>

### 4. Next Steps & Precautions

It's important to test your hardware before sealing everything up with tape.  
1. **Before first power on, double check for obvious short circuits between adjacent wires, and solder pads** 
2. It is recommended to power your bot for the first time with a short-saver or some kind of over current protection; this can save Catalyst, as well as the rest of your bot, if you have a short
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

<!-- Add back when needed -->
<!-- ## Errata -->

## Acknowledgements

- [Mark Robson and Malenki-Nano](https://github.com/MarkR42/malenki-nano/tree/master)  
- [AM32 Team](https://github.com/AlkaMotors/AM32-MultiRotor-ESC-firmware)
