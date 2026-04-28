# -*- coding: utf-8 -*-
"""
牧场经营游戏 - 商店类
"""

import pygame
import os
from config import SHOP_ITEMS, TILE_SIZE, WHITE, BLACK, GREEN, RED, YELLOW, GRAY


class Shop:
    def __init__(self):
        self.items = SHOP_ITEMS
        self.selected_index = 0
        self.visible = False
        
        # 加载背景图片
        assets_dir = os.path.join(os.path.dirname(__file__), 'assets')
        bg_path = os.path.join(assets_dir, 'backgrounds', 'shop_background.png')
        if os.path.exists(bg_path):
            self.background = pygame.image.load(bg_path).convert()
        else:
            self.background = pygame.Surface((800, 600))
            self.background.fill((210, 180, 140))
        
        # 商店位置和大小
        self.x = 100
        self.y = 80
        self.width = 600
        self.height = 440
        
        # 物品列表位置
        self.item_list_x = 150
        self.item_list_y = 130
        self.item_width = 500
        self.item_height = 60
        self.item_spacing = 70
        
        # 按钮位置
        self.button_width = 100
        self.button_height = 40
        self.buy_button_x = 500
        self.buy_button_y = 150
        self.close_button_x = 620
        self.close_button_y = 90
    
    def toggle(self):
        self.visible = not self.visible
        if self.visible:
            self.selected_index = 0
    
    def draw(self, screen, gold, player_inventory):
        if not self.visible:
            return
        
        # 绘制背景
        screen.blit(self.background, (0, 0))
        
        # 绘制商店窗口边框
        pygame.draw.rect(screen, BLACK, (self.x - 5, self.y - 5, self.width + 10, self.height + 10), 5)
        pygame.draw.rect(screen, (255, 248, 220), (self.x, self.y, self.width, self.height))
        
        # 标题
        font_large = pygame.font.Font(None, 36)
        title = font_large.render('商店', True, BLACK)
        screen.blit(title, (self.x + 20, self.y + 20))
        
        # 显示金币
        font = pygame.font.Font(None, 28)
        gold_text = font.render(f'金币: {gold}', True, YELLOW)
        screen.blit(gold_text, (self.x + self.width - 150, self.y + 20))
        
        # 绘制物品列表
        font = pygame.font.Font(None, 24)
        for i, item in enumerate(self.items):
            item_x = self.item_list_x
            item_y = self.item_list_y + i * self.item_spacing
            
            # 高亮选中项
            if i == self.selected_index:
                pygame.draw.rect(screen, (200, 230, 255), 
                                (item_x - 5, item_y - 5, self.item_width + 10, self.item_height + 10), 
                                border_radius=5)
            
            # 物品背景
            pygame.draw.rect(screen, (240, 240, 240), 
                            (item_x, item_y, self.item_width, self.item_height), 
                            border_radius=5)
            
            # 物品名称
            name_text = font.render(item['name'], True, BLACK)
            screen.blit(name_text, (item_x + 20, item_y + 10))
            
            # 物品价格
            price_text = font.render(f'价格: {item["price"]} 金币', True, RED)
            screen.blit(price_text, (item_x + 20, item_y + 32))
            
            # 显示玩家拥有数量
            crop_type = item['crop']
            count = player_inventory.get(crop_type, 0)
            count_text = font.render(f'拥有: {count}', True, GREEN)
            screen.blit(count_text, (item_x + self.item_width - 100, item_y + 20))
        
        # 购买按钮
        self._draw_button(screen, 
                         self.buy_button_x, 
                         self.buy_button_y + self.selected_index * self.item_spacing,
                         '购买', 
                         GREEN if self.selected_index < len(self.items) else GRAY)
        
        # 关闭按钮
        self._draw_button(screen, self.close_button_x, self.close_button_y, 'X', RED)
        
        # 提示文字
        font_small = pygame.font.Font(None, 20)
        hint = font_small.render('使用 方向键/WS 选择，Enter 购买，ESC 关闭', True, GRAY)
        screen.blit(hint, (self.x + 20, self.y + self.height - 30))
    
    def _draw_button(self, screen, x, y, text, color):
        pygame.draw.rect(screen, color, (x, y, self.button_width, self.button_height), border_radius=5)
        pygame.draw.rect(screen, BLACK, (x, y, self.button_width, self.button_height), 2, border_radius=5)
        
        font = pygame.font.Font(None, 24)
        text_surface = font.render(text, True, WHITE)
        text_rect = text_surface.get_rect(center=(x + self.button_width // 2, y + self.button_height // 2))
        screen.blit(text_surface, text_rect)
    
    def handle_input(self, keys, gold, player_inventory):
        if not self.visible:
            return None, gold
        
        # 上下移动选择
        if keys[pygame.K_UP] or keys[pygame.K_w]:
            if self.selected_index > 0:
                self.selected_index -= 1
                return 'moved', gold
        
        if keys[pygame.K_DOWN] or keys[pygame.K_s]:
            if self.selected_index < len(self.items) - 1:
                self.selected_index += 1
                return 'moved', gold
        
        # Enter 购买
        if keys[pygame.K_RETURN] or keys[pygame.K_KP_ENTER]:
            item = self.items[self.selected_index]
            if gold >= item['price']:
                gold -= item['price']
                crop_type = item['crop']
                player_inventory[crop_type] = player_inventory.get(crop_type, 0) + 5
                return 'bought', gold
        
        # ESC 关闭
        if keys[pygame.K_ESCAPE]:
            self.toggle()
            return 'closed', gold
        
        return None, gold
    
    def handle_click(self, mouse_pos, gold, player_inventory):
        if not self.visible:
            return None, gold
        
        # 检查关闭按钮
        close_rect = pygame.Rect(self.close_button_x, self.close_button_y, 
                                 self.button_width, self.button_height)
        if close_rect.collidepoint(mouse_pos):
            self.toggle()
            return 'closed', gold
        
        # 检查购买按钮
        buy_rect = pygame.Rect(self.buy_button_x, 
                              self.buy_button_y + self.selected_index * self.item_spacing,
                              self.button_width, self.button_height)
        if buy_rect.collidepoint(mouse_pos):
            item = self.items[self.selected_index]
            if gold >= item['price']:
                gold -= item['price']
                crop_type = item['crop']
                player_inventory[crop_type] = player_inventory.get(crop_type, 0) + 5
                return 'bought', gold
        
        # 检查点击选择物品
        for i, item in enumerate(self.items):
            item_x = self.item_list_x
            item_y = self.item_list_y + i * self.item_spacing
            item_rect = pygame.Rect(item_x, item_y, self.item_width, self.item_height)
            
            if item_rect.collidepoint(mouse_pos):
                self.selected_index = i
                return 'selected', gold
        
        return None, gold
