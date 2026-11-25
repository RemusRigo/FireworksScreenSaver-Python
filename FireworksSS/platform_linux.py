#--------------------------------------------------------------------------------------------------
# FireworksSS: platform_linux.py: Linux specific code (window manager full screen)
#    (c) 2026 Remus Rigo
#       v1.0.20261105
#--------------------------------------------------------------------------------------------------
# Every platform module provides the same functions; FireworksSS.py imports the right one.
#--------------------------------------------------------------------------------------------------

import contextlib

SUPPORTS_PREVIEW = False


#--------------------------------------------------------------------------------------------------
# init: nothing to do on Linux
def init():
   pass


#--------------------------------------------------------------------------------------------------
# show_config: /c (no settings form in this version)
def show_config(title, owner=None):
   print(f"{title}: this screensaver has no settings.")


#--------------------------------------------------------------------------------------------------
# timer_resolution: not needed on Linux
@contextlib.contextmanager
def timer_resolution():
   yield


#--------------------------------------------------------------------------------------------------
# make_fullscreen: let the window manager make it full screen (keeps keyboard focus working)
def make_fullscreen(root, cv):
   root.attributes("-fullscreen", True)


#--------------------------------------------------------------------------------------------------
# Preview: not supported on Linux
def attach_preview(root, cv, handle):
   raise NotImplementedError("Preview is only supported on Windows")


def preview_alive(handle):
   return False


#--------------------------------------------------------------------------------------------------
# screen_height: used to scale the preview
def screen_height(root):
   return root.winfo_screenheight()
