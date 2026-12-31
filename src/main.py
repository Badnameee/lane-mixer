import pyglet

from lib.music_player import MusicPlayer


player = MusicPlayer('HIGH5LANDER.mp3')
player.start()
pyglet.app.run()