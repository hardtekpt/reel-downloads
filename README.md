<p align="center"><img src="docs/images/icon.png" width="96" alt=""></p>
<h1 align="center">Reel</h1>
<p align="center"><strong>YouTube as a desktop app: calm, dark, and without the clutter.</strong><br>For Windows, macOS and Linux.</p>
<p align="center">
  <a href="https://github.com/hardtekpt/reel-downloads/releases/latest"><strong>Download</strong></a> ·
  <a href="docs/install.md">Install</a> ·
  <a href="docs/user-guide.md">User guide</a> ·
  <a href="docs/why-reel.md">Reel or the web page?</a> ·
  <a href="docs/privacy.md">Privacy</a> ·
  <a href="docs/troubleshooting.md">Help</a>
</p>

![Reel's home page: one large video, smaller ones around it, and a thin bar at the bottom with the To watch list](docs/images/home.webp)

Reel puts YouTube in a window of its own, with your account, your subscriptions and your recommendations. It blocks ads, skips sponsor segments, hides Shorts and promotions, and gives you a proper list for the videos you want to watch later.

Inside is a private copy of official Firefox ESR, so the site is the real YouTube. Your normal browser is left alone.

## What you get

### A list for what you want to watch

Press **+** on a video, or middle-click it, and it joins **To watch**. Sort videos into categories of your own, drag them into order and press **Play all**. The wider a video's picture, the longer it is, so you see at a glance what fits into your evening.

![The To watch page, with videos sorted into Long evenings, Projects and Quick watch](docs/images/to-watch.webp)

The same list runs along the bottom while you browse. That is the *reel*.

![The reel opened along the bottom of the home page](docs/images/home-reel.webp)

### A video page with only what you need

The video, its title and one row of buttons. The description, comments, live chat and recommendations open when you ask for them. Dislike counts are back.

![A video page with the player, the title and a single row of buttons](docs/images/video.webp)

### Browse while the video goes on

A video opens in its own **Playing** tab, so Home, search or a channel stays exactly where you left it. Need two at once? Open a video in a window of its own.

![Two Reel windows, each with its own live stream](docs/images/windows.webp)

### Your channels, one click away

**Subs** lists every channel you follow, from A to Z. A red dot means new videos, and LIVE means the channel is on right now.

![Subscriptions, with the list of channels down the left side](docs/images/subs.webp)

### Theatre, cinema and a true black theme

Cinema fills the window and dims everything else. The OLED theme switches the background pixels off.

| Cinema | OLED |
| --- | --- |
| ![Cinema mode, with the video filling the window](docs/images/cinema.webp) | ![The To watch page on pure black](docs/images/oled.webp) |

### Less shouting, if you like

**Calmer titles and thumbnails** removes capitals, emoji and "!!!", and shows a plain frame from the video in place of the designed picture. It is off until you turn it on.

| Before | After |
| --- | --- |
| ![Videos with titles in capitals and loud pictures](docs/images/calm-before.webp) | ![The same videos with calm titles and plain pictures](docs/images/calm-after.webp) |

### And the rest

- **Ad blocking** by uBlock Origin and **sponsor skipping** by SponsorBlock, both included and each with its own switch.
- **Previews** you can look through: rest the pointer on a video, then move along the bottom of its picture.
- **Quality and speed** chosen once, for every video.
- **Force H.264** for older computers that stutter or run hot.
- **Your own tabs** in the top bar, in any order, with number keys to match.
- **Switches** for Shorts, promotions, home recommendations, related videos, comments and end cards.
- **Updates inside the app**, which put the old version back if the new one doesn't start.

The [user guide](docs/user-guide.md) covers every feature and setting.

## Why not just use the web page?

| | YouTube in a browser | Reel |
| --- | --- | --- |
| Ads | Shown, unless you pay for Premium | Blocked by uBlock Origin |
| Sponsor segments in videos | Play | Skipped by SponsorBlock where its community has marked them |
| Shorts and Premium offers | Part of the page | Hidden, with a switch for each |
| Saving for later | One Watch later list, or playlists | A list with categories, an order you drag, and total time |
| Choosing a video | Replaces the page you were on | Opens in Playing, and your page keeps its place |
| Dislikes | The count is hidden | An estimate from Return YouTube Dislike |
| Around it | Browser tabs, an address bar, other sites | One window with only YouTube |

The web page is still better for some things. [The full comparison](docs/why-reel.md) lists those too.

## Install

1. Download the file for your system from the [latest release](https://github.com/hardtekpt/reel-downloads/releases/latest).
2. Unpack it and run the installer:
   - **Windows 10 or 11:** double-click `Install Reel.cmd`.
   - **macOS 10.15 or later:** open Terminal, type `bash` and a space, drag `Install Reel.command` into the window and press Return.
   - **Linux:** run `./install.sh`.
3. Open Reel and sign in to YouTube with the person icon at the top right.

No administrator rights are needed. [Install in detail](docs/install.md) explains the warnings you may see, how updates work and how to remove Reel.

## Good to know

- Reel is a young, personal project. Most testing happens on Linux, and each release says what was and wasn't tested.
- YouTube changes its site often. When it does, something in Reel can stop working until the next update.
- This repository holds the finished downloads and these documents. The app's source code is not public. [How a version is published](docs/publishing.md) is for maintainers.
- The pictures here show the real app with made-up videos and channels.

Reel is not made or endorsed by YouTube, Google or Mozilla. "Reel" is a working name.
