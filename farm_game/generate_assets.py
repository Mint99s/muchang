# -*- coding: utf-8 -*-
"""
生成游戏素材图片
"""

from PIL import Image, ImageDraw, ImageFont
import os

# 确保目录存在
ASSETS_DIR = os.path.join(os.path.dirname(__file__), 'assets')
dirs = [
    os.path.join(ASSETS_DIR, 'characters'),
    os.path.join(ASSETS_DIR, 'crops'),
    os.path.join(ASSETS_DIR, 'items'),
    os.path.join(ASSETS_DIR, 'ui'),
    os.path.join(ASSETS_DIR, 'backgrounds')
]
for d in dirs:
    os.makedirs(d, exist_ok=True)

# 创建简单的字体
def get_font(size):
    try:
        # 尝试使用系统字体
        return ImageFont.truetype("msyh.ttc", size)
    except:
        try:
            return ImageFont.truetype("arial.ttf", size)
        except:
            return ImageFont.load_default()

# 1. 生成角色图片
def create_character():
    size = 64
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # 身体
    draw.rectangle([20, 25, 44, 50], fill=(139, 69, 19))  # 棕色衣服
    
    # 头
    draw.ellipse([22, 8, 42, 28], fill=(255, 220, 180))
    
    # 头发
    draw.rectangle([20, 6, 44, 14], fill=(101, 67, 33))
    
    # 眼睛
    draw.ellipse([28, 18, 32, 22], fill=(0, 0, 0))
    draw.ellipse([34, 18, 38, 22], fill=(0, 0, 0))
    
    # 嘴巴
    draw.arc([28, 22, 38, 26], 0, 180, fill=(0, 0, 0), width=1)
    
    # 帽子
    draw.rectangle([18, 2, 46, 8], fill=(34, 139, 34))
    draw.rectangle([26, 0, 38, 4], fill=(34, 139, 34))
    
    # 腿
    draw.rectangle([22, 50, 30, 60], fill=(70, 130, 180))
    draw.rectangle([34, 50, 42, 60], fill=(70, 130, 180))
    
    img.save(os.path.join(ASSETS_DIR, 'characters', 'player.png'))

# 2. 生成土地图片
def create_soil_tiles():
    size = 64
    
    # 未开垦的草地
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    # 草地纹理
    for i in range(size):
        for j in range(size):
            if (i + j) % 3 == 0:
                draw.point((i, j), fill=(76, 175, 80))
            else:
                draw.point((i, j), fill=(102, 187, 106))
    img.save(os.path.join(ASSETS_DIR, 'items', 'grass.png'))
    
    # 已开垦的土地（干燥）
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    # 土壤纹理
    for i in range(size):
        for j in range(size):
            if (i + j) % 4 == 0:
                draw.point((i, j), fill=(121, 85, 72))
            else:
                draw.point((i, j), fill=(161, 136, 127))
    img.save(os.path.join(ASSETS_DIR, 'items', 'soil_dry.png'))
    
    # 已开垦的土地（湿润）
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    # 湿润土壤纹理（颜色更深）
    for i in range(size):
        for j in range(size):
            if (i + j) % 4 == 0:
                draw.point((i, j), fill=(83, 56, 46))
            else:
                draw.point((i, j), fill=(110, 84, 74))
    # 添加水滴效果
    draw.ellipse([15, 15, 20, 20], fill=(100, 180, 255, 200))
    draw.ellipse([40, 30, 45, 35], fill=(100, 180, 255, 200))
    draw.ellipse([25, 45, 30, 50], fill=(100, 180, 255, 200))
    img.save(os.path.join(ASSETS_DIR, 'items', 'soil_wet.png'))

# 3. 生成作物图片
def create_crops():
    size = 64
    
    # 萝卜各生长阶段
    stages = ['seed', 'sprout', 'growing', 'mature']
    
    # 种子阶段
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    draw.ellipse([28, 48, 36, 54], fill=(101, 67, 33))
    img.save(os.path.join(ASSETS_DIR, 'crops', 'turnip_seed.png'))
    
    # 发芽阶段
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    # 茎
    draw.rectangle([30, 35, 34, 50], fill=(34, 139, 34))
    # 小叶子
    draw.ellipse([25, 30, 35, 40], fill=(76, 175, 80))
    draw.ellipse([30, 32, 40, 42], fill=(76, 175, 80))
    img.save(os.path.join(ASSETS_DIR, 'crops', 'turnip_sprout.png'))
    
    # 成长阶段
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    # 茎
    draw.rectangle([29, 25, 35, 50], fill=(34, 139, 34))
    # 叶子
    draw.polygon([(20, 35), (30, 20), (35, 30)], fill=(76, 175, 80))
    draw.polygon([(44, 35), (34, 20), (29, 30)], fill=(76, 175, 80))
    draw.polygon([(25, 45), (30, 30), (35, 45)], fill=(56, 142, 60))
    img.save(os.path.join(ASSETS_DIR, 'crops', 'turnip_growing.png'))
    
    # 成熟阶段
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    # 萝卜（地下部分显示为圆形）
    draw.ellipse([20, 38, 44, 58], fill=(255, 100, 100))
    # 茎
    draw.rectangle([30, 25, 34, 42], fill=(34, 139, 34))
    # 叶子
    draw.polygon([(15, 28), (30, 15), (35, 25)], fill=(76, 175, 80))
    draw.polygon([(49, 28), (34, 15), (29, 25)], fill=(76, 175, 80))
    img.save(os.path.join(ASSETS_DIR, 'crops', 'turnip_mature.png'))
    
    # 玉米各阶段
    # 种子阶段（复用萝卜种子）
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    draw.ellipse([28, 48, 36, 54], fill=(255, 215, 0))
    img.save(os.path.join(ASSETS_DIR, 'crops', 'corn_seed.png'))
    
    # 发芽阶段
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    draw.rectangle([30, 30, 34, 50], fill=(34, 139, 34))
    draw.ellipse([24, 28, 36, 38], fill=(102, 187, 106))
    draw.ellipse([30, 30, 42, 40], fill=(102, 187, 106))
    img.save(os.path.join(ASSETS_DIR, 'crops', 'corn_sprout.png'))
    
    # 成长阶段
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    # 茎
    draw.rectangle([28, 15, 36, 55], fill=(34, 139, 34))
    # 大叶子
    draw.ellipse([15, 20, 28, 35], fill=(76, 175, 80))
    draw.ellipse([36, 20, 49, 35], fill=(76, 175, 80))
    draw.ellipse([18, 40, 28, 50], fill=(56, 142, 60))
    draw.ellipse([36, 40, 46, 50], fill=(56, 142, 60))
    img.save(os.path.join(ASSETS_DIR, 'crops', 'corn_growing.png'))
    
    # 成熟阶段
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    # 茎
    draw.rectangle([28, 15, 36, 55], fill=(34, 139, 34))
    # 玉米棒子
    draw.ellipse([20, 25, 28, 50], fill=(255, 215, 0))
    draw.ellipse([36, 25, 44, 50], fill=(255, 215, 0))
    # 玉米须
    draw.line([24, 22, 24, 18], fill=(139, 69, 19), width=2)
    draw.line([40, 22, 40, 18], fill=(139, 69, 19), width=2)
    img.save(os.path.join(ASSETS_DIR, 'crops', 'corn_mature.png'))
    
    # 番茄 - 简化版本
    # 种子
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    draw.ellipse([28, 48, 36, 54], fill=(200, 150, 100))
    img.save(os.path.join(ASSETS_DIR, 'crops', 'tomato_seed.png'))
    
    # 发芽
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    draw.rectangle([30, 30, 34, 50], fill=(34, 139, 34))
    draw.ellipse([26, 26, 38, 38], fill=(102, 187, 106))
    img.save(os.path.join(ASSETS_DIR, 'crops', 'tomato_sprout.png'))
    
    # 成长
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    draw.rectangle([28, 20, 36, 55], fill=(34, 139, 34))
    draw.ellipse([18, 25, 28, 35], fill=(76, 175, 80))
    draw.ellipse([36, 25, 46, 35], fill=(76, 175, 80))
    draw.ellipse([18, 40, 28, 50], fill=(56, 142, 60))
    draw.ellipse([36, 40, 46, 50], fill=(56, 142, 60))
    img.save(os.path.join(ASSETS_DIR, 'crops', 'tomato_growing.png'))
    
    # 成熟
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    draw.rectangle([28, 20, 36, 55], fill=(34, 139, 34))
    # 番茄果实
    draw.ellipse([16, 28, 28, 40], fill=(255, 50, 50))
    draw.ellipse([36, 28, 48, 40], fill=(255, 50, 50))
    draw.ellipse([24, 42, 36, 54], fill=(255, 50, 50))
    img.save(os.path.join(ASSETS_DIR, 'crops', 'tomato_mature.png'))
    
    # 南瓜 - 简化版本
    # 种子
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    draw.ellipse([28, 48, 36, 54], fill=(230, 200, 150))
    img.save(os.path.join(ASSETS_DIR, 'crops', 'pumpkin_seed.png'))
    
    # 发芽
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    draw.rectangle([30, 28, 34, 50], fill=(34, 139, 34))
    draw.ellipse([24, 24, 40, 36], fill=(102, 187, 106))
    img.save(os.path.join(ASSETS_DIR, 'crops', 'pumpkin_sprout.png'))
    
    # 成长
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    draw.rectangle([28, 18, 36, 55], fill=(34, 139, 34))
    # 大叶子
    draw.polygon([(15, 25), (30, 15), (45, 25), (30, 35)], fill=(76, 175, 80))
    draw.polygon([(15, 40), (30, 30), (45, 40), (30, 50)], fill=(56, 142, 60))
    img.save(os.path.join(ASSETS_DIR, 'crops', 'pumpkin_growing.png'))
    
    # 成熟
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    # 大南瓜
    draw.ellipse([16, 30, 48, 58], fill=(255, 140, 0))
    # 南瓜纹理
    draw.line([22, 32, 22, 56], fill=(204, 102, 0), width=2)
    draw.line([32, 30, 32, 58], fill=(204, 102, 0), width=2)
    draw.line([42, 32, 42, 56], fill=(204, 102, 0), width=2)
    # 南瓜柄
    draw.rectangle([28, 22, 36, 32], fill=(34, 139, 34))
    img.save(os.path.join(ASSETS_DIR, 'crops', 'pumpkin_mature.png'))

# 4. 生成背景图片
def create_background():
    width, height = 800, 600
    img = Image.new('RGB', (width, height), (135, 206, 235))  # 蓝天背景
    draw = ImageDraw.Draw(img)
    
    # 天空渐变（上深下浅）
    for y in range(height // 3):
        color = (
            int(135 * (1 - y/(height//3)) + 144 * y/(height//3)),
            int(206 * (1 - y/(height//3)) + 238 * y/(height//3)),
            int(235 * (1 - y/(height//3)) + 144 * y/(height//3))
        )
        draw.line([(0, y), (width, y)], fill=color)
    
    # 云朵
    def draw_cloud(x, y, size):
        # 白色云朵
        color = (255, 255, 255)
        draw.ellipse([x, y, x + size, y + size//2], fill=color)
        draw.ellipse([x + size//2, y - size//4, x + size*3//2, y + size//4], fill=color)
        draw.ellipse([x + size, y, x + size*2, y + size//2], fill=color)
        draw.ellipse([x + size//2, y + size//4, x + size*3//2, y + size*3//4], fill=color)
    
    draw_cloud(100, 50, 60)
    draw_cloud(500, 80, 80)
    draw_cloud(300, 120, 50)
    
    # 草地（下半部分）
    for y in range(height // 3, height):
        # 绿色渐变
        green_ratio = (y - height//3) / (height * 2//3)
        color = (
            int(34 + green_ratio * 20),
            int(139 - green_ratio * 30),
            int(34)
        )
        draw.line([(0, y), (width, y)], fill=color)
    
    # 添加一些草地纹理细节
    for _ in range(200):
        x = int(__import__('random').random() * width)
        y = int(height // 3 + __import__('random').random() * (height * 2 // 3))
        length = int(__import__('random').random() * 10 + 5)
        draw.line([(x, y), (x, y - length)], fill=(20, 100, 20), width=1)
    
    img.save(os.path.join(ASSETS_DIR, 'backgrounds', 'farm_background.png'))

# 5. 生成UI元素
def create_ui_elements():
    # 金币图标
    img = Image.new('RGBA', (32, 32), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    draw.ellipse([4, 4, 28, 28], fill=(255, 215, 0))
    draw.ellipse([8, 8, 24, 24], fill=(255, 180, 0))
    draw.text((12, 8), "$", fill=(255, 255, 255), font=get_font(16))
    img.save(os.path.join(ASSETS_DIR, 'ui', 'coin.png'))
    
    # 浇水壶图标
    img = Image.new('RGBA', (32, 32), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    # 壶身
    draw.rectangle([8, 12, 24, 28], fill=(70, 130, 180))
    # 壶口
    draw.rectangle([6, 10, 26, 14], fill=(100, 160, 200))
    # 把手
    draw.arc([4, 10, 12, 26], 90, 270, fill=(70, 130, 180), width=3)
    # 喷嘴
    draw.rectangle([24, 16, 28, 20], fill=(70, 130, 180))
    # 水滴
    draw.ellipse([28, 18, 30, 20], fill=(100, 180, 255))
    img.save(os.path.join(ASSETS_DIR, 'ui', 'watering_can.png'))
    
    # 种子袋图标
    img = Image.new('RGBA', (32, 32), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    # 袋子
    draw.rectangle([6, 8, 26, 28], fill=(139, 69, 19))
    draw.rectangle([8, 10, 24, 26], fill=(160, 82, 45))
    # 封口
    draw.rectangle([6, 6, 26, 10], fill=(101, 67, 33))
    # 绳子
    draw.line([12, 6, 12, 12], fill=(200, 180, 150), width=2)
    draw.line([20, 6, 20, 12], fill=(200, 180, 150), width=2)
    img.save(os.path.join(ASSETS_DIR, 'ui', 'seed_bag.png'))
    
    # 商店图标
    img = Image.new('RGBA', (32, 32), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    # 建筑主体
    draw.rectangle([6, 14, 26, 28], fill=(200, 160, 100))
    # 屋顶
    draw.polygon([(4, 14), (16, 4), (28, 14)], fill=(139, 69, 19))
    # 门
    draw.rectangle([12, 18, 20, 28], fill=(101, 67, 33))
    draw.rectangle([14, 20, 18, 26], fill=(80, 50, 20))
    # 窗户
    draw.rectangle([8, 16, 11, 20], fill=(135, 206, 235))
    draw.rectangle([21, 16, 24, 20], fill=(135, 206, 235))
    img.save(os.path.join(ASSETS_DIR, 'ui', 'shop_icon.png'))
    
    # 日期图标（日历）
    img = Image.new('RGBA', (32, 32), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    # 日历背景
    draw.rectangle([4, 4, 28, 28], fill=(255, 255, 255))
    draw.rectangle([4, 4, 28, 12], fill=(255, 50, 50))
    # 挂孔
    draw.ellipse([14, 6, 18, 10], fill=(100, 100, 100))
    # 数字
    draw.text((12, 14), "1", fill=(0, 0, 0), font=get_font(14))
    img.save(os.path.join(ASSETS_DIR, 'ui', 'calendar.png'))

# 6. 生成商店背景
def create_shop_background():
    width, height = 800, 600
    img = Image.new('RGB', (width, height), (210, 180, 140))  # 木质色调
    draw = ImageDraw.Draw(img)
    
    # 木质纹理
    for y in range(height):
        for x in range(width):
            if (x // 40 + y // 40) % 2 == 0:
                shade = 0
            else:
                shade = 10
            draw.point((x, y), fill=(210 - shade, 180 - shade, 140 - shade))
    
    # 柜台
    draw.rectangle([50, 400, 750, 450], fill=(139, 69, 19))
    draw.rectangle([50, 400, 750, 410], fill=(160, 82, 45))
    
    # 货架
    for i in range(3):
        y = 100 + i * 100
        draw.rectangle([80, y, 720, y + 10], fill=(139, 69, 19))
        draw.rectangle([80, y + 10, 720, y + 15], fill=(160, 82, 45))
    
    # 窗户
    draw.rectangle([650, 50, 770, 200], fill=(135, 206, 235))
    draw.rectangle([645, 45, 775, 205], fill=(139, 69, 19), width=5)
    
    img.save(os.path.join(ASSETS_DIR, 'backgrounds', 'shop_background.png'))

# 运行所有生成函数
if __name__ == '__main__':
    print("正在生成游戏素材...")
    create_character()
    create_soil_tiles()
    create_crops()
    create_background()
    create_ui_elements()
    create_shop_background()
    print("游戏素材生成完成！")
