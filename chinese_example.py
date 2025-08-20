"""
中文字符显示示例
展示如何在GC9D01上显示中文字符
"""

from machine import Pin, SPI
from lib.gc9d01 import GC9D01
import colors
import fonts
from chinese import get_chinese_char, get_available_chars

# 初始化显示器
spi = SPI(1, baudrate=66000000, polarity=0, phase=0,
          sck=Pin(18), mosi=Pin(23))
display = GC9D01(spi, cs=Pin(5), dc=Pin(2), rst=Pin(4), bl=Pin(15))
display.init()

# 清屏
display.clear()

# 显示标题
display.text(60, 10, "Chinese Demo", fonts.FONT_6x12, colors.WHITE)

# 显示中文字符
chinese_text = ["你", "好", "世", "界"]
x, y = 50, 50

for i, char in enumerate(chinese_text):
    char_data = get_chinese_char(char)
    if char_data:
        # 每个中文字符16x16像素
        char_x = x + (i % 4) * 20
        char_y = y + (i // 4) * 20
        display.draw_chinese(char_x, char_y, char_data, colors.YELLOW)

# 显示更多中文字符
more_chars = ["显", "示", "屏", "测", "试", "程", "序"]
x, y = 30, 120

for i, char in enumerate(more_chars):
    char_data = get_chinese_char(char)
    if char_data:
        char_x = x + (i % 7) * 25
        char_y = y + (i // 7) * 25
        display.draw_chinese(char_x, char_y, char_data, colors.CYAN)

# 显示英文说明
display.text(10, 200, "GC9D01 Chinese Support", fonts.FONT_6x12, colors.GREEN)

print("中文字符显示示例运行完成")
print(f"可用的中文字符: {get_available_chars()}")
