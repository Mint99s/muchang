# -*- coding: utf-8 -*-
"""
牧场经营游戏 - UI模块
"""

import pygame
import os
from config import WHITE, BLACK, GREEN, RED, YELLOW, GRAY, FONT_SIZE, CROPS


class GameUI:
    def __init__(self):
        self.assets_dir = os.path.join(os.path.dirname(__file__), 'assets')
        self.icons = {}
        self._load_icons()
        
        # UI元素位置
        self.gold_x = 20
        self.gold_y = 20
        self.date_x = 20
        self.date_y = 60
        self.selected_seed_x = 20
        self.selected_seed_y = 100
        
        # 操作提示位置
        self.hint_x = 20
        self.hint_y = 550
        
        # 按钮位置
        self.shop_button_x = 700
        self.shop_button_y = 20
        self.button_width = 80
        self.button_height = 40
    
    def _load_icons(self):
        ui_dir = os.path.join(self.assets_dir, 'ui')
        
        # 金币图标
        coin_path = os.path.join(ui_dir, 'coin.png')
        if os.path.exists(coin_path):
            self.icons['coin'] = pygame.image.load(coin_path).convert_alpha()
            self.icons['coin'] = pygame.transform.scale(self.icons['coin'], (24, 24))
        
        # 日历图标
        calendar_path = os.path.join(ui_dir, 'calendar.png')
        if os.path.exists(calendar_path):
            self.icons['calendar'] = pygame.image.load(calendar_path).convert_alpha()
            self.icons['calendar'] = pygame.transform.scale(self.icons['calendar'], (24, 24))
        
        # 商店图标
        shop_path = os.path.join(ui_dir, 'shop_icon.png')
        if os.path.exists(shop_path):
            self.icons['shop'] = pygame.image.load(shop_path).convert_alpha()
            self.icons['shop'] = pygame.transform.scale(self.icons['shop'], (24, 24))
        
        # 浇水壶图标
        water_path = os.path.join(ui_dir, 'watering_can.png')
        if os.path.exists(water_path):
            self.icons['water'] = pygame.image.load(water_path).convert_alpha()
            self.icons['water'] = pygame.transform.scale(self.icons['water'], (24, 24))
        
        # 种子袋图标
        seed_path = os.path.join(ui_dir, 'seed_bag.png')
        if os.path.exists(seed_path):
            self.icons['seed'] = pygame.image.load(seed_path).convert_alpha()
            self.icons['seed'] = pygame.transform.scale(self.icons['seed'], (24, 24))
    
    def draw(self, screen, gold, day, season, selected_seed, player_inventory):
        font = pygame.font.Font(None, FONT_SIZE)
        
        # 绘制金币
        self._draw_info_bar(screen, self.gold_x, self.gold_y, 
                           self.icons.get('coin'), f'金币: {gold}', YELLOW)
        
        # 绘制日期
        date_text = f'{season} 第 {day} 天'
        self._draw_info_bar(screen, self.date_x, self.date_y,
                           self.icons.get('calendar'), date_text, WHITE)
        
        # 绘制当前选择的种子
        if selected_seed:
            crop_info = CROPS.get(selected_seed, {})
            crop_name = crop_info.get('name', selected_seed)
            seed_count = player_inventory.get(selected_seed, 0)
            seed_text = f'当前: {crop_name} 种子 (x{seed_count})'
            self._draw_info_bar(screen, self.selected_seed_x, self.selected_seed_y,
                               self.icons.get('seed'), seed_text, GREEN)
        else:
            self._draw_info_bar(screen, self.selected_seed_x, self.selected_seed_y,
                               self.icons.get('water'), '当前: 浇水壶', BLUE if 'BLUE' in dir() else (0, 100, 255))
        
        # 绘制操作提示
        self._draw_hints(screen)
        
        # 绘制商店按钮
        self._draw_button(screen, self.shop_button_x, self.shop_button_y,
                         '商店', GREEN, self.icons.get('shop'))
    
    def _draw_info_bar(self, screen, x, y, icon, text, text_color):
        # 背景
        background_rect = pygame.Rect(x, y, 180, 32)
        pygame.draw.rect(screen, (50, 50, 50, 200), background_rect, border_radius=5)
        pygame.draw.rect(screen, (100, 100, 100), background_rect, 2, border_radius=5)
        
        font = pygame.font.Font(None, 24)
        current_x = x + 8
        
        # 绘制图标
        if icon:
            screen.blit(icon, (current_x, y + 4))
            current_x += 28
        
        # 绘制文字
        text_surface = font.render(text, True, text_color)
        screen.blit(text_surface, (current_x, y + 6))
    
    def _draw_hints(self, screen):
        font = pygame.font.Font(None, 18)
        hints = [
            'WASD/方向键: 移动',
            'E: 开垦/种植/收获',
            'Q: 浇水',
            '1-4: 选择种子',
            'B: 打开商店',
            '空格: 推进一天'
        ]
        
        # 半透明背景
        hint_bg = pygame.Rect(self.hint_x - 5, self.hint_y - 5, 400, len(hints) * 22 + 10)
        surface = pygame.Surface((hint_bg.width, hint_bg.height), pygame.SRCALPHA)
        pygame.draw.rect(surface, (0, 0, 0, 150), surface.get_rect(), border_radius=5)
        screen.blit(surface, (hint_bg.x, hint_bg.y))
        
        # 绘制提示文字
        for i, hint in enumerate(hints):
            text_surface = font.render(hint, True, WHITE)
            screen.blit(text_surface, (self.hint_x, self.hint_y + i * 22))
    
    def _draw_button(self, screen, x, y, text, color, icon=None):
        # 按钮背景
        button_rect = pygame.Rect(x, y, self.button_width, self.button_height)
        pygame.draw.rect(screen, color, button_rect, border_radius=5)
        pygame.draw.rect(screen, BLACK, button_rect, 2, border_radius=5)
        
        font = pygame.font.Font(None, 20)
        current_x = x + 8
        
        # 图标
        if icon:
            screen.blit(icon, (current_x, y + 8))
            current_x += 28
        
        # 文字
        text_surface = font.render(text, True, WHITE)
        text_rect = text_surface.get_rect(center=(x + self.button_width // 2 + (icon is not None) * 10, 
                                                   y + self.button_height // 2))
        screen.blit(text_surface, text_rect)
    
    def is_shop_button_clicked(self, mouse_pos):
        button_rect = pygame.Rect(self.shop_button_x, self.shop_button_y,
                                 self.button_width, self.button_height)
        return button_rect.collidepoint(mouse_pos)
    
    def draw_tile_highlight(self, screen, tile_rect, action):
        """绘制地块高亮和操作提示"""
        # 高亮边框
        pygame.draw.rect(screen, YELLOW, tile_rect, 3)
        
        # 操作提示
        font = pygame.font.Font(None, 20)
        hint_text = {
            'till': '按 E 开垦',
            'plant': '按 E 种植',
            'water': '按 Q 浇水',
            'harvest': '按 E 收获'
        }.get(action, '')
        
        if hint_text:
            text_surface = font.render(hint_text, True, WHITE)
            text_rect = text_surface.get_rect(center=(tile_rect.centerx, tile_rect.y - 20))
            
            # 文字背景
            bg_rect = text_rect.inflate(10, 4)
            pygame.draw.rect(screen, (0, 0, 0, 180), bg_rect)
            screen.blit(text_surface, text_rect)
