# -*- coding: utf-8 -*-
"""
牧场经营游戏 - 配置文件
"""

import pygame
import os
import sys

# 确保编码正确
if sys.platform == 'win32':
    os.environ['PYTHONIOENCODING'] = 'utf-8'

# 游戏常量
SCREEN_WIDTH = 800
SCREEN_HEIGHT = 600
TILE_SIZE = 64
FPS = 60

# 颜色定义
WHITE = (255, 255, 255)
BLACK = (0, 0, 0)
GREEN = (34, 139, 34)
BROWN = (139, 69, 19)
BLUE = (0, 100, 255)
RED = (255, 0, 0)
YELLOW = (255, 215, 0)
GRAY = (128, 128, 128)

# 字体设置
FONT_SIZE = 24
FONT_SIZE_LARGE = 36

# 中文字体支持
def get_chinese_font(size):
    font_paths = [
        'C:/Windows/Fonts/msyh.ttc',
        'C:/Windows/Fonts/simhei.ttf',
        'C:/Windows/Fonts/simsun.ttc',
        'C:/Windows/Fonts/msyhbd.ttc',
    ]
    
    for font_path in font_paths:
        try:
            if os.path.exists(font_path):
                return pygame.font.Font(font_path, size)
        except:
            continue
    
    try:
        return pygame.font.SysFont('microsoftyahei,simhei,simsun', size)
    except:
        return pygame.font.Font(None, size)

def get_chinese_font_bold(size):
    font_paths = [
        'C:/Windows/Fonts/msyhbd.ttc',
        'C:/Windows/Fonts/simhei.ttf',
    ]
    
    for font_path in font_paths:
        try:
            if os.path.exists(font_path):
                return pygame.font.Font(font_path, size)
        except:
            continue
    
    try:
        return pygame.font.SysFont('microsoftyahei,simhei', size, bold=True)
    except:
        return pygame.font.Font(None, size)

# 玩家设置
PLAYER_SPEED = 4
PLAYER_START_X = 400
PLAYER_START_Y = 300

# 农场设置
FARM_ROWS = 5
FARM_COLS = 8
FARM_OFFSET_X = 100
FARM_OFFSET_Y = 150

# 作物设置
CROPS = {
    'turnip': {
        'name': '萝卜',
        'buy_price': 10,
        'sell_price': 20,
        'growth_time': 3,
        'water_needed': 2
    },
    'corn': {
        'name': '玉米',
        'buy_price': 20,
        'sell_price': 50,
        'growth_time': 5,
        'water_needed': 3
    },
    'tomato': {
        'name': '番茄',
        'buy_price': 30,
        'sell_price': 80,
        'growth_time': 7,
        'water_needed': 4
    },
    'pumpkin': {
        'name': '南瓜',
        'buy_price': 50,
        'sell_price': 150,
        'growth_time': 10,
        'water_needed': 5
    }
}

# 初始设置
STARTING_GOLD = 100
STARTING_DATE = 1
STARTING_SEASON = '春季'

# 商店物品
SHOP_ITEMS = [
    {'type': 'seed', 'crop': 'turnip', 'name': '萝卜种子', 'price': 10},
    {'type': 'seed', 'crop': 'corn', 'name': '玉米种子', 'price': 20},
    {'type': 'seed', 'crop': 'tomato', 'name': '番茄种子', 'price': 30},
    {'type': 'seed', 'crop': 'pumpkin', 'name': '南瓜种子', 'price': 50},
]
