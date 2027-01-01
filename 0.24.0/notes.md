## New

- Your tabs are ready soon after Reel starts, without opening them once first. Reel fetches each tab you chose, and your You page, and builds them out of sight, with their first pictures.
- It does this one page at a time, while you are not moving the mouse, typing or scrolling, and never while you watch a video.
- If YouTube does not answer for one tab, the others still get ready, and Reel tries that one again.

If you have 0.7.0 or later, use the Update button beside Settings.

**Tested:** this version passed its tests on Linux against a stand-in site. On the real YouTube, signed out, the first visit to a playlist of 100 videos took about 0.3 seconds. It has not been tried signed in, which matters most here, and it is untested on Windows and macOS. While Reel builds a long list out of sight, a click can wait for a moment. If it does not start properly after an update, Reel puts the old version back by itself.

## Install

**Windows 10 or 11 (64-bit):** download `Reel-Windows.zip`, unzip it and double-click `Install Reel.cmd`. If Windows shows a blue warning, choose More info, then Run anyway.

**macOS 10.15 or later (Intel or Apple silicon):** download `Reel-macOS.zip` and unzip it. Open Terminal, type `bash` and a space, drag `Install Reel.command` into the Terminal window and press Return. Double-clicking it is blocked, because the app is not registered with Apple.

**Linux (64-bit Intel, AMD or ARM):** download `Reel-Linux.tar.gz`, unpack it and run `./install.sh` in the `Reel` folder.

Each installer downloads Firefox ESR from Mozilla, so it needs an internet connection. None needs administrator rights, and your normal Firefox is left alone. From version 0.7.0 on, Reel offers new versions itself with an Update button. To update an older one, close Reel and run the new installer over it. Your sign-in and To watch list stay either way.
