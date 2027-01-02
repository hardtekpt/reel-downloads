## New

- A video you choose opens in a new Playing tab, and Home, Subs, search or a channel stays as you left it, at the same place on the page. Go back to browsing while the video goes on.
- The next video you choose takes its place in Playing. Videos from To watch and the reel play there too.
- Back leads from the video to the page where you chose it. Ctrl or Cmd with P opens Playing from anywhere, and the Playback menu works while you browse.
- A channel or search opened from a video shows in the browsing tab, so the video keeps playing.

If you have 0.7.0 or later, use the Update button beside Settings.

**Tested:** this version passed its tests on Linux against a stand-in site. On the real YouTube, signed out, a video's page opened in Playing in about 0.15 seconds, but real playback could not be tried. It has not been tested signed in, on Windows or on macOS. Reel now keeps one more YouTube page loaded, which uses more memory; how that feels on an older Mac is unknown. If it does not start properly after an update, Reel puts the old version back by itself.

## Install

**Windows 10 or 11 (64-bit):** download `Reel-Windows.zip`, unzip it and double-click `Install Reel.cmd`. If Windows shows a blue warning, choose More info, then Run anyway.

**macOS 10.15 or later (Intel or Apple silicon):** download `Reel-macOS.zip` and unzip it. Open Terminal, type `bash` and a space, drag `Install Reel.command` into the Terminal window and press Return. Double-clicking it is blocked, because the app is not registered with Apple.

**Linux (64-bit Intel, AMD or ARM):** download `Reel-Linux.tar.gz`, unpack it and run `./install.sh` in the `Reel` folder.

Each installer downloads Firefox ESR from Mozilla, so it needs an internet connection. None needs administrator rights, and your normal Firefox is left alone. From version 0.7.0 on, Reel offers new versions itself with an Update button. To update an older one, close Reel and run the new installer over it. Your sign-in and To watch list stay either way.
