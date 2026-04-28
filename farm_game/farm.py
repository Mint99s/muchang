# -*- coding: utf-8 -*-
"""
牧场经营游戏 - 农场类
"""

import pygame
import os
from farm_tile import FarmTile
from config import FARM_ROWS, FARM_COLS, FARM_OFFSET_X, FARM_OFFSET_Y, TILE_SIZE


class Farm:
    def __init__(self):
        self.rows = FARM_ROWS
        self.cols = FARM_COLS
        self.offset_x = FARM_OFFSET_X
        self.offset_y = FARM_OFFSET_Y
        
        # 创建农场地块
        self.tiles = []
        for row in range(self.rows):
            row_tiles = []
            for col in range(self.cols):
                tile = FarmTile(row, col, self.offset_x, self.offset_y)
                row_tiles.append(tile)
            self.tiles.append(row_tiles)
        
        # 加载背景图片
        assets_dir = os.path.join(os.path.dirname(__file__), 'assets')
        bg_path = os.path.join(assets_dir, 'backgrounds', 'farm_background.png')
        if os.path.exists(bg_path):
            self.background = pygame.image.load(bg_path).convert()
        else:
            self.background = pygame.Surface((800, 600))
            self.background.fill((34, 139, 34))
    
    def draw(self, screen):
        # 绘制背景
        screen.blit(self.background, (0, 0))
        
        # 绘制所有地块
        for row in self.tiles:
            for tile in row:
                tile.draw(screen)
        
        # 绘制农场边界
        farm_width = self.cols * TILE_SIZE
        farm_height = self.rows * TILE_SIZE
        border_rect = pygame.Rect(self.offset_x - 5, self.offset_y - 5, 
                                   farm_width + 10, farm_height + 10)
        pygame.draw.rect(screen, (139, 69, 19), border_rect, 5)
    
    def get_tile_at(self, mouse_pos):
        """获取鼠标位置下的地块"""
        for row in self.tiles:
            for tile in row:
                if tile.is_hovered(mouse_pos):
                    return tile
        return None
    
    def get_tile_near_player(self, player_center, max_distance=80):
        """获取玩家附近的地块"""
        for row in self.tiles:
            for tile in row:
                tile_center = (tile.x + TILE_SIZE // 2, tile.y + TILE_SIZE // 2)
                distance = ((player_center[0] - tile_center[0]) ** 2 + 
                           (player_center[1] - tile_center[1]) ** 2) ** 0.5
                if distance < max_distance:
                    return tile
        return None
    
    def next_day(self):
        """推进一天，所有作物生长"""
        for row in self.tiles:
            for tile in row:
                tile.next_day()
    
    def get_all_tiles(self):
        all_tiles = []
        for row in self.tiles:
            all_tiles.extend(row)
        return all_tiles
