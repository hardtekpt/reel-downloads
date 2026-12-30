## New

- Rest the pointer on a video and it plays right there, without sound. The + button stays on top, so you can save it while it plays.
- Move along the bottom of the picture, or swipe sideways on a trackpad, to look through the video without opening it.
- If you'd rather not have previews, turn off Preview videos under Settings, Playback.

If you have 0.7.0 or later, use the Update button beside Settings.

**Tested:** this version passed its tests on Linux. On a Windows PC, signed out, previews played with real videos on the home page and in search, and the + button saved them. It is untested on macOS and with a signed-in account. After a long jump along the strip while signed out, a still picture stayed up and the video did not carry on. If it does not start properly after an update, Reel puts the old version back by itself.

## Install

**Windows 10 or 11 (64-bit):** download `Reel-Windows.zip`, unzip it and double-click `Install Reel.cmd`. If Windows shows a blue warning, choose More info, then Run anyway.

**macOS 10.15 or later (Intel or Apple silicon):** download `Reel-macOS.zip` and unzip it. Open Terminal, type `bash` and a space, drag `Install Reel.command` into the Terminal window and press Return. Double-clicking it is blocked, because the app is not registered with Apple.

**Linux (64-bit Intel, AMD or ARM):** download `Reel-Linux.tar.gz`, unpack it and run `./install.sh` in the `Reel` folder.

Each installer downloads Firefox ESR from Mozilla, so it needs an internet connection. None needs administrator rights, and your normal Firefox is left alone. From version 0.7.0 on, Reel offers new versions itself with an Update button. To update an older one, close Reel and run the new installer over it. Your sign-in and To watch list stay either way.
