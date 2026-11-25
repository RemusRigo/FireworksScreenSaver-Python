#--------------------------------------------------------------------------------------------------
# FireworksSS: Colours.py: colour helpers
#    (c) 2026 Remus Rigo
#       v1.0.20261105
#--------------------------------------------------------------------------------------------------
# tkinter has no alpha, but the background is black, so fading = scaling the RGB values.
#--------------------------------------------------------------------------------------------------


def rgb_hex(c, alpha=1.0):
   """(r, g, b) -> '#rrggbb', darkened by alpha (0..1)."""
   r, g, b = c
   return "#%02x%02x%02x" % (int(r * alpha), int(g * alpha), int(b * alpha))


def bright_colour(rnd):
   """Random bright colour."""
   return (rnd.randint(120, 255), rnd.randint(120, 255), rnd.randint(120, 255))
