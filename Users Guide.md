# Fireworks ScreenSaver: User's Guide



## Requirements

* **Windows 10/11** (64-bit): nothing to install. `FireworksSS.scr` is a single file with Python built in.
* **Linux**: the `FireworksSS` binary, built with `build.sh` (see *Build from source*).

> The first start takes a second or two: the single-file build unpacks itself to a temporary folder each time it starts.



## Install (Windows)

1. Copy `FireworksSS.scr` to a permanent location, for example `D:\My Apps\Fireworks ScreenSaver\`,
   or to `%WINDIR%\System32` (it is a single file, nothing else needs to go with it).
2. Right-click `FireworksSS.scr` and choose **Install**.
   The Windows **Screen Saver Settings** dialog opens with *FireworksSS* selected.
3. Set the **Wait** time and click **OK**.

> If Windows blocks the file ("Windows protected your PC"), right-click `FireworksSS.scr` →
> **Properties** → check **Unblock** → **OK**, then try again.
> Some antivirus programs flag unsigned PyInstaller builds by mistake; building it yourself from source avoids this.



## Test it

* In **Screen Saver Settings**, click **Preview**, or
* right-click `FireworksSS.scr` and choose **Test**.

Rockets launch from the bottom of the screen, trailing sparks, and burst into colourful
(sometimes two-tone) showers of particles that fall and fade out.
Press any key, click, or move the mouse to exit.

The small monitor in **Screen Saver Settings** shows a live, scaled-down preview.



## Settings

There is no settings dialog: **Settings...** in Screen Saver Settings only shows a message.
The values are constants at the top of `FireworksSS/FireworksSS.py`; change them and rebuild:

|Constant|Default|Description|
|-|-|-|
|`LAUNCH_RATE`|2|Rockets launched per second (on average)|
|`BURST_SIZE`|110|Particles per explosion (on average, ±30%; about a third in the preview)|
|`PARTICLE_LIFE`|1100|How long sparks last, in milliseconds (on average, ±40%)|

> Larger bursts or longer-lived sparks mean more particles are drawn every frame,
> which uses more CPU on slower computers.



## Multi-monitor

One full-screen window covers every monitor (the whole Windows virtual screen),
including monitors placed left of or above the main one and monitors with different scaling.
On Linux the window manager makes it full screen on one display.



## Command line

|Argument|Action|
|-|-|
|`/s`|Run full screen (default, also with no argument)|
|`/p <hwnd>`|Draw inside the preview monitor of Screen Saver Settings (Windows only)|
|`/c`|Configuration: shows a "no settings" message|

Windows passes these itself; you only need them for testing, e.g. `FireworksSS.scr /s`.



## Build from source

Requires Python 3 with tkinter (included in the python.org Windows installer).

* **Windows**: run `Build.bat`. Output: `bin\Release\FireworksSS.exe` and `bin\Release\FireworksSS.scr`.
* **Linux**: install `python3-venv` and `python3-tk` (e.g. `sudo apt install python3-venv python3-tk`),
  then run `./build.sh`. Output: `bin/Release/FireworksSS`.

Both scripts install PyInstaller automatically (`build.sh` uses a private virtual environment in `build/venv`).
You can also run it without building: `python FireworksSS/FireworksSS.py`.



## Uninstall (Windows)

1. In **Screen Saver Settings**, choose another screensaver (or *None*) and click **OK**.
2. Delete `FireworksSS.scr` from where you copied it.

Nothing is written to the registry.
