## New

- The video page is much simpler: the title, one row with the channel, Subscribe, likes and dislikes, To watch and a ⋯ menu for the rest, then one quiet line. Join, the bell, Ask, Thanks and other extras are gone.
- The description and the comments start closed. Click Description or Comments to open them. Live streams have a Live chat button there too.
- On the video page, the To watch reel is hidden. Point at the bottom edge of the window to bring it up.
- Dislike counts are back, through the Return YouTube Dislike extension. The first time, it asks to share which videos you open: choose Allow in Firefox, then Allow. You can switch it off under Settings, Extensions.
- To go back to the old video page, choose Full under Settings, Appearance, Video page.
- On a Mac, the settings icon no longer touches the right edge of the window.

If you have 0.7.0 or later, use the Update button beside Settings.

**Tested:** this version passed its tests on Linux against a stand-in site, where the uBlock Origin and SponsorBlock switches were skipped. The new video page was seen on the real YouTube only signed out. It has not been tried signed in or with real dislike numbers, and it is untested on Windows and macOS. If it does not start properly after an update, Reel puts the old version back by itself.

## Install

**Windows 10 or 11 (64-bit):** download `Reel-Windows.zip`, unzip it and double-click `Install Reel.cmd`. If Windows shows a blue warning, choose More info, then Run anyway.

**macOS 10.15 or later (Intel or Apple silicon):** download `Reel-macOS.zip` and unzip it. Open Terminal, type `bash` and a space, drag `Install Reel.command` into the Terminal window and press Return. Double-clicking it is blocked, because the app is not registered with Apple.

**Linux (64-bit Intel, AMD or ARM):** download `Reel-Linux.tar.gz`, unpack it and run `./install.sh` in the `Reel` folder.

Each installer downloads Firefox ESR from Mozilla, so it needs an internet connection. None needs administrator rights, and your normal Firefox is left alone. From version 0.7.0 on, Reel offers new versions itself with an Update button. To update an older one, close Reel and run the new installer over it. Your sign-in and To watch list stay either way.
