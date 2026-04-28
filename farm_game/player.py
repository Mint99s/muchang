# -*- coding: utf-8 -*-
"""
牧场经营游戏 - 玩家类
"""

import pygame
import os
from config import (
    PLAYER_SPEED, PLAYER_START_X, PLAYER_START_Y, TILE_SIZE,
    FARM_OFFSET_X, FARM_OFFSET_Y, FARM_ROWS, FARM_COLS
)


class Player:
    def __init__(self):
        # 加载玩家图片
        assets_dir = os.path.join(os.path.dirname(__file__), 'assets')
        self.image = pygame.image.load(
            os.path.join(assets_dir, 'characters', 'player.png')
        ).convert_alpha()
        
        # 缩放图片到合适大小
        self.image = pygame.transform.scale(self.image, (TILE_SIZE - 10, TILE_SIZE - 10))
        
        # 初始位置 - 调整到农场中心
        farm_center_x = FARM_OFFSET_X + (FARM_COLS * TILE_SIZE) // 2
        farm_center_y = FARM_OFFSET_Y + (FARM_ROWS * TILE_SIZE) // 2
        self.x = farm_center_x - self.image.get_width() // 2
        self.y = farm_center_y - self.image.get_height() // 2
        
        # 速度
        self.speed = PLAYER_SPEED
        
        # 方向和移动状态
        self.direction = 'down'
        self.moving = False
        
        # 持有物品
        self.selected_seed = None
        self.has_watering_can = True
        
        # 背包
        self.inventory = {
            'turnip': 5,
            'corn': 3,
            'tomato': 0,
            'pumpkin': 0
        }
        
        # 农场边界（带一些缓冲空间）
        self._calculate_farm_bounds()
    
    def _calculate_farm_bounds(self):
        """计算玩家可以活动的农场边界"""
        # 农场实际区域
        farm_left = FARM_OFFSET_X
        farm_top = FARM_OFFSET_Y
        farm_right = FARM_OFFSET_X + FARM_COLS * TILE_SIZE
        farm_bottom = FARM_OFFSET_Y + FARM_ROWS * TILE_SIZE
        
        # 玩家活动边界（农场周围增加一个地块的缓冲空间）
        self.min_x = max(0, farm_left - TILE_SIZE)
        self.max_x = farm_right + TILE_SIZE - self.image.get_width()
        self.min_y = max(0, farm_top - TILE_SIZE)
        self.max_y = farm_bottom + TILE_SIZE - self.image.get_height()
        
        # 确保不会超出屏幕
        screen_width = 800
        screen_height = 600
        self.max_x = min(self.max_x, screen_width - self.image.get_width())
        self.max_y = min(self.max_y, screen_height - self.image.get_height())
    
    def update(self, keys, screen_width, screen_height):
        dx, dy = 0, 0
        
        if keys[pygame.K_w] or keys[pygame.K_UP]:
            dy = -self.speed
            self.direction = 'up'
        if keys[pygame.K_s] or keys[pygame.K_DOWN]:
            dy = self.speed
            self.direction = 'down'
        if keys[pygame.K_a] or keys[pygame.K_LEFT]:
            dx = -self.speed
            self.direction = 'left'
        if keys[pygame.K_d] or keys[pygame.K_RIGHT]:
            dx = self.speed
            self.direction = 'right'
        
        self.moving = dx != 0 or dy != 0
        
        # 计算新位置
        new_x = self.x + dx
        new_y = self.y + dy
        
        # 农场边界检查 - 限制在农场区域内（带缓冲）
        if self.min_x <= new_x <= self.max_x:
            self.x = new_x
        if self.min_y <= new_y <= self.max_y:
            self.y = new_y
    
    def draw(self, screen):
        screen.blit(self.image, (self.x, self.y))
    
    def get_rect(self):
        return pygame.Rect(self.x, self.y, self.image.get_width(), self.image.get_height())
    
    def get_center(self):
        return (self.x + self.image.get_width() // 2, 
                self.y + self.image.get_height() // 2)
    
    def add_seed(self, crop_type, amount):
        if crop_type in self.inventory:
            self.inventory[crop_type] += amount
            return True
        return False
    
    def remove_seed(self, crop_type):
        if crop_type in self.inventory and self.inventory[crop_type] > 0:
            self.inventory[crop_type] -= 1
            return True
        return False
    
    def has_seed(self, crop_type):
        return self.inventory.get(crop_type, 0) > 0
    
    def get_seed_count(self, crop_type):
        return self.inventory.get(crop_type, 0)
    
    def select_seed(self, crop_type):
        if self.has_seed(crop_type):
            self.selected_seed = crop_type
            return True
        return False
