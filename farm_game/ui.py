# -*- coding: utf-8 -*-
"""
牧场经营游戏 - UI模块
"""

import pygame
import os
from config import WHITE, BLACK, GREEN, RED, YELLOW, GRAY, FONT_SIZE, CROPS, get_chinese_font, get_chinese_font_bold


class GameUI:
    def __init__(self):
        self.assets_dir = os.path.join(os.path.dirname(__file__), 'assets')
        self.icons = {}
        self._load_icons()
        
        # UI元素位置 - 调整到更合理的位置
        self.gold_x = 20
        self.gold_y = 20
        self.date_x = 20
        self.date_y = 60
        self.selected_seed_x = 20
        self.selected_seed_y = 100
        
        # 操作提示位置 - 调整到右下角
        self.hint_x = 580
        self.hint_y = 480
        
        # 按钮位置 - 确保在屏幕内
        self.shop_button_x = 700
        self.shop_button_y = 20
        self.button_width = 80
        self.button_height = 40
        
        # 信息栏宽度
        self.info_bar_width = 200
        self.info_bar_height = 32
    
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
        # 使用中文字体
        font = get_chinese_font(FONT_SIZE)
        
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
                               self.icons.get('water'), '当前: 浇水壶', (0, 100, 255))
        
        # 绘制操作提示
        self._draw_hints(screen)
        
        # 绘制商店按钮
        self._draw_button(screen, self.shop_button_x, self.shop_button_y,
                         '商店', GREEN, self.icons.get('shop'))
    
    def _draw_info_bar(self, screen, x, y, icon, text, text_color):
        # 背景 - 确保宽度足够
        background_rect = pygame.Rect(x, y, self.info_bar_width, self.info_bar_height)
        pygame.draw.rect(screen, (50, 50, 50, 200), background_rect, border_radius=5)
        pygame.draw.rect(screen, (100, 100, 100), background_rect, 2, border_radius=5)
        
        font = get_chinese_font(22)
        current_x = x + 8
        
        # 绘制图标
        if icon:
            screen.blit(icon, (current_x, y + 4))
            current_x += 28
        
        # 绘制文字
        text_surface = font.render(text, True, text_color)
        # 检查文字是否超出背景宽度
        if text_surface.get_width() > self.info_bar_width - current_x - 10:
            # 如果太长，缩小字体
            font_small = get_chinese_font(18)
            text_surface = font_small.render(text, True, text_color)
        screen.blit(text_surface, (current_x, y + 6))
    
    def _draw_hints(self, screen):
        font = get_chinese_font(16)
        hints = [
            'WASD/方向键: 移动',
            'E: 开垦/种植/收获',
            'Q: 浇水',
            '1-4: 选择种子',
            'B: 打开商店',
            '空格: 推进一天'
        ]
        
        # 计算背景大小
        max_width = 0
        for hint in hints:
            text_surface = font.render(hint, True, WHITE)
            max_width = max(max_width, text_surface.get_width())
        
        hint_bg_width = max_width + 20
        hint_bg_height = len(hints) * 24 + 10
        
        # 确保提示框在屏幕内
        if self.hint_x + hint_bg_width > 800:
            self.hint_x = 800 - hint_bg_width - 10
        if self.hint_y + hint_bg_height > 600:
            self.hint_y = 600 - hint_bg_height - 10
        
        # 半透明背景
        hint_bg = pygame.Rect(self.hint_x, self.hint_y, hint_bg_width, hint_bg_height)
        surface = pygame.Surface((hint_bg.width, hint_bg.height), pygame.SRCALPHA)
        pygame.draw.rect(surface, (0, 0, 0, 180), surface.get_rect(), border_radius=8)
        screen.blit(surface, (hint_bg.x, hint_bg.y))
        
        # 边框
        pygame.draw.rect(screen, (100, 100, 100), hint_bg, 2, border_radius=8)
        
        # 标题
        title_font = get_chinese_font_bold(18)
        title = title_font.render('操作说明', True, YELLOW)
        screen.blit(title, (self.hint_x + 10, self.hint_y + 5))
        
        # 绘制提示文字
        for i, hint in enumerate(hints):
            text_surface = font.render(hint, True, WHITE)
            screen.blit(text_surface, (self.hint_x + 10, self.hint_y + 28 + i * 24))
    
    def _draw_button(self, screen, x, y, text, color, icon=None):
        # 按钮背景 - 确保在屏幕内
        button_x = min(x, 800 - self.button_width)
        button_rect = pygame.Rect(button_x, y, self.button_width, self.button_height)
        pygame.draw.rect(screen, color, button_rect, border_radius=8)
        pygame.draw.rect(screen, BLACK, button_rect, 2, border_radius=8)
        
        font = get_chinese_font(18)
        current_x = button_x + 8
        
        # 图标
        if icon:
            screen.blit(icon, (current_x, y + 8))
            current_x += 28
        
        # 文字 - 居中
        text_surface = font.render(text, True, WHITE)
        if icon:
            text_rect = text_surface.get_rect(midleft=(current_x, y + self.button_height // 2))
        else:
            text_rect = text_surface.get_rect(center=(button_x + self.button_width // 2, 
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
        font = get_chinese_font(18)
        hint_text = {
            'till': '按 E 开垦',
            'plant': '按 E 种植',
            'water': '按 Q 浇水',
            'harvest': '按 E 收获'
        }.get(action, '')
        
        if hint_text:
            text_surface = font.render(hint_text, True, WHITE)
            # 确保提示在屏幕内
            text_rect = text_surface.get_rect(center=(tile_rect.centerx, max(tile_rect.y - 25, 25)))
            
            # 文字背景
            bg_rect = text_rect.inflate(12, 6)
            pygame.draw.rect(screen, (0, 0, 0, 200), bg_rect, border_radius=5)
            pygame.draw.rect(screen, (100, 100, 100), bg_rect, 1, border_radius=5)
            screen.blit(text_surface, text_rect)
