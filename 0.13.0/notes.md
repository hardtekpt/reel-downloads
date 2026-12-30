## New

- Right-click a video and choose Open in New Window to watch it in a small window of its own. Open as many as you like, for example to follow several live streams at once.
- Each of these windows has a sound button. A new one starts muted if another video can already be heard.
- Cmd+N on a Mac, or Ctrl+N elsewhere, moves the video you are watching into its own window. The button at the window's top right moves it back.
- You can close the main window and keep the videos open.

If you have 0.7.0 or later, use the Update button beside Settings.

**Tested:** this version passed its tests on Linux with several test clips playing at once, except two checks that need other add-ons and were skipped. On the real YouTube a video's own window opens correctly, but playback there has not been checked. It is untested on Windows and macOS. If it does not start properly after an update, Reel puts the old version back by itself.

## Install

**Windows 10 or 11 (64-bit):** download `Reel-Windows.zip`, unzip it and double-click `Install Reel.cmd`. If Windows shows a blue warning, choose More info, then Run anyway.

**macOS 10.15 or later (Intel or Apple silicon):** download `Reel-macOS.zip` and unzip it. Open Terminal, type `bash` and a space, drag `Install Reel.command` into the Terminal window and press Return. Double-clicking it is blocked, because the app is not registered with Apple.

**Linux (64-bit Intel, AMD or ARM):** download `Reel-Linux.tar.gz`, unpack it and run `./install.sh` in the `Reel` folder.

Each installer downloads Firefox ESR from Mozilla, so it needs an internet connection. None needs administrator rights, and your normal Firefox is left alone. From version 0.7.0 on, Reel offers new versions itself with an Update button. To update an older one, close Reel and run the new installer over it. Your sign-in and To watch list stay either way.
