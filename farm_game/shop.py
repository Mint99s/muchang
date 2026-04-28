# -*- coding: utf-8 -*-
"""
牧场经营游戏 - 商店类
"""

import pygame
import os
from config import (
    SHOP_ITEMS, TILE_SIZE, WHITE, BLACK, GREEN, RED, YELLOW, GRAY,
    get_chinese_font, get_chinese_font_bold
)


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
        
        # 商店位置和大小 - 调整到合适的大小，确保在屏幕内
        self.screen_width = 800
        self.screen_height = 600
        self.width = 560  # 稍微减小宽度
        self.height = 420
        self.x = (self.screen_width - self.width) // 2  # 居中
        self.y = (self.screen_height - self.height) // 2
        
        # 物品列表位置 - 调整到商店内部
        self.item_list_x = self.x + 30
        self.item_list_y = self.y + 80
        self.item_width = self.width - 140  # 留出空间给购买按钮
        self.item_height = 60
        self.item_spacing = 70
        
        # 按钮位置 - 调整到商店内部
        self.button_width = 90
        self.button_height = 36
        self.buy_button_x = self.x + self.width - 110  # 放在物品列表右侧
        self.close_button_x = self.x + self.width - 50
        self.close_button_y = self.y + 10
    
    def toggle(self):
        self.visible = not self.visible
        if self.visible:
            self.selected_index = 0
    
    def draw(self, screen, gold, player_inventory):
        if not self.visible:
            return
        
        # 绘制背景
        screen.blit(self.background, (0, 0))
        
        # 半透明遮罩
        overlay = pygame.Surface((self.screen_width, self.screen_height), pygame.SRCALPHA)
        pygame.draw.rect(overlay, (0, 0, 0, 128), overlay.get_rect())
        screen.blit(overlay, (0, 0))
        
        # 绘制商店窗口边框
        window_rect = pygame.Rect(self.x, self.y, self.width, self.height)
        pygame.draw.rect(screen, (255, 248, 220), window_rect, border_radius=10)
        pygame.draw.rect(screen, (139, 69, 19), window_rect, 4, border_radius=10)
        
        # 标题栏
        title_rect = pygame.Rect(self.x, self.y, self.width, 50)
        pygame.draw.rect(screen, (139, 69, 19), (self.x, self.y, self.width, 50), border_top_left_radius=10, border_top_right_radius=10)
        
        # 标题
        title_font = get_chinese_font_bold(28)
        title = title_font.render('种子商店', True, WHITE)
        title_rect = title.get_rect(center=(self.x + self.width // 2, self.y + 25))
        screen.blit(title, title_rect)
        
        # 显示金币
        gold_font = get_chinese_font(20)
        gold_text = gold_font.render(f'金币: {gold}', True, YELLOW)
        screen.blit(gold_text, (self.x + 20, self.y + 15))
        
        # 关闭按钮
        self._draw_close_button(screen)
        
        # 绘制物品列表
        item_font = get_chinese_font(18)
        for i, item in enumerate(self.items):
            item_x = self.item_list_x
            item_y = self.item_list_y + i * self.item_spacing
            
            # 物品矩形
            item_rect = pygame.Rect(item_x, item_y, self.item_width, self.item_height)
            
            # 高亮选中项
            if i == self.selected_index:
                pygame.draw.rect(screen, (200, 230, 255), 
                                (item_x - 3, item_y - 3, self.item_width + 6, self.item_height + 6), 
                                border_radius=8)
            
            # 物品背景
            pygame.draw.rect(screen, (245, 245, 245), item_rect, border_radius=8)
            pygame.draw.rect(screen, (200, 200, 200), item_rect, 2, border_radius=8)
            
            # 物品名称
            name_text = item_font.render(item['name'], True, BLACK)
            screen.blit(name_text, (item_x + 15, item_y + 8))
            
            # 物品价格
            price_text = item_font.render(f'价格: {item["price"]} 金币', True, RED)
            screen.blit(price_text, (item_x + 15, item_y + 32))
            
            # 显示玩家拥有数量
            crop_type = item['crop']
            count = player_inventory.get(crop_type, 0)
            count_text = item_font.render(f'拥有: {count}', True, GREEN)
            screen.blit(count_text, (item_x + self.item_width - 80, item_y + 18))
            
            # 购买按钮 - 放在每个物品的旁边
            buy_y = item_y + (self.item_height - self.button_height) // 2
            self._draw_buy_button(screen, self.buy_button_x, buy_y, i == self.selected_index)
        
        # 提示文字
        hint_font = get_chinese_font(16)
        hint = hint_font.render('使用 ↑↓/WS 选择，Enter 购买，ESC 关闭', True, GRAY)
        hint_rect = hint.get_rect(center=(self.x + self.width // 2, self.y + self.height - 20))
        screen.blit(hint, hint_rect)
    
    def _draw_close_button(self, screen):
        button_rect = pygame.Rect(self.close_button_x, self.close_button_y, 30, 30)
        pygame.draw.rect(screen, RED, button_rect, border_radius=5)
        pygame.draw.rect(screen, BLACK, button_rect, 2, border_radius=5)
        
        # X符号
        font = get_chinese_font_bold(20)
        x_text = font.render('X', True, WHITE)
        x_rect = x_text.get_rect(center=button_rect.center)
        screen.blit(x_text, x_rect)
    
    def _draw_buy_button(self, screen, x, y, is_selected):
        button_rect = pygame.Rect(x, y, self.button_width, self.button_height)
        
        color = GREEN if is_selected else GRAY
        pygame.draw.rect(screen, color, button_rect, border_radius=6)
        pygame.draw.rect(screen, BLACK, button_rect, 2, border_radius=6)
        
        font = get_chinese_font(16)
        text = font.render('购买', True, WHITE)
        text_rect = text.get_rect(center=button_rect.center)
        screen.blit(text, text_rect)
    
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
        close_rect = pygame.Rect(self.close_button_x, self.close_button_y, 30, 30)
        if close_rect.collidepoint(mouse_pos):
            self.toggle()
            return 'closed', gold
        
        # 检查点击选择物品或购买
        for i, item in enumerate(self.items):
            item_x = self.item_list_x
            item_y = self.item_list_y + i * self.item_spacing
            item_rect = pygame.Rect(item_x, item_y, self.item_width, self.item_height)
            
            # 购买按钮位置
            buy_y = item_y + (self.item_height - self.button_height) // 2
            buy_rect = pygame.Rect(self.buy_button_x, buy_y, self.button_width, self.button_height)
            
            # 点击购买按钮
            if buy_rect.collidepoint(mouse_pos):
                if gold >= item['price']:
                    gold -= item['price']
                    crop_type = item['crop']
                    player_inventory[crop_type] = player_inventory.get(crop_type, 0) + 5
                    self.selected_index = i
                    return 'bought', gold
            
            # 点击物品选择
            elif item_rect.collidepoint(mouse_pos):
                self.selected_index = i
                return 'selected', gold
        
        return None, gold
