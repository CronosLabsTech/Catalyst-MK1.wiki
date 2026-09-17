# Updating Catalyst Firmware via AM32 Programmer

[← Back to Catalyst Home](Home)

## Background

A recent update to the [AM32 web configurator](https://am32.ca/configurator) broke compatibility with Catalyst's AM32 passthrough, so the configurator can no longer connect to Catalyst's drive ESCs.

> **NOTE:** This only matters if you want to change Catalyst's AM32 settings (e.g., motor KV). The default settings work for most applications, and **if you're happy with how your Catalyst drives, you don't need to do anything.**

### Do I need this update?

You likely need this update if you're trying to change AM32 settings and any of the following happen:

- The AM32 web configurator can't connect to Catalyst
- Settings read back from Catalyst show junk or nonsensical values
- Settings changes don't save (values revert after you write them and reconnect)

Some users can read settings without issue, but **the key thing to check is whether your changes actually save.**

### Options

If you do want to configure AM32 settings, there are two ways to resolve this:

1. **Update your Catalyst firmware** using the instructions on this page (recommended)
2. Use an older version of the AM32 configurator run locally on your computer. This is considerably more work, see [Alternative: Run an Older AM32 Configurator Locally](#alternative-run-an-older-am32-configurator-locally)

> **NOTE:** Future production batches sent to our suppliers will come pre-flashed with the updated firmware. Units already in stock at vendors may still have the older firmware, so you may need to follow these steps even on a newly purchased Catalyst.

## Prerequisites

- AM32 programmer (e.g., [Repeat Robotics USB to ESC Programming Tool](https://repeat-robotics.com/products/usb-to-esc-programming-tool))
- Battery to power Catalyst
- [Python 3.x](https://www.python.org/downloads/) installed
- `pymcuprog` tool (installed below)
- Catalyst firmware file: [⬇️ Download firmware (.zip)](https://raw.githubusercontent.com/CronosLabsTech/Catalyst-MK1/main/Firmware/Configurator%20Timing%20Fix/Catalyst_Firmware_Configurator_Fix.zip)
  - Extract the zip (right-click → **Extract All...**) to get `main.hex`. Note where you extracted it, as you'll need the path in step 3.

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

Replace `COM5` with your COM port and `C:\path\main.hex` with the location of the extracted `main.hex`. This single command erases Catalyst, writes the new firmware, and verifies it:

```bash
pymcuprog write -t uart -u COM5 -d attiny1616 -f "C:\path\main.hex" --erase --verify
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

## Alternative: Run an Older AM32 Configurator Locally

> **NOTE:** Updating your Catalyst firmware (above) is the recommended fix. This alternative is considerably more work and is only listed for users who can't update their firmware.

The AM32 configurator versions before commit `3f30d70` still work with Catalyst's older firmware. Commit `8073cba` has been confirmed to work. These steps are for Windows.

> 💡 **TIP:** An AI assistant (e.g., Claude or ChatGPT) is very helpful for working through these setup steps. If a step fails, paste in the command you ran and the full error output, and mention that you're setting up the AM32 configurator at commit `8073cba` on Windows with Node.js 20.11.1.

### 1. Install Node.js 20 with nvm-windows

This configurator version requires **Node.js v20.11.1**. Newer Node versions will fail during install. [nvm-windows](https://github.com/coreybutler/nvm-windows) lets you install and switch between Node versions.

1. **If you already have Node.js installed**, uninstall it first (Settings → Apps → Installed apps → Node.js). Otherwise it will take priority over the version nvm selects. You can reinstall your usual version through nvm afterwards (e.g., `nvm install 24`).
2. Download the installer from the [nvm-windows releases page](https://github.com/coreybutler/nvm-windows/releases). Most PCs need the **`amd64-setup.exe`** file (e.g., `nvm-2.0.1-hotfix.2-amd64-setup.exe`). Only use `arm64` if you have an ARM Windows PC (e.g., Snapdragon laptops).
3. Run the installer. When asked, choose **link** mode. The default options are fine.
4. Open a **new PowerShell window as Administrator** and run:

   ```bash
   nvm install 20.11.1
   ```

   ```bash
   nvm use 20.11.1
   ```

   ```bash
   node -v
   ```

   The last command should print `v20.11.1`.

### 2. Download the Configurator

Install [Git](https://git-scm.com/downloads) if you don't already have it, then run:

```bash
git clone https://github.com/am32-firmware/am32-configurator.git
```

```bash
cd am32-configurator
```

```bash
git checkout 8073cba
```

### 3. Install and Run

> ⚠️ **NOTE:** This project uses **Yarn**, not npm. Running `npm install` will fail with an `ERESOLVE` dependency error. Use the `corepack yarn` commands below (Corepack is included with Node.js).

From the `am32-configurator` folder, run:

```bash
corepack yarn install
```

```bash
corepack yarn dev
```

The install can take a few minutes and shows some peer dependency warnings, which are safe to ignore. Once the dev server starts, open http://localhost:3000 in **Chrome or Edge** and follow the [AM32 Configuration](Home#am32-configuration) steps as normal.

Leave the PowerShell window open while you use the configurator. Press `Ctrl+C` to stop it when you're done. To run it again later, open PowerShell in the `am32-configurator` folder and run `nvm use 20.11.1`, then `corepack yarn dev`.

> **NOTE:** You may see the following errors in the PowerShell window. They're safe to ignore and don't affect configuring ESC settings:
> - `pluginContext.vueCompilerOptions.plugins is not iterable`
> - `Invalid endPoint` (the configurator's **Downloads** tab won't list firmware files when run locally)

### Troubleshooting the Local Configurator

| Problem | Fix |
| :------ | :-- |
| `nvm.exe` "is not a valid application for this OS platform" | You installed the `arm64` version of nvm-windows. Uninstall it and install the `amd64-setup.exe` version instead. |
| "Machine Type Mismatch" popup mentioning `nvm\.shim` after reinstalling nvm | Leftover files from an `arm64` install. Close the popup and run `nvm reshim`. |
| `node -v` shows a different version after `nvm use 20.11.1` | Another Node.js install is taking priority. Uninstall it (see step 1), then open a new PowerShell window. |
| `npm install` fails with `ERESOLVE could not resolve` | Use `corepack yarn install` instead of npm. |
| `better-sqlite3` fails to build, or errors mention Visual Studio / `node-gyp` | You're on the wrong Node version. Run `nvm use 20.11.1`, delete the `node_modules` folder, and run `corepack yarn install` again. |

If you hit an issue not listed here, an AI assistant can usually help you work through it (see the tip at the start of this section).

## Files

- [`Catalyst_Firmware_Configurator_Fix.zip`](https://raw.githubusercontent.com/CronosLabsTech/Catalyst-MK1/main/Firmware/Configurator%20Timing%20Fix/Catalyst_Firmware_Configurator_Fix.zip) - Catalyst firmware (contains `main.hex`)
