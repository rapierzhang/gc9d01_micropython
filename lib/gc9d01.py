"""
GC9D01 LCD 驱动程序 - MicroPython
作者: rapierzhang(rapierzhang@gmail.com)
版本: 0.0.1
日期: 2025-08-20

支持功能:
- 基本显示控制 (清屏、填充、像素点绘制)
- 几何图形绘制 (圆、线条、三角形、矩形)
- 文本显示 (ASCII字符、字符串)
- 图像显示
- 中文字符显示
"""

from machine import Pin, SPI
import time

# 默认配置
DEFAULT_WIDTH = 160
DEFAULT_HEIGHT = 160
DEFAULT_COLUMN_OFFSET = 0
DEFAULT_LINE_OFFSET = 0

class GC9D01:
    """GC9D01 圆形LCD显示器驱动类"""

    def __init__(self, spi, cs, dc, rst, bl=None,
                 width=DEFAULT_WIDTH,
                 height=DEFAULT_HEIGHT,
                 column_offset=DEFAULT_COLUMN_OFFSET,
                 line_offset=DEFAULT_LINE_OFFSET
                 ):
        """
        初始化GC9D01显示器

        参数:
            spi: SPI对象
            cs: 片选引脚
            dc: 数据/命令引脚
            rst: 复位引脚
            bl: 背光引脚 (可选)
            width: 屏幕宽度 (默认160)
            height: 屏幕高度 (默认160)
            column_offset: 列偏移 (默认0)
            line_offset: 行偏移 (默认0)
        """
        self.spi = spi
        self.cs = cs
        self.dc = dc
        self.rst = rst
        self.bl = bl
        self.width = width
        self.height = height
        self.column_offset = column_offset
        self.line_offset = line_offset

        # 初始化引脚
        self.cs.init(Pin.OUT, value=1)
        self.dc.init(Pin.OUT, value=0)
        self.rst.init(Pin.OUT, value=0)
        if self.bl:
            self.bl.init(Pin.OUT, value=1)

    def _send_command(self, cmd):
        """发送命令到LCD"""
        self.dc.value(0)  # 命令模式
        self.cs.value(0)
        self.spi.write(bytes([cmd]))
        self.cs.value(1)

    def _send_data(self, data):
        """发送数据到LCD"""
        self.dc.value(1)  # 数据模式
        self.cs.value(0)
        if isinstance(data, int):
            self.spi.write(bytes([data]))
        else:
            self.spi.write(data)
        self.cs.value(1)

    def init(self):
        """初始化LCD"""
        # 复位LCD
        self.rst.value(0)
        time.sleep_ms(10)
        self.rst.value(1)
        time.sleep_ms(120)

        # 初始化命令序列
        self._send_command(0xFE)
        self._send_command(0xEF)

        self._send_command(0x80)
        self._send_data(0xFF)

        self._send_command(0x81)
        self._send_data(0xFF)

        self._send_command(0x82)
        self._send_data(0xFF)

        self._send_command(0x83)
        self._send_data(0xFF)

        self._send_command(0x84)
        self._send_data(0xFF)

        self._send_command(0x85)
        self._send_data(0xFF)

        self._send_command(0x86)
        self._send_data(0xFF)

        self._send_command(0x87)
        self._send_data(0xFF)

        self._send_command(0x88)
        self._send_data(0xFF)

        self._send_command(0x89)
        self._send_data(0xFF)

        self._send_command(0x8A)
        self._send_data(0xFF)

        self._send_command(0x8B)
        self._send_data(0xFF)

        self._send_command(0x8C)
        self._send_data(0xFF)

        self._send_command(0x8D)
        self._send_data(0xFF)

        self._send_command(0x8E)
        self._send_data(0xFF)

        self._send_command(0x8F)
        self._send_data(0xFF)

        self._send_command(0x3A)
        self._send_data(0x05)

        self._send_command(0xEC)
        self._send_data(0x01)

        self._send_command(0x74)
        for data in [0x02, 0x0E, 0x00, 0x00, 0x00, 0x00, 0x00]:
            self._send_data(data)

        self._send_command(0x98)
        self._send_data(0x3E)

        self._send_command(0x99)
        self._send_data(0x3E)

        self._send_command(0xB5)
        self._send_data(0x0D)
        self._send_data(0x0D)

        self._send_command(0x60)
        for data in [0x38, 0x0F, 0x79, 0x67]:
            self._send_data(data)

        self._send_command(0x61)
        for data in [0x38, 0x11, 0x79, 0x67]:
            self._send_data(data)

        self._send_command(0x64)
        for data in [0x38, 0x17, 0x71, 0x5F, 0x79, 0x67]:
            self._send_data(data)

        self._send_command(0x65)
        for data in [0x38, 0x13, 0x71, 0x5B, 0x79, 0x67]:
            self._send_data(data)

        self._send_command(0x6A)
        self._send_data(0x00)
        self._send_data(0x00)

        self._send_command(0x6C)
        for data in [0x22, 0x02, 0x22, 0x02, 0x22, 0x22, 0x50]:
            self._send_data(data)

        self._send_command(0x6E)
        data_6e = [0x03, 0x03, 0x01, 0x01, 0x00, 0x00, 0x0F, 0x0F,
                   0x0D, 0x0D, 0x0B, 0x0B, 0x09, 0x09, 0x00, 0x00,
                   0x00, 0x00, 0x0A, 0x0A, 0x0C, 0x0C, 0x0E, 0x0E,
                   0x10, 0x10, 0x00, 0x00, 0x02, 0x02, 0x04, 0x04]
        for data in data_6e:
            self._send_data(data)

        self._send_command(0xBF)
        self._send_data(0x01)

        self._send_command(0xF9)
        self._send_data(0x40)

        self._send_command(0x9B)
        self._send_data(0x3B)

        self._send_command(0x93)
        for data in [0x33, 0x7F, 0x00]:
            self._send_data(data)

        self._send_command(0x7E)
        self._send_data(0x30)

        self._send_command(0x70)
        for data in [0x0D, 0x02, 0x08, 0x0D, 0x02, 0x08]:
            self._send_data(data)

        self._send_command(0x71)
        for data in [0x0D, 0x02, 0x08]:
            self._send_data(data)

        self._send_command(0x91)
        self._send_data(0x0E)
        self._send_data(0x09)

        self._send_command(0xC3)
        self._send_data(0x18)

        self._send_command(0xC4)
        self._send_data(0x18)

        self._send_command(0xC9)
        self._send_data(0x3C)

        self._send_command(0xF0)
        for data in [0x13, 0x15, 0x04, 0x05, 0x01, 0x38]:
            self._send_data(data)

        self._send_command(0xF2)
        for data in [0x13, 0x15, 0x04, 0x05, 0x01, 0x34]:
            self._send_data(data)

        self._send_command(0xF1)
        for data in [0x4B, 0xB8, 0x7B, 0x34, 0x35, 0xEF]:
            self._send_data(data)

        self._send_command(0xF3)
        for data in [0x47, 0xB4, 0x72, 0x34, 0x35, 0xDA]:
            self._send_data(data)

        self._send_command(0x36)
        self._send_data(0x00)

        self._send_command(0xB4)
        self._send_data(0x00)
        self._send_data(0x00)

        self._send_command(0x34)
        self._send_command(0x11)

        time.sleep_ms(120)
        self._send_command(0x29)  # 打开显示

    def set_addr(self, x_start, y_start, x_end, y_end):
        """设置显示区域"""
        x_start += self.column_offset
        y_start += self.line_offset
        x_end += self.column_offset
        y_end += self.line_offset

        # 列地址设置
        self._send_command(0x2A)
        self._send_data(x_start >> 8)
        self._send_data(x_start & 0xFF)
        self._send_data(x_end >> 8)
        self._send_data(x_end & 0xFF)

        # 行地址设置
        self._send_command(0x2B)
        self._send_data(y_start >> 8)
        self._send_data(y_start & 0xFF)
        self._send_data(y_end >> 8)
        self._send_data(y_end & 0xFF)

        # 内存写入
        self._send_command(0x2C)

    def draw_pixel(self, x, y, color):
        """绘制单个像素点"""
        if x >= self.width or y >= self.height or x < 0 or y < 0:
            return

        self.set_addr(x, y, x, y)
        self._send_data(color >> 8)
        self._send_data(color & 0xFF)

    def clear(self):
        """清屏 (填充黑色)"""
        self.fill(0x0000)

    def fill(self, color):
        """填充整个屏幕"""
        self.set_addr(0, 0, self.width - 1, self.height - 1)

        # 准备颜色数据
        color_high = color >> 8
        color_low = color & 0xFF

        # 逐行填充
        for _ in range(self.height):
            for _ in range(self.width):
                self._send_data(color_high)
                self._send_data(color_low)

    def fill_rect(self, x, y, width, height, color):
        """填充矩形区域"""
        if x >= self.width or y >= self.height:
            return

        # 边界检查
        if x + width > self.width:
            width = self.width - x
        if y + height > self.height:
            height = self.height - y

        self.set_addr(x, y, x + width - 1, y + height - 1)

        color_high = color >> 8
        color_low = color & 0xFF

        for _ in range(height):
            for _ in range(width):
                self._send_data(color_high)
                self._send_data(color_low)

    def draw_line(self, x0, y0, x1, y1, color):
        """绘制直线 (Bresenham算法)"""
        dx = abs(x1 - x0)
        dy = abs(y1 - y0)
        sx = 1 if x0 < x1 else -1
        sy = 1 if y0 < y1 else -1
        err = (dx if dx > dy else -dy) // 2

        while True:
            self.draw_pixel(x0, y0, color)
            if x0 == x1 and y0 == y1:
                break
            e2 = err
            if e2 > -dx:
                err -= dy
                x0 += sx
            if e2 < dy:
                err += dx
                y0 += sy

    def draw_circle(self, x0, y0, r, color):
        """绘制圆 (Bresenham圆算法)"""
        x = r
        y = 0
        err = 0

        while x >= y:
            self.draw_pixel(x0 + x, y0 + y, color)
            self.draw_pixel(x0 + y, y0 + x, color)
            self.draw_pixel(x0 - y, y0 + x, color)
            self.draw_pixel(x0 - x, y0 + y, color)
            self.draw_pixel(x0 - x, y0 - y, color)
            self.draw_pixel(x0 - y, y0 - x, color)
            self.draw_pixel(x0 + y, y0 - x, color)
            self.draw_pixel(x0 + x, y0 - y, color)

            if err <= 0:
                y += 1
                err += 2 * y + 1
            if err > 0:
                x -= 1
                err -= 2 * x + 1

    def draw_triangle(self, x0, y0, x1, y1, x2, y2, color):
        """绘制三角形"""
        self.draw_line(x0, y0, x1, y1, color)
        self.draw_line(x1, y1, x2, y2, color)
        self.draw_line(x2, y2, x0, y0, color)

    def draw_rect(self, x0, y0, width, height, color):
        """绘制矩形边框"""
        x1 = x0 + width - 1
        y1 = y0 + height - 1

        self.draw_line(x0, y0, x1, y0, color)  # 上边
        self.draw_line(x1, y0, x1, y1, color)  # 右边
        self.draw_line(x1, y1, x0, y1, color)  # 下边
        self.draw_line(x0, y1, x0, y0, color)  # 左边

    def putchar(self, x, y, char, font, color, bg_color=None):
        """
        显示单个字符

        参数:
            x, y: 字符位置
            char: 要显示的字符
            font: 字体数据 (字典格式: {'width': w, 'height': h, 'data': [...]})
            color: 前景色
            bg_color: 背景色 (None表示透明背景)
        """
        if ord(char) < 32 or ord(char) > 127:
            return

        char_index = ord(char) - 32
        font_width = font['width']
        font_height = font['height']
        char_data = font['data'][char_index]

        self.set_addr(x, y, x + font_width - 1, y + font_height - 1)

        bytes_per_row = (font_width + 7) // 8

        for row in range(font_height):
            for col in range(font_width):
                byte_index = row * bytes_per_row + col // 8
                bit_index = col % 8

                if byte_index < len(char_data):
                    pixel = (char_data[byte_index] >> bit_index) & 1
                    if pixel:
                        self._send_data(color >> 8)
                        self._send_data(color & 0xFF)
                    elif bg_color is not None:
                        self._send_data(bg_color >> 8)
                        self._send_data(bg_color & 0xFF)
                    else:
                        # 透明背景，跳过此像素
                        self._send_data(0x00)
                        self._send_data(0x00)

    def text(self, x, y, text, font, color, bg_color=None, char_spacing=1, line_spacing=1):
        """
        显示文本

        参数:
            x, y: 起始位置
            text: 要显示的文本
            font: 字体数据
            color: 前景色
            bg_color: 背景色
            char_spacing: 字符间距
            line_spacing: 行间距
        """
        current_x = x
        current_y = y
        font_width = font['width']
        font_height = font['height']

        for char in text:
            if char == '\n':
                current_x = x
                current_y += font_height + line_spacing
                if current_y + font_height > self.height:
                    current_y = 0
                continue

            # 自动换行
            if current_x + font_width + char_spacing > self.width:
                current_x = x
                current_y += font_height + line_spacing
                if current_y + font_height > self.height:
                    current_y = 0

            self.putchar(current_x, current_y, char, font, color, bg_color)
            current_x += font_width + char_spacing

    def draw_chinese(self, x, y, chinese_data, color):
        """
        显示16x16中文字符

        参数:
            x, y: 字符位置
            chinese_data: 32字节的字模数据
            color: 字符颜色
        """
        self.set_addr(x, y, x + 15, y + 15)

        for byte_data in chinese_data:
            for bit in range(8):
                if byte_data & (1 << bit):
                    self._send_data(color >> 8)
                    self._send_data(color & 0xFF)
                else:
                    self._send_data(0x00)
                    self._send_data(0x00)

    def draw_image(self, x, y, width, height, image_data):
        """
        显示图片

        参数:
            x, y: 图片位置
            width, height: 图片尺寸
            image_data: RGB565格式的图片数据
        """
        if x >= self.width or y >= self.height:
            return

        # 边界检查
        if x + width > self.width:
            width = self.width - x
        if y + height > self.height:
            height = self.height - y

        self.set_addr(x, y, x + width - 1, y + height - 1)

        # 发送图片数据
        if isinstance(image_data, (bytes, bytearray)):
            self._send_data(image_data)
        else:
            for pixel in image_data:
                self._send_data(pixel >> 8)
                self._send_data(pixel & 0xFF)

    def backlight(self, state):
        """控制背光"""
        if self.bl:
            self.bl.value(1 if state else 0)
