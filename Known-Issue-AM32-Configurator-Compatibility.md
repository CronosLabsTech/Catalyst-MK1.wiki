# Known Issue: AM32 Configurator Compatibility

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

1. **Update your Catalyst firmware** using the [Updating Catalyst Radio Firmware](Updating-Catalyst-Firmware) instructions (recommended)
2. Use an older version of the AM32 configurator run locally on your computer. This is considerably more work, see [Alternative: Run an Older AM32 Configurator Locally](#alternative-run-an-older-am32-configurator-locally)

> **NOTE:** Future production batches sent to our suppliers will come pre-flashed with the updated firmware. Units already in stock at vendors may still have the older firmware, so you may need to follow these steps even on a newly purchased Catalyst.

## Alternative: Run an Older AM32 Configurator Locally

> **NOTE:** Updating your Catalyst firmware is the recommended fix. This alternative is considerably more work and is only listed for users who can't update their firmware.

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
