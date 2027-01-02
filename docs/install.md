# Install, update and remove Reel

[Back to the overview](../README.md)

## What you need

| System | Version |
| --- | --- |
| Windows | 10 or 11, 64-bit |
| macOS | 10.15 or later, Intel or Apple silicon |
| Linux | 64-bit Intel, AMD or ARM, with `curl`, `tar` and `xz` |

You also need an internet connection. The installer downloads Firefox ESR from Mozilla: about 80 MB on Windows and Linux, and about 150 MB on a Mac. On Windows and macOS it checks Mozilla's signature on that download first.

Reel installs for your user only, without administrator rights. Your normal Firefox, its bookmarks and its sign-ins are not touched.

## Windows

1. Download `Reel-Windows.zip` from the [latest release](https://github.com/hardtekpt/reel-downloads/releases/latest).
2. Right-click it and choose **Extract All**. Running the installer from inside the ZIP file doesn't work.
3. Double-click `Install Reel.cmd`.
4. If Windows shows a blue warning, choose **More info**, then **Run anyway**. It appears because Reel isn't registered with Microsoft.

Reel opens by itself and is in your Start menu from then on.

## macOS

1. Download `Reel-macOS.zip` from the [latest release](https://github.com/hardtekpt/reel-downloads/releases/latest) and unzip it.
2. Open **Terminal**. It is in Applications, Utilities.
3. Type `bash` and a space. Don't press Return yet.
4. Drag `Install Reel.command` from Finder into the Terminal window, then press Return.

Double-clicking the installer is blocked, because Reel isn't registered with Apple. Reel goes into the Applications folder inside your home folder.

## Linux

1. Download `Reel-Linux.tar.gz` from the [latest release](https://github.com/hardtekpt/reel-downloads/releases/latest).
2. Unpack it and run the installer:

   ```sh
   tar -xf Reel-Linux.tar.gz
   cd Reel
   ./install.sh
   ```

Reel is in your apps menu from then on.

## Check your download (optional)

Each release has a `SHA256SUMS.txt`. Compare its line for your file with the output of:

| System | Command |
| --- | --- |
| Windows (PowerShell) | `Get-FileHash Reel-Windows.zip` |
| macOS | `shasum -a 256 Reel-macOS.zip` |
| Linux | `sha256sum Reel-Linux.tar.gz` |

## The first start

Click the person icon at the top right and sign in with your Google account. Sign-in happens on Google's own page. You can also use Reel signed out, without your subscriptions and recommendations.

uBlock Origin and SponsorBlock are downloaded from Mozilla's add-on site during the first start, so they can take a moment to become active. **Settings, Playback** shows when they are on.

## Updates

Reel looks for a new version a minute after it opens, and then once a day. When one is ready, a red **Update** button appears in the top bar.

![The Update button, with what's new and the choices Restart now and Later](images/update.webp)

- **Restart now** closes Reel, updates it and opens it again on the page where you were.
- **Later** hides the button for a day.
- If the new version doesn't start properly, Reel puts the old one back by itself.

**Settings, Updates** has a button to check at once and a switch for the daily check. Nothing is ever installed until you choose Restart now.

The Firefox inside Reel gets Mozilla's security fixes too. On Windows and Linux it updates itself. On a Mac it arrives through the same Update button.

If your version is older than 0.7.0, close Reel and run the new installer over it. Your sign-in and To watch list stay.

## Remove Reel

Close Reel first. These commands keep your sign-in and To watch list, in case you come back.

**Windows**, in PowerShell:

```powershell
powershell -ExecutionPolicy Bypass -File "$env:LOCALAPPDATA\Reel\uninstall.ps1"
```

**macOS**, in Terminal:

```sh
bash ~/Library/Application\ Support/Reel/uninstall.sh
```

**Linux:**

```sh
~/.local/share/reel/uninstall.sh
```

To delete your sign-in, history and To watch list as well, add `-Everything` on Windows or `--everything` on macOS and Linux. That can't be undone.

## Where Reel keeps its files

| System | App | Sign-in, settings and To watch list |
| --- | --- | --- |
| Windows | `%LOCALAPPDATA%\Reel\app` | `%LOCALAPPDATA%\Reel\profile` |
| macOS | `~/Applications/Reel.app` | `~/Library/Application Support/Reel/profile` |
| Linux | `~/.local/share/reel/app` | `~/.local/share/reel/profile` |
