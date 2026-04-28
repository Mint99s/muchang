# -*- coding: utf-8 -*-
"""
牧场经营游戏 - 作物类
"""

import pygame
import os
from config import CROPS, TILE_SIZE


class Crop:
    def __init__(self, crop_type):
        self.crop_type = crop_type
        self.config = CROPS[crop_type]
        
        # 生长阶段
        self.growth_stage = 0
        self.max_stages = 4  # seed, sprout, growing, mature
        
        # 生长天数
        self.days_planted = 0
        self.days_to_grow = self.config['growth_time']
        
        # 浇水状态
        self.water_count = 0
        self.water_needed = self.config['water_needed']
        
        # 是否成熟
        self.is_mature = False
        
        # 加载图片
        self.images = self._load_images()
    
    def _load_images(self):
        assets_dir = os.path.join(os.path.dirname(__file__), 'assets')
        crops_dir = os.path.join(assets_dir, 'crops')
        
        images = []
        stages = ['seed', 'sprout', 'growing', 'mature']
        
        for stage in stages:
            image_path = os.path.join(crops_dir, f'{self.crop_type}_{stage}.png')
            if os.path.exists(image_path):
                image = pygame.image.load(image_path).convert_alpha()
                image = pygame.transform.scale(image, (TILE_SIZE - 10, TILE_SIZE - 10))
                images.append(image)
            else:
                # 如果图片不存在，创建一个占位符
                image = pygame.Surface((TILE_SIZE - 10, TILE_SIZE - 10), pygame.SRCALPHA)
                images.append(image)
        
        return images
    
    def water(self):
        if self.water_count < self.water_needed:
            self.water_count += 1
            return True
        return False
    
    def next_day(self):
        if self.is_mature:
            return
        
        # 只有浇过水才能生长
        if self.water_count > 0:
            self.days_planted += 1
            self.water_count -= 1  # 浇水效果只持续一天
            
            # 更新生长阶段
            growth_progress = self.days_planted / self.days_to_grow
            if growth_progress >= 0.75:
                self.growth_stage = 3
                self.is_mature = True
            elif growth_progress >= 0.5:
                self.growth_stage = 2
            elif growth_progress >= 0.25:
                self.growth_stage = 1
            else:
                self.growth_stage = 0
    
    def get_image(self):
        if 0 <= self.growth_stage < len(self.images):
            return self.images[self.growth_stage]
        return self.images[-1]
    
    def get_name(self):
        return self.config['name']
    
    def get_sell_price(self):
        return self.config['sell_price']
    
    def get_buy_price(self):
        return self.config['buy_price']
