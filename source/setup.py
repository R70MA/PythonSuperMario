__author__ = 'marble_xu'

import os
import pygame as pg
from . import constants as c
from . import tools

pg.mixer.pre_init(44100, -16, 2, 512)
pg.init()
try:
    pg.mixer.init()
except Exception:
    # Try alternate audio drivers on Windows
    for _drv in ('directsound', 'winmm', 'wasapi'):
        try:
            os.environ['SDL_AUDIODRIVER'] = _drv
            pg.mixer.init()
            break
        except Exception:
            pass
pg.event.set_allowed([pg.KEYDOWN, pg.KEYUP, pg.QUIT])
pg.display.set_caption(c.ORIGINAL_CAPTION)
SCREEN = pg.display.set_mode(c.SCREEN_SIZE)
SCREEN_RECT = SCREEN.get_rect()

GFX = tools.load_all_gfx(os.path.join("resources","graphics"))
SFX = tools.load_all_sfx(os.path.join("resources","sounds"))
MUSIC = tools.load_all_music(os.path.join("resources","sounds"))