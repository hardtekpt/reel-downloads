## New

- Recommended videos beside a video start closed. Click Recommended to open the list, or choose one of YouTube's tabs above it, which are back.
- Live streams fill the window again in theatre mode, without an empty strip on the right.
- A closed Live chat no longer runs in the background, so live streams are lighter on your computer.
- Where YouTube offers only a bell for a channel you follow, you now see Subscribed instead of nothing.

If you have 0.7.0 or later, use the Update button beside Settings.

**Tested:** this version passed its tests on Linux against a stand-in site, where the uBlock Origin and SponsorBlock switches were skipped. On real live streams, signed out, theatre mode filled the window and the Live chat button opened the chat. The tabs above Recommended and the Subscribed label need a signed-in account and have not been tried on the real YouTube. It is untested on Windows and macOS. If it does not start properly after an update, Reel puts the old version back by itself.

## Install

**Windows 10 or 11 (64-bit):** download `Reel-Windows.zip`, unzip it and double-click `Install Reel.cmd`. If Windows shows a blue warning, choose More info, then Run anyway.

**macOS 10.15 or later (Intel or Apple silicon):** download `Reel-macOS.zip` and unzip it. Open Terminal, type `bash` and a space, drag `Install Reel.command` into the Terminal window and press Return. Double-clicking it is blocked, because the app is not registered with Apple.

**Linux (64-bit Intel, AMD or ARM):** download `Reel-Linux.tar.gz`, unpack it and run `./install.sh` in the `Reel` folder.

Each installer downloads Firefox ESR from Mozilla, so it needs an internet connection. None needs administrator rights, and your normal Firefox is left alone. From version 0.7.0 on, Reel offers new versions itself with an Update button. To update an older one, close Reel and run the new installer over it. Your sign-in and To watch list stay either way.
