# -*- coding: utf-8 -*-
"""
牧场经营游戏 - 主程序
"""

import pygame
import sys
import os

# 添加当前目录到路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from config import (
    SCREEN_WIDTH, SCREEN_HEIGHT, FPS, STARTING_GOLD,
    STARTING_DATE, STARTING_SEASON, CROPS, WHITE, BLACK, YELLOW,
    get_chinese_font, get_chinese_font_bold
)
from player import Player
from farm import Farm
from shop import Shop
from ui import GameUI


class FarmGame:
    def __init__(self):
        # 初始化pygame
        pygame.init()
        
        # 设置编码
        os.environ['PYTHONIOENCODING'] = 'utf-8'
        
        # 创建窗口
        self.screen = pygame.display.set_mode((SCREEN_WIDTH, SCREEN_HEIGHT))
        pygame.display.set_caption('牧场经营游戏')
        
        # 时钟
        self.clock = pygame.time.Clock()
        
        # 游戏状态
        self.running = True
        self.game_state = 'playing'  # playing, shop
        
        # 游戏数据
        self.gold = STARTING_GOLD
        self.day = STARTING_DATE
        self.season = STARTING_SEASON
        
        # 创建游戏对象
        self.player = Player()
        self.farm = Farm()
        self.shop = Shop()
        self.ui = GameUI()
        
        # 消息系统
        self.messages = []
        self.message_timer = 0
        
        # 输入延迟（防止按键重复）
        self.input_delay = 0
        self.key_cooldown = {}
        
        # 鼠标位置
        self.mouse_pos = (0, 0)
    
    def add_message(self, text, color=WHITE):
        """添加游戏消息"""
        self.messages.append({'text': text, 'color': color, 'timer': 120})
        if len(self.messages) > 5:
            self.messages.pop(0)
    
    def handle_events(self):
        """处理事件"""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                self.running = False
            
            elif event.type == pygame.MOUSEMOTION:
                self.mouse_pos = event.pos
            
            elif event.type == pygame.MOUSEBUTTONDOWN:
                if event.button == 1:  # 左键
                    self.handle_mouse_click()
        
        # 处理键盘输入
        keys = pygame.key.get_pressed()
        
        # 减少冷却时间
        for key in list(self.key_cooldown.keys()):
            if self.key_cooldown[key] > 0:
                self.key_cooldown[key] -= 1
            else:
                del self.key_cooldown[key]
        
        # 商店界面处理
        if self.shop.visible:
            action, new_gold = self.shop.handle_input(keys, self.gold, self.player.inventory)
            if action == 'bought':
                self.gold = new_gold
                self.add_message('购买成功！', YELLOW)
            elif action == 'closed':
                self.game_state = 'playing'
        else:
            # 玩家移动
            self.player.update(keys, SCREEN_WIDTH, SCREEN_HEIGHT)
            
            # 游戏操作
            self.handle_game_input(keys)
    
    def handle_mouse_click(self):
        """处理鼠标点击"""
        if self.shop.visible:
            action, new_gold = self.shop.handle_click(self.mouse_pos, self.gold, self.player.inventory)
            if action == 'bought':
                self.gold = new_gold
                self.add_message('购买成功！', YELLOW)
            elif action == 'closed':
                self.game_state = 'playing'
        else:
            # 检查商店按钮
            if self.ui.is_shop_button_clicked(self.mouse_pos):
                self.shop.toggle()
                self.game_state = 'shop' if self.shop.visible else 'playing'
    
    def handle_game_input(self, keys):
        """处理游戏内输入"""
        # E键：开垦/种植/收获
        if keys[pygame.K_e]:
            if pygame.K_e not in self.key_cooldown:
                self.perform_interaction()
                self.key_cooldown[pygame.K_e] = 15
        
        # Q键：浇水
        if keys[pygame.K_q]:
            if pygame.K_q not in self.key_cooldown:
                self.perform_watering()
                self.key_cooldown[pygame.K_q] = 15
        
        # 数字键1-4：选择种子
        seed_keys = [pygame.K_1, pygame.K_2, pygame.K_3, pygame.K_4]
        crop_types = list(CROPS.keys())
        
        for i, key in enumerate(seed_keys):
            if keys[key] and i < len(crop_types):
                if key not in self.key_cooldown:
                    crop_type = crop_types[i]
                    if self.player.has_seed(crop_type):
                        self.player.select_seed(crop_type)
                        crop_name = CROPS[crop_type]['name']
                        self.add_message(f'已选择: {crop_name}种子', YELLOW)
                    else:
                        self.add_message('没有这种种子了！', (255, 100, 100))
                    self.key_cooldown[key] = 15
        
        # 0键：切换到浇水壶
        if keys[pygame.K_0]:
            if pygame.K_0 not in self.key_cooldown:
                self.player.selected_seed = None
                self.add_message('已切换到: 浇水壶', (0, 200, 255))
                self.key_cooldown[pygame.K_0] = 15
        
        # B键：打开商店
        if keys[pygame.K_b]:
            if pygame.K_b not in self.key_cooldown:
                self.shop.toggle()
                self.game_state = 'shop' if self.shop.visible else 'playing'
                self.key_cooldown[pygame.K_b] = 15
        
        # 空格键：推进一天
        if keys[pygame.K_SPACE]:
            if pygame.K_SPACE not in self.key_cooldown:
                self.advance_day()
                self.key_cooldown[pygame.K_SPACE] = 30
    
    def perform_interaction(self):
        """执行交互动作（开垦/种植/收获）"""
        # 获取玩家附近的地块
        nearby_tile = self.farm.get_tile_near_player(self.player.get_center())
        
        if not nearby_tile:
            # 也检查鼠标位置
            nearby_tile = self.farm.get_tile_at(self.mouse_pos)
        
        if nearby_tile:
            # 检查是否可以收获
            if nearby_tile.crop and nearby_tile.crop.is_mature:
                sell_price = nearby_tile.harvest()
                if sell_price > 0:
                    self.gold += sell_price
                    crop_name = nearby_tile.crop.get_name() if nearby_tile.crop else '作物'
                    self.add_message(f'收获成功！获得 {sell_price} 金币', YELLOW)
            
            # 检查是否可以种植
            elif nearby_tile.tilled and not nearby_tile.crop:
                if self.player.selected_seed:
                    if self.player.remove_seed(self.player.selected_seed):
                        nearby_tile.plant(self.player.selected_seed)
                        crop_name = CROPS[self.player.selected_seed]['name']
                        self.add_message(f'种植了 {crop_name}', YELLOW)
                        
                        # 检查是否还有种子
                        if not self.player.has_seed(self.player.selected_seed):
                            self.player.selected_seed = None
                            self.add_message('种子用完了，自动切换到浇水壶', (255, 200, 100))
                    else:
                        self.add_message('没有这种种子了！', (255, 100, 100))
            
            # 检查是否可以开垦
            elif not nearby_tile.tilled:
                if nearby_tile.till():
                    self.add_message('开垦成功！', YELLOW)
    
    def perform_watering(self):
        """执行浇水动作"""
        # 获取玩家附近的地块
        nearby_tile = self.farm.get_tile_near_player(self.player.get_center())
        
        if not nearby_tile:
            # 也检查鼠标位置
            nearby_tile = self.farm.get_tile_at(self.mouse_pos)
        
        if nearby_tile:
            if nearby_tile.tilled:
                if not nearby_tile.watered:
                    nearby_tile.water()
                    self.add_message('浇水成功！', (0, 200, 255))
                else:
                    self.add_message('这块地已经浇过水了', (200, 200, 200))
            else:
                self.add_message('这块地还没开垦', (200, 200, 200))
    
    def advance_day(self):
        """推进一天"""
        self.day += 1
        
        # 季节推进（每30天换季节）
        if self.day > 30:
            self.day = 1
            seasons = ['春季', '夏季', '秋季', '冬季']
            current_idx = seasons.index(self.season)
            self.season = seasons[(current_idx + 1) % 4]
            self.add_message(f'季节变换: {self.season}来了！', YELLOW)
        
        # 作物生长
        self.farm.next_day()
        
        self.add_message(f'第 {self.day} 天', YELLOW)
    
    def update(self):
        """更新游戏状态"""
        # 更新消息计时器
        for msg in self.messages[:]:
            msg['timer'] -= 1
            if msg['timer'] <= 0:
                self.messages.remove(msg)
    
    def draw(self):
        """绘制游戏画面"""
        self.screen.fill((0, 0, 0))
        
        # 绘制农场和玩家
        self.farm.draw(self.screen)
        self.player.draw(self.screen)
        
        # 绘制地块高亮和操作提示
        self.draw_tile_feedback()
        
        # 绘制UI
        self.ui.draw(self.screen, self.gold, self.day, self.season,
                     self.player.selected_seed, self.player.inventory)
        
        # 绘制商店
        self.shop.draw(self.screen, self.gold, self.player.inventory)
        
        # 绘制消息
        self.draw_messages()
        
        # 绘制鼠标位置调试（可选）
        # font = pygame.font.Font(None, 20)
        # debug_text = font.render(f'Mouse: {self.mouse_pos}', True, (255, 255, 255))
        # self.screen.blit(debug_text, (600, 500))
        
        pygame.display.flip()
    
    def draw_tile_feedback(self):
        """绘制地块反馈（高亮和操作提示）"""
        # 获取鼠标指向的地块
        hovered_tile = self.farm.get_tile_at(self.mouse_pos)
        
        # 如果没有，获取玩家附近的地块
        if not hovered_tile:
            hovered_tile = self.farm.get_tile_near_player(self.player.get_center())
        
        if hovered_tile:
            # 确定可用操作
            action = None
            
            if hovered_tile.crop and hovered_tile.crop.is_mature:
                action = 'harvest'
            elif hovered_tile.tilled and not hovered_tile.crop and self.player.selected_seed:
                action = 'plant'
            elif not hovered_tile.tilled:
                action = 'till'
            elif hovered_tile.tilled and not hovered_tile.watered:
                action = 'water'
            
            if action:
                self.ui.draw_tile_highlight(self.screen, hovered_tile.get_rect(), action)
    
    def draw_messages(self):
        """绘制游戏消息"""
        font = get_chinese_font(20)
        y_offset = 150
        
        for msg in self.messages:
            # 半透明背景
            text_surface = font.render(msg['text'], True, msg['color'])
            text_rect = text_surface.get_rect(center=(SCREEN_WIDTH // 2, y_offset))
            
            bg_rect = text_rect.inflate(20, 8)
            surface = pygame.Surface((bg_rect.width, bg_rect.height), pygame.SRCALPHA)
            pygame.draw.rect(surface, (0, 0, 0, 180), surface.get_rect(), border_radius=5)
            self.screen.blit(surface, (bg_rect.x, bg_rect.y))
            
            # 文字
            self.screen.blit(text_surface, text_rect)
            
            y_offset += 35
    
    def run(self):
        """运行游戏主循环"""
        self.add_message('欢迎来到牧场经营游戏！', YELLOW)
        self.add_message('使用 WASD 移动，E 交互，Q 浇水', (200, 200, 200))
        self.add_message('按 B 打开商店，空格推进一天', (200, 200, 200))
        
        while self.running:
            self.handle_events()
            self.update()
            self.draw()
            self.clock.tick(FPS)
        
        pygame.quit()
        sys.exit()


def main():
    """主函数"""
    game = FarmGame()
    game.run()


if __name__ == '__main__':
    main()
