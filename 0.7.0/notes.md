## New

- Reel now updates itself: when a new version is ready, an Update button appears beside Settings.

Install this version by hand one last time. Later versions arrive through the Update button.

**Tested:** this version passed all its tests on Linux. Updating was also tested on Windows and on an Intel Mac with macOS 12, both with slightly earlier test builds. Updating is untested on Apple silicon and on macOS 13 or later.

## Install

**Windows 10 or 11 (64-bit):** download `Reel-Windows.zip`, unzip it and double-click `Install Reel.cmd`. If Windows shows a blue warning, choose More info, then Run anyway.

**macOS 10.15 or later (Intel or Apple silicon):** download `Reel-macOS.zip` and unzip it. Open Terminal, type `bash` and a space, drag `Install Reel.command` into the Terminal window and press Return. Double-clicking it is blocked, because the app is not registered with Apple.

**Linux (64-bit Intel, AMD or ARM):** download `Reel-Linux.tar.gz`, unpack it and run `./install.sh` in the `Reel` folder.

Each installer downloads Firefox ESR from Mozilla, so it needs an internet connection. None needs administrator rights, and your normal Firefox is left alone. From version 0.7.0 on, Reel offers new versions itself with an Update button. To update an older one, close Reel and run the new installer over it. Your sign-in and To watch list stay either way. On macOS, run the installer again now and then: Firefox inside Reel cannot update itself there.
