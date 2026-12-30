## New

- The home page is calmer: at most four videos across, and only the picture, length, title, channel and age of each. Point at a video for its save button, category, views and menu. Videos you saved keep a small tick in their category's colour.
- On the home page, the To watch reel is now a thin bar that opens when you point at it.
- To go back to the old home page, choose Full under Settings, Appearance, Home page.

If you have 0.7.0 or later, use the Update button beside Settings.

**Tested:** this version passed its tests on Linux, where two checks that need other add-ons were skipped. The layout was also checked with real YouTube videos from a channel page. It has not been checked on a signed-in home page, and it is untested on Windows and macOS. If it does not start properly after an update, Reel puts the old version back by itself.

## Install

**Windows 10 or 11 (64-bit):** download `Reel-Windows.zip`, unzip it and double-click `Install Reel.cmd`. If Windows shows a blue warning, choose More info, then Run anyway.

**macOS 10.15 or later (Intel or Apple silicon):** download `Reel-macOS.zip` and unzip it. Open Terminal, type `bash` and a space, drag `Install Reel.command` into the Terminal window and press Return. Double-clicking it is blocked, because the app is not registered with Apple.

**Linux (64-bit Intel, AMD or ARM):** download `Reel-Linux.tar.gz`, unpack it and run `./install.sh` in the `Reel` folder.

Each installer downloads Firefox ESR from Mozilla, so it needs an internet connection. None needs administrator rights, and your normal Firefox is left alone. From version 0.7.0 on, Reel offers new versions itself with an Update button. To update an older one, close Reel and run the new installer over it. Your sign-in and To watch list stay either way.
