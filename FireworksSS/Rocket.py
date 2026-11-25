#--------------------------------------------------------------------------------------------------
# FireworksSS: Rocket.py
#    (c) 2026 Remus Rigo
#       v1.0.20261105
#--------------------------------------------------------------------------------------------------

import math

from Colours import bright_colour, rgb_hex


class Rocket:

   GRAVITY = 0.25
   MAX_TRAIL = 14

   def __init__(self, screen_w, screen_h, rnd, scale=1.0):
      self.scale = scale          # < 1 in preview mode
      lo = int(screen_w * 0.1)
      self.x = float(rnd.randrange(lo, max(lo + 1, int(screen_w * 0.9))))
      self.y = float(screen_h)
      self.vx = (rnd.random() - 0.5) * 2 * scale

      # Pick an apex height, then compute the launch speed that reaches it
      apex_y = screen_h * (0.12 + rnd.random() * 0.38)
      rise = screen_h - apex_y
      self.vy = -math.sqrt(2 * self.GRAVITY * rise)

      self.colour = bright_colour(rnd)
      self.exploded = False
      self._trail = []

   #-----------------------------------------------------------------------------------------------
   # Update the rocket's position and trail
   def update(self):
      self._trail.append((self.x, self.y))
      if len(self._trail) > self.MAX_TRAIL:
         self._trail.pop(0)

      self.x += self.vx
      self.y += self.vy
      self.vy += self.GRAVITY

      if self.vy >= 0:            # reached the apex
         self.exploded = True

   #-----------------------------------------------------------------------------------------------
   # Draw the rocket and its trail
   def draw(self, cv):
      # Fading trail
      n = len(self._trail)
      width = max(1, round(2 * self.scale))
      for i in range(1, n):
         (x0, y0), (x1, y1) = self._trail[i - 1], self._trail[i]
         cv.create_line(x0, y0, x1, y1, fill=rgb_hex(self.colour, i / n), width=width)

      # Head
      h = max(1.0, 2 * self.scale)
      cv.create_oval(self.x - h, self.y - h, self.x + h, self.y + h, fill="white", outline="")
