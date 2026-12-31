import json

import pyglet

from lib.controller import Controller
from pyglet_gamemaker.window import Window
from lib.resources import data_loader

window = Window()
with data_loader.file('settings/default.json') as file:
	keybinds = json.load(file)['keybinds']
Controller(window, keybinds)
