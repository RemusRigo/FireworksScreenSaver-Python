#--------------------------------------------------------------------------------------------------
# FireworksSS: platform_win.py: Windows specific code (Win32 API)
#    (c) 2026 Remus Rigo
#       v1.0.20261105
#--------------------------------------------------------------------------------------------------
# Every platform module provides the same functions; FireworksSS.py imports the right one.
#--------------------------------------------------------------------------------------------------

import contextlib
import ctypes
from ctypes import wintypes

SUPPORTS_PREVIEW = True

user32 = ctypes.windll.user32
user32.IsWindow.argtypes = [wintypes.HWND]
user32.SetParent.argtypes = [wintypes.HWND, wintypes.HWND]
user32.SetParent.restype = wintypes.HWND
user32.GetClientRect.argtypes = [wintypes.HWND, ctypes.POINTER(wintypes.RECT)]
user32.GetWindowLongW.argtypes = [wintypes.HWND, ctypes.c_int]
user32.SetWindowLongW.argtypes = [wintypes.HWND, ctypes.c_int, ctypes.c_long]
user32.SetWindowPos.argtypes = [wintypes.HWND, wintypes.HWND, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_int, ctypes.c_uint]
user32.MessageBoxW.argtypes = [wintypes.HWND, wintypes.LPCWSTR, wintypes.LPCWSTR, ctypes.c_uint]

GWL_STYLE = -16
WS_CHILD = 0x40000000
WS_POPUP = 0x80000000
SWP_NOZORDER = 0x0004
SWP_NOACTIVATE = 0x0010
SWP_FRAMECHANGED = 0x0020
SM_CYSCREEN = 1
SM_XVIRTUALSCREEN, SM_YVIRTUALSCREEN = 76, 77
SM_CXVIRTUALSCREEN, SM_CYVIRTUALSCREEN = 78, 79
MB_ICONINFORMATION = 0x40


#--------------------------------------------------------------------------------------------------
# init: per-monitor DPI awareness, so the window covers every monitor in physical pixels
def init():
   try:
      user32.SetProcessDpiAwarenessContext(ctypes.c_void_p(-4))   # PER_MONITOR_AWARE_V2
      return
   except (AttributeError, OSError):
      pass
   try:
      ctypes.windll.shcore.SetProcessDpiAwareness(2)
   except (AttributeError, OSError):
      try:
         user32.SetProcessDPIAware()
      except (AttributeError, OSError):
         pass


#--------------------------------------------------------------------------------------------------
# show_config: /c (no settings form in this version)
def show_config(title, owner=None):
   # Owned by the Screen Saver Settings dialog (/c:<hwnd>), so it is modal and stays on top of it
   if owner is not None and not user32.IsWindow(owner):
      owner = None
   user32.MessageBoxW(owner,"This screensaver has no settings.", title, MB_ICONINFORMATION)


#--------------------------------------------------------------------------------------------------
# timer_resolution: 1 ms timer resolution so tkinter's after() can actually hit ~16 ms frames
@contextlib.contextmanager
def timer_resolution():
   winmm = ctypes.windll.winmm
   winmm.timeBeginPeriod(1)
   try:
      yield
   finally:
      winmm.timeEndPeriod(1)


#--------------------------------------------------------------------------------------------------
# _hwnd: the real top-level Win32 window of a Tk root
def _hwnd(root):
   return int(root.wm_frame(), 16)


#--------------------------------------------------------------------------------------------------
# make_fullscreen: cover all monitors (virtual screen)
def make_fullscreen(root, cv):
   x = user32.GetSystemMetrics(SM_XVIRTUALSCREEN)
   y = user32.GetSystemMetrics(SM_YVIRTUALSCREEN)
   w = user32.GetSystemMetrics(SM_CXVIRTUALSCREEN)
   h = user32.GetSystemMetrics(SM_CYVIRTUALSCREEN)

   root.overrideredirect(True)
   #root.geometry(f"{w}x{h}{x:+d}{y:+d}")
   root.geometry(f"{w}x{h}+{x}+{y}")
   root.update_idletasks()
   user32.SetWindowPos(_hwnd(root), None, x, y, w, h, SWP_NOZORDER)
   cv.configure(width=w, height=h)


#--------------------------------------------------------------------------------------------------
# attach_preview: become a child of the little monitor in Screen Saver Settings
def attach_preview(root, cv, handle):
   rc = wintypes.RECT()
   user32.GetClientRect(handle, ctypes.byref(rc))
   w, h = rc.right - rc.left, rc.bottom - rc.top

   root.overrideredirect(True)
   root.update_idletasks()
   hwnd = _hwnd(root)
   user32.SetParent(hwnd, handle)
   style = user32.GetWindowLongW(hwnd, GWL_STYLE) & 0xFFFFFFFF
   style = (style & ~WS_POPUP) | WS_CHILD
   user32.SetWindowLongW(hwnd, GWL_STYLE, ctypes.c_long(style).value)
   user32.SetWindowPos(hwnd, None, 0, 0, w, h, SWP_NOZORDER | SWP_NOACTIVATE | SWP_FRAMECHANGED)
   cv.configure(width=w, height=h)


#--------------------------------------------------------------------------------------------------
# preview_alive: False once Screen Saver Settings is closed or switches to another screensaver
def preview_alive(handle):
   return bool(user32.IsWindow(handle))


#--------------------------------------------------------------------------------------------------
# screen_height: primary screen height, used to scale the preview
def screen_height(root):
   return user32.GetSystemMetrics(SM_CYSCREEN)
