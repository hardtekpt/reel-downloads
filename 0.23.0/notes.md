## New

- Going back to a tab shows it at once. Reel keeps each page as you left it, asks YouTube in the background, and changes the page only when something on it is new.
- The first visit to a tab is quicker too: Reel fetches your tabs shortly after it starts, but never while you watch a video.
- Liked videos, Watch later and other playlists each keep their own page.
- Home keeps its recommendations for half an hour. Click Home again while you are on it to get new ones. That works for every tab.

If you have 0.7.0 or later, use the Update button beside Settings.

**Tested:** this version passed its tests on Linux against a stand-in site. On the real YouTube, signed out, going back to a playlist of 100 videos took 0.3 to 0.5 seconds instead of 1.4 to 1.8. It has not been tried signed in, which matters most here, because Subs, History and Liked videos are empty when signed out. It is untested on Windows and macOS. If it does not start properly after an update, Reel puts the old version back by itself.

## Install

**Windows 10 or 11 (64-bit):** download `Reel-Windows.zip`, unzip it and double-click `Install Reel.cmd`. If Windows shows a blue warning, choose More info, then Run anyway.

**macOS 10.15 or later (Intel or Apple silicon):** download `Reel-macOS.zip` and unzip it. Open Terminal, type `bash` and a space, drag `Install Reel.command` into the Terminal window and press Return. Double-clicking it is blocked, because the app is not registered with Apple.

**Linux (64-bit Intel, AMD or ARM):** download `Reel-Linux.tar.gz`, unpack it and run `./install.sh` in the `Reel` folder.

Each installer downloads Firefox ESR from Mozilla, so it needs an internet connection. None needs administrator rights, and your normal Firefox is left alone. From version 0.7.0 on, Reel offers new versions itself with an Update button. To update an older one, close Reel and run the new installer over it. Your sign-in and To watch list stay either way.
