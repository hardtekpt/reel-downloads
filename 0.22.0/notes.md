## New

- Reel is leaner: dislike counts are now part of Reel itself, and the Return YouTube Dislike, DeArrow and Player toolbar extensions are gone. The update removes them and keeps your choices. Only uBlock Origin, to block ads, and SponsorBlock, to skip sponsors, stay.
- Dislike counts no longer ask a question first. Return YouTube Dislike gets the ID of each video you open, and nothing else. You can switch the counts off under Settings, Playback.
- Calmer titles and thumbnails, under Settings, Appearance, takes over from DeArrow: no capitals, emoji or "!!!", and a plain frame from the video as its picture. It works without any outside service.
- New in place of the Player toolbar: a speed for every video, under Settings, Playback.

If you have 0.7.0 or later, use the Update button beside Settings.

**Tested:** this version passed its tests on Linux against a stand-in site, where the uBlock Origin and SponsorBlock switches were skipped. Updating from 0.21.0 was tested there too. On the real YouTube, signed out, the dislike count showed. The speed setting has not been tried with real playback, and this version is untested signed in, on Windows and on macOS. If it does not start properly after an update, Reel puts the old version back by itself.

## Install

**Windows 10 or 11 (64-bit):** download `Reel-Windows.zip`, unzip it and double-click `Install Reel.cmd`. If Windows shows a blue warning, choose More info, then Run anyway.

**macOS 10.15 or later (Intel or Apple silicon):** download `Reel-macOS.zip` and unzip it. Open Terminal, type `bash` and a space, drag `Install Reel.command` into the Terminal window and press Return. Double-clicking it is blocked, because the app is not registered with Apple.

**Linux (64-bit Intel, AMD or ARM):** download `Reel-Linux.tar.gz`, unpack it and run `./install.sh` in the `Reel` folder.

Each installer downloads Firefox ESR from Mozilla, so it needs an internet connection. None needs administrator rights, and your normal Firefox is left alone. From version 0.7.0 on, Reel offers new versions itself with an Update button. To update an older one, close Reel and run the new installer over it. Your sign-in and To watch list stay either way.
