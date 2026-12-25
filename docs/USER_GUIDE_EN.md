# ARCHiVES user guide

Version 1.0.3 · macOS 15 or later (Apple Silicon) · DESKTOP MAC TOOLKIT

ARCHiVES extracts and creates archives from the Finder. It has no main window: it does its job next to your files, then quits.

## Installation

1. Download `ARCHiVES-<version>-macOS-arm64.zip` from the [Releases](https://github.com/starbudweiser/ARCHiVES/releases) page.
2. Unzip it and move `ARCHiVES.app` to Applications. The app is signed and notarized by Apple.
3. Launch it: the Settings window opens.
4. Click "SET AS DEFAULT" so that double-clicking an archive opens it with ARCHiVES.

If the commands are missing from the Services menu, turn them on in System Settings › Keyboard › Keyboard Shortcuts › Services.

The interface is in French, English, Spanish or Italian, following the Mac's language, and in English otherwise.

## Extracting

Double-click an archive, or select one or more and choose right-click › Services › Extract ARCHiVE.

The content goes into a folder next to the archive. If that folder already exists, the new one gets a number ("Photos 2").

- Formats: ZIP, RAR, 7z, TAR, GZ, BZ2, XZ, ZST, LZ, LZMA, CAB, CPIO, XAR.
- Split archives (`.part1.rar`, `.r00`, `.001`): open one, the rest follow.
- `__MACOSX`, `.DS_Store` and `._*` files are left out.
- Archives are processed one at a time, with a progress gauge on their Finder icon.

### Protected archives

For a protected ZIP, 7z or RAR, ARCHiVES asks for the password, and asks again if it is wrong.

![Password prompt](img/password-en.png)

## Compressing

1. Select files or folders in the Finder.
2. Choose right-click › Services › Create an ARCHiVE.

The archive uses the format and level set in the settings. A single file or folder gives the archive its name; several items give `Archive.zip` or `Archive.7z`. An existing archive is not replaced.

### With a password

Choose "Create a protected ARCHiVE…", then the format and the password, typed twice. The content is encrypted with AES-256. With 7z, file names are encrypted too; with ZIP, they stay readable. A forgotten password cannot be recovered. RAR creation is not possible (proprietary format).

![Creating a protected archive](img/create-en.png)

## Progress

When a job takes a while, a small window shows the file, its position in the queue and the percentage. It does not take focus. "CANCEL" stops the current job. Errors are shown at the end.

![Progress window](img/progress-en.png)

## Settings

Launch ARCHiVES without a file to open them.

![Settings window](img/settings-en.png)

| Option | Effect |
| --- | --- |
| Move the archive to the Trash | After extraction, all volumes included. Off by default. |
| Simplify the folder name | Removes tags in brackets or parentheses, long trailing numeric IDs and extra `_` or dots. On by default. |
| Maximum name length | 15 to 80 characters, 40 by default. |
| Don't nest a folder | If the archive holds a single folder, no second level. On by default. |
| Reveal in the Finder | Selects the extracted folder. Off by default. |
| Default format | ZIP (default) or 7z. |
| Compression level | None, Fast, Normal (default), Maximum. |
| Updates | Box ticked: checks at most once a day, then installs the new version and relaunches; if you were not using the app, it does not take focus. Nothing is installed during an extraction or a compression, and the update is offered to you instead. "CHECK NOW" runs a check on demand. |

## License and support

MIT license, as is and without warranty. ARCHiVES is inspired by The Unarchiver, unrelated to its authors, and uses libarchive and 7-Zip. Optional support: [GitHub Sponsors](https://github.com/sponsors/starbudweiser).
