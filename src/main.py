from __future__ import annotations

from pyglet_gamemaker import Window

from lib.scenes.level import Level

window = Window()
window.add_scene(Level('test'))
window.run()
