# -*- coding: utf-8 -*-
"""
牧场经营游戏 - 农场地块类
"""

import pygame
import os
from config import TILE_SIZE
from crop import Crop


class FarmTile:
    def __init__(self, row, col, offset_x, offset_y):
        self.row = row
        self.col = col
        self.offset_x = offset_x
        self.offset_y = offset_y
        
        # 计算在屏幕上的位置
        self.x = offset_x + col * TILE_SIZE
        self.y = offset_y + row * TILE_SIZE
        
        # 地块状态
        self.tilled = False  # 是否已开垦
        self.watered = False  # 是否已浇水
        self.crop = None  # 种植的作物
        
        # 加载图片
        self._load_images()
    
    def _load_images(self):
        assets_dir = os.path.join(os.path.dirname(__file__), 'assets')
        items_dir = os.path.join(assets_dir, 'items')
        
        # 草地图片（未开垦）
        grass_path = os.path.join(items_dir, 'grass.png')
        if os.path.exists(grass_path):
            self.grass_image = pygame.image.load(grass_path).convert_alpha()
            self.grass_image = pygame.transform.scale(self.grass_image, (TILE_SIZE, TILE_SIZE))
        else:
            self.grass_image = pygame.Surface((TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)
            pygame.draw.rect(self.grass_image, (34, 139, 34), (0, 0, TILE_SIZE, TILE_SIZE))
        
        # 干燥土壤图片（已开垦）
        dry_soil_path = os.path.join(items_dir, 'soil_dry.png')
        if os.path.exists(dry_soil_path):
            self.dry_soil_image = pygame.image.load(dry_soil_path).convert_alpha()
            self.dry_soil_image = pygame.transform.scale(self.dry_soil_image, (TILE_SIZE, TILE_SIZE))
        else:
            self.dry_soil_image = pygame.Surface((TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)
            pygame.draw.rect(self.dry_soil_image, (139, 69, 19), (0, 0, TILE_SIZE, TILE_SIZE))
        
        # 湿润土壤图片（已浇水）
        wet_soil_path = os.path.join(items_dir, 'soil_wet.png')
        if os.path.exists(wet_soil_path):
            self.wet_soil_image = pygame.image.load(wet_soil_path).convert_alpha()
            self.wet_soil_image = pygame.transform.scale(self.wet_soil_image, (TILE_SIZE, TILE_SIZE))
        else:
            self.wet_soil_image = pygame.Surface((TILE_SIZE, TILE_SIZE), pygame.SRCALPHA)
            pygame.draw.rect(self.wet_soil_image, (101, 67, 33), (0, 0, TILE_SIZE, TILE_SIZE))
    
    def till(self):
        if not self.tilled and self.crop is None:
            self.tilled = True
            return True
        return False
    
    def water(self):
        if self.tilled and not self.watered:
            self.watered = True
            # 如果有作物，也给作物浇水
            if self.crop:
                self.crop.water()
            return True
        return False
    
    def plant(self, crop_type):
        if self.tilled and self.crop is None:
            self.crop = Crop(crop_type)
            return True
        return False
    
    def harvest(self):
        if self.crop and self.crop.is_mature:
            sell_price = self.crop.get_sell_price()
            self.crop = None
            # 收获后土地保持已开垦状态，但需要重新浇水
            self.watered = False
            return sell_price
        return 0
    
    def next_day(self):
        # 每天浇水效果消失
        if self.watered:
            self.watered = False
        
        # 作物生长
        if self.crop:
            self.crop.next_day()
    
    def get_rect(self):
        return pygame.Rect(self.x, self.y, TILE_SIZE, TILE_SIZE)
    
    def get_image(self):
        if not self.tilled:
            return self.grass_image
        elif self.watered:
            return self.wet_soil_image
        else:
            return self.dry_soil_image
    
    def draw(self, screen):
        # 绘制土地
        screen.blit(self.get_image(), (self.x, self.y))
        
        # 绘制作物
        if self.crop:
            crop_image = self.crop.get_image()
            # 作物居中显示
            crop_x = self.x + (TILE_SIZE - crop_image.get_width()) // 2
            crop_y = self.y + (TILE_SIZE - crop_image.get_height()) // 2
            screen.blit(crop_image, (crop_x, crop_y))
    
    def is_hovered(self, mouse_pos):
        return self.get_rect().collidepoint(mouse_pos)
