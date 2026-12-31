## New

- Choose the tabs at the top of the window under Settings, Top bar. History, Watch later, Liked videos, Playlists and Channels can now be there too, in any order.
- Cmd or Ctrl with 1, 2, 3 and so on follows the order of your tabs. The number after the last tab opens You.
- When the window is too narrow for the names, the tabs become icons.
- On a playlist, its cover no longer hides the pictures of the videos.

If you have 0.7.0 or later, use the Update button beside Settings.

**Tested:** this version passed its tests on Linux against a stand-in site, where the uBlock Origin and SponsorBlock switches were skipped. It is untested with a signed-in account, on Windows and on macOS, including the shortcuts in the Mac's Go menu, which change with your tabs. If it does not start properly after an update, Reel puts the old version back by itself.

## Install

**Windows 10 or 11 (64-bit):** download `Reel-Windows.zip`, unzip it and double-click `Install Reel.cmd`. If Windows shows a blue warning, choose More info, then Run anyway.

**macOS 10.15 or later (Intel or Apple silicon):** download `Reel-macOS.zip` and unzip it. Open Terminal, type `bash` and a space, drag `Install Reel.command` into the Terminal window and press Return. Double-clicking it is blocked, because the app is not registered with Apple.

**Linux (64-bit Intel, AMD or ARM):** download `Reel-Linux.tar.gz`, unpack it and run `./install.sh` in the `Reel` folder.

Each installer downloads Firefox ESR from Mozilla, so it needs an internet connection. None needs administrator rights, and your normal Firefox is left alone. From version 0.7.0 on, Reel offers new versions itself with an Update button. To update an older one, close Reel and run the new installer over it. Your sign-in and To watch list stay either way.
