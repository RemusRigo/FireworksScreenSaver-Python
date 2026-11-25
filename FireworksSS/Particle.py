#--------------------------------------------------------------------------------------------------
# FireworksSS: Particle.py
#    (c) 2026 Remus Rigo
#       v1.0.20261105
#--------------------------------------------------------------------------------------------------

from Colours import rgb_hex


class Particle:

   __slots__ = ("x", "y", "vx", "vy", "colour", "life", "decay", "scale")

   def __init__(self, x, y, vx, vy, colour, decay, scale=1.0):
      self.x, self.y = x, y
      self.vx, self.vy = vx, vy
      self.colour = colour
      self.life = 1.0             # 1 = fresh, 0 = dead
      self.decay = decay          # life lost per tick
      self.scale = scale          # < 1 in preview mode

   @property
   def is_dead(self):
      return self.life <= 0

   #-----------------------------------------------------------------------------------------------
   # Update the particle's position and life
   def update(self):
      self.vx *= 0.98             # air drag
      self.vy *= 0.98
      self.vy += 0.06 * self.scale   # gravity
      self.x += self.vx
      self.y += self.vy
      self.life -= self.decay

   #-----------------------------------------------------------------------------------------------
   # Draw the particle
   def draw(self, cv):
      if self.life <= 0:
         return
      size = max(1.0, (2.0 + 1.5 * self.life) * self.scale)
      h = size / 2
      fill = rgb_hex(self.colour, min(1.0, self.life))
      cv.create_oval(self.x - h, self.y - h, self.x + h, self.y + h, fill=fill, outline="")
