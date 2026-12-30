## New

- The Mac menu bar is Reel's own now: File, Edit, View, Go, Playback and Help. The tab, bookmark, history and developer menus are gone, and so are Firefox's entries in the Dock menu.
- Closing Reel just closes it, without asking. On a Mac, closing the window also quits the app.
- New shortcuts, with Cmd on a Mac and Ctrl elsewhere: F for search, 1 to 4 for Home, Subscriptions, To Watch and You, S to save the open video.
- Firefox's own shortcuts for tabs, windows, bookmarks and printing no longer do anything, and its name is gone from menus and messages.

If you have 0.7.0 or later, use the Update button beside Settings.

**Tested:** this version passed all its tests on Linux. It has not run on a real Mac or Windows PC yet. If it does not start properly after an update, Reel puts the old version back by itself.

## Install

**Windows 10 or 11 (64-bit):** download `Reel-Windows.zip`, unzip it and double-click `Install Reel.cmd`. If Windows shows a blue warning, choose More info, then Run anyway.

**macOS 10.15 or later (Intel or Apple silicon):** download `Reel-macOS.zip` and unzip it. Open Terminal, type `bash` and a space, drag `Install Reel.command` into the Terminal window and press Return. Double-clicking it is blocked, because the app is not registered with Apple.

**Linux (64-bit Intel, AMD or ARM):** download `Reel-Linux.tar.gz`, unpack it and run `./install.sh` in the `Reel` folder.

Each installer downloads Firefox ESR from Mozilla, so it needs an internet connection. None needs administrator rights, and your normal Firefox is left alone. From version 0.7.0 on, Reel offers new versions itself with an Update button. To update an older one, close Reel and run the new installer over it. Your sign-in and To watch list stay either way. On macOS, run the installer again now and then: Firefox inside Reel cannot update itself there.
