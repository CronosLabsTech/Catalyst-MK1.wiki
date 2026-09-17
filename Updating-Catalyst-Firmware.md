# Updating Catalyst Radio Firmware via AM32 Programmer

[← Back to Catalyst Home](Home)

## Prerequisites

- AM32 programmer (e.g., [Repeat Robotics USB to ESC Programming Tool](https://repeat-robotics.com/products/usb-to-esc-programming-tool))
- Battery to power Catalyst
- [Python 3.x](https://www.python.org/downloads/) installed
- `pymcuprog` tool (installed below)
- Catalyst firmware file: [⬇️ Download firmware from the releases page](https://github.com/CronosLabsTech/Catalyst-MK1/releases)

## Installation

Open PowerShell and install `pymcuprog`:

```bash
py -m pip install pymcuprog
```

## Procedure

> ⚠️ **SAFETY:** If Catalyst is already wired into your bot, make sure it can't move or spin up while powered. Elevate the drive wheels and install your weapon lock before connecting the battery.

### 1. Connect the Programmer

1. Connect your AM32 programmer's **ESC signal wire** to the **PRG** test point shown in the image below.
2. Connect the programmer's **GND** wire to a Catalyst **GND** pad.

<img
  src="https://raw.githubusercontent.com/wiki/CronosLabsTech/Catalyst-MK1/images/radio-firmware-upgrade-prg-pin.webp"
  alt="PRG pin location"
  width="500">

> **NOTE:** The PRG test point is small. Hold or tack the wire in place gently, and avoid pulling or putting strain on it, as the pad can be damaged if the wire is tugged.

3. Plug the programmer into your computer and find its COM port. On Windows, open **Device Manager** and expand **Ports (COM & LPT)**. The programmer will show up with its COM port number (e.g., `COM5`). If you're not sure which entry it is, unplug the programmer and see which one disappears.
4. Connect the battery to Catalyst's **VBAT/GND** power input pads.

### 2. Verify Connection

Replace `COM5` with your actual COM port:

```bash
pymcuprog ping -t uart -u COM5 -d attiny1616
```

### 3. Erase, Write, and Verify

Replace `COM5` with your COM port and `C:\path\catalyst-mk1-host-vX.X.X.hex` with the location of the extracted `catalyst-mk1-host-vX.X.X.hex`. This single command erases Catalyst, writes the new firmware, and verifies it:

```bash
pymcuprog write -t uart -u COM5 -d attiny1616 -f "C:\path\catalyst-mk1-host-vX.X.X.hex" --erase --verify
```

### 4. Confirm the Update

Once the write and verify complete, Catalyst restarts with the new firmware. **The blue LED will start blinking quickly (pairing mode)**, which is the easiest sign that the update worked.

> ⚠️ **NOTE:** Updating the firmware clears Catalyst's radio settings. You'll need to **re-bind your transmitter** (see [Transmitter Binding](Home#4-transmitter-binding)) and redo any changes you made in [Radio Configuration Mode](Home#radio-configuration-mode). Your **AM32 settings are not affected**.

### 5. Finish Up

Disconnect the battery, then carefully remove the programmer wires from Catalyst. You can now connect to Catalyst with the AM32 web configurator by following the [AM32 Configuration](Home#am32-configuration) steps.

## Troubleshooting

### `ping` fails or can't connect

- Make sure the battery is connected and Catalyst is powered
- Check that the programmer's signal wire is on the **PRG** test point (not a PWM pad) and GND is connected
- Double-check the COM port number in Device Manager
- Close the AM32 configurator and any other program that may be using the COM port, then try again
- Unplug and reconnect the programmer, then check the COM port again (it may change)

### `pymcuprog` is not recognized

If PowerShell says `pymcuprog` is not recognized, the folder pip installed it into isn't on your PATH. Pip prints a warning during installation that names this folder. Add that folder to your PATH, then close and reopen PowerShell.
