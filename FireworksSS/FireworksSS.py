#--------------------------------------------------------------------------------------------------
# FireworksSS: FireworksSS.py: entry point and the screensaver window
#    (c) 2026 Remus Rigo
#       v1.0.20261105
#--------------------------------------------------------------------------------------------------
#  Command line (standard Windows screensaver arguments):
#     /s            run full screen (default)
#     /p <hwnd>     draw inside the preview monitor of the Screen Saver Settings dialog (Windows)
#     /c            configuration (no settings form in this version)
#
#  Files:
#     FireworksSS.py      entry point, ScreenSaver window, simulation loop
#     Rocket.py           Rocket class
#     Particle.py         Particle class
#     Colours.py          colour helpers
#     platform_win.py     Windows: Win32 API (full screen, preview)
#     platform_linux.py   Linux: window manager full screen
#
#  No stored settings: the values are the constants below.
#  Only the standard library is used (tkinter + ctypes).
#--------------------------------------------------------------------------------------------------

import math
import random
import sys
import time
import tkinter as tk

from Colours import bright_colour
from Particle import Particle
from Rocket import Rocket

if sys.platform == "win32":
   import platform_win as plat
else:
   import platform_linux as plat

APP_NAME = "Fireworks ScreenSaver"
APP_VERSION = "v1.0"
APP_BUILD = "20261105"
APP_TITLE = f"{APP_NAME} {APP_VERSION}.{APP_BUILD}"

TICK_MS = 16                      # ~60 FPS, same as the VB.NET timer
TICK_S = TICK_MS / 1000.0

LAUNCH_RATE = 2                   # rockets launched per second (on average)
BURST_SIZE = 110                  # particles per explosion (on average, full screen)
PARTICLE_LIFE = 1100              # how long sparks last, in milliseconds (on average)


#--------------------------------------------------------------------------------------------------
# ScreenSaver: the main (and only) window
class ScreenSaver:

   def __init__(self, preview_handle=None):
      self.preview_handle = preview_handle
      self.is_preview = preview_handle is not None
      self.scale = 1.0            # < 1 in preview so bursts fit the small window
      self.mouse_start = None
      self.rockets = []
      self.particles = []
      self.rnd = random.Random()
      self._closing = False

      self.root = tk.Tk()
      self.root.title(APP_TITLE)
      self.root.configure(bg="black")
      self.cv = tk.Canvas(self.root, bg="black", highlightthickness=0, bd=0)
      self.cv.pack(fill="both", expand=True)

      if self.is_preview:
         plat.attach_preview(self.root, self.cv, preview_handle)
      else:
         self._setup_fullscreen()
      self.root.update()

      self.width = max(1, self.cv.winfo_width())
      self.height = max(1, self.cv.winfo_height())
      if self.is_preview:
         # Keep the same proportions as full screen
         self.scale = self.height / plat.screen_height(self.root)

      self._next_tick = time.perf_counter()
      self.root.after(0, self._tick)

   #-----------------------------------------------------------------------------------------------
   def _setup_fullscreen(self):
      plat.make_fullscreen(self.root, self.cv)

      try:
         self.cv.configure(cursor="none")
      except tk.TclError:
         pass

      if sys.gettrace() is None:          # not while debugging
         self.root.attributes("-topmost", True)

      self.root.bind("<Key>", lambda e: self.close())
      self.cv.bind("<ButtonPress>", lambda e: self.close())
      self.cv.bind("<Motion>", self._on_motion)
      self.root.update()
      self.root.focus_force()

   #-----------------------------------------------------------------------------------------------
   def _on_motion(self, e):
      # Remember the first position, exit if the mouse moved more than 4 pixels
      if self.mouse_start is None:
         self.mouse_start = (e.x_root, e.y_root)
         return
      if abs(e.x_root - self.mouse_start[0]) > 4 or abs(e.y_root - self.mouse_start[1]) > 4:
         self.close()

   #-----------------------------------------------------------------------------------------------
   # explode: create particles from a rocket
   def explode(self, r):
      rnd = self.rnd
      # BurstSize is the average; vary it +/-30%, and use about a third in the small preview
      avg = BURST_SIZE * (0.35 if self.is_preview else 1.0)
      count = rnd.randint(max(1, int(avg * 0.7)), int(avg * 1.3))
      max_speed = (3 + rnd.random() * 3) * self.scale

      # Occasionally use a second colour for a two-tone burst
      colour2 = bright_colour(rnd)
      two_tone = rnd.random() < 0.3

      # ParticleLife (ms) is the average lifetime; life goes 1 -> 0, so decay = 1 / ticks
      base_decay = TICK_MS / PARTICLE_LIFE

      for i in range(1, count + 1):
         angle = rnd.random() * 2 * math.pi
         speed = math.sqrt(rnd.random()) * max_speed    # evenly filled circle
         c = colour2 if two_tone and i % 2 == 0 else r.colour
         decay = base_decay * (0.6 + rnd.random() * 0.8)  # +/-40% variation
         self.particles.append(Particle(r.x, r.y, math.cos(angle) * speed, math.sin(angle) * speed, c, decay, self.scale))

   #-----------------------------------------------------------------------------------------------
   # _step: one simulation tick
   def _step(self):
      # Randomly launch a new rocket: launch_rate per second -> chance per tick
      if self.rnd.random() < LAUNCH_RATE * TICK_S:
         self.rockets.append(Rocket(self.width, self.height, self.rnd, self.scale))

      for r in self.rockets:
         r.update()
         if r.exploded:
            self.explode(r)
      self.rockets = [r for r in self.rockets if not r.exploded]

      for p in self.particles:
         p.update()
      self.particles = [p for p in self.particles if not p.is_dead]

   #-----------------------------------------------------------------------------------------------
   def _draw(self):
      cv = self.cv
      cv.delete("all")
      for r in self.rockets:
         r.draw(cv)
      for p in self.particles:
         p.draw(cv)

   #-----------------------------------------------------------------------------------------------
   def _tick(self):
      if self._closing:
         return

      # The preview host was closed or switched to another screensaver
      if self.is_preview and not plat.preview_alive(self.preview_handle):
         self.close()
         return

      # Fixed 60 Hz simulation; catch up (a little) if a frame was late
      now = time.perf_counter()
      steps = 0
      while self._next_tick <= now and steps < 4:
         self._step()
         self._next_tick += TICK_S
         steps += 1
      if self._next_tick < now:          # too far behind: don't try to catch up
         self._next_tick = now + TICK_S

      if steps:                          # nothing changed if no step ran: don't redraw
         self._draw()

      # Round up so we don't wake a little early and run a frame with no step
      delay = max(1, math.ceil((self._next_tick - time.perf_counter()) * 1000))
      self.root.after(delay, self._tick)

   #-----------------------------------------------------------------------------------------------
   def close(self):
      if self._closing:
         return
      self._closing = True
      self.root.destroy()

   def run(self):
      self.root.mainloop()


#--------------------------------------------------------------------------------------------------
# parse_args: returns (mode, preview_handle). Windows passes '/p 1234' or '/p:1234' (and '/c:1234')
def parse_args(argv):
   if not argv:
      return "/s", None
   first = argv[0].strip().lower()
   mode = first[:2]
   if mode not in ("/s", "/p", "/c"):
      return "/s", None
   if mode == "/s":
      return mode, None
   # /p <hwnd> (preview window) or /c:<hwnd> (owner of the settings dialog)
   s = first[2:].lstrip(":") if len(first) > 2 else (argv[1] if len(argv) > 1 else "")
   try:
      return mode, int(s.strip())
   except ValueError:
      return mode, None


#--------------------------------------------------------------------------------------------------
# main
def main():
   mode, handle = parse_args(sys.argv[1:])

   if mode == "/c":
      plat.show_config(APP_TITLE, handle)
      return
   if mode == "/p" and (not handle or not plat.SUPPORTS_PREVIEW):
      return

   plat.init()

   with plat.timer_resolution():
      ScreenSaver(preview_handle=handle).run()


if __name__ == "__main__":
   main()
