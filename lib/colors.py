"""
颜色定义模块 - RGB565格式

包含常用颜色的RGB565格式定义
"""

def rgb565(r, g, b):
    """
    将RGB888格式转换为RGB565格式

    参数:
        r: 红色分量 (0-255)
        g: 绿色分量 (0-255)
        b: 蓝色分量 (0-255)

    返回:
        RGB565格式的颜色值
    """
    return ((r & 0xF8) << 8) | ((g & 0xFC) << 3) | (b >> 3)

# 基本颜色定义
BLACK   = 0x0000  # 黑色
WHITE   = 0xFFFF  # 白色
RED     = 0xF800  # 红色
GREEN   = 0x07E0  # 绿色
BLUE    = 0x001F  # 蓝色
YELLOW  = 0xFFE0  # 黄色
CYAN    = 0x07FF  # 青色
MAGENTA = 0xF81F  # 洋红色

# 扩展颜色定义
GRAY       = 0x8410  # 灰色
DARK_GRAY  = 0x4208  # 深灰色
LIGHT_GRAY = 0xC618  # 浅灰色

ORANGE     = 0xFC00  # 橙色
PINK       = 0xF81F  # 粉色
PURPLE     = 0x8010  # 紫色
BROWN      = 0xA145  # 棕色

DARK_RED   = 0x8000  # 深红色
DARK_GREEN = 0x0400  # 深绿色
DARK_BLUE  = 0x0010  # 深蓝色

LIGHT_RED   = 0xFC10  # 浅红色
LIGHT_GREEN = 0x87F0  # 浅绿色
LIGHT_BLUE  = 0x841F  # 浅蓝色

# 颜色表 - 便于程序中使用
COLORS = {
    'black': BLACK,
    'white': WHITE,
    'red': RED,
    'green': GREEN,
    'blue': BLUE,
    'yellow': YELLOW,
    'cyan': CYAN,
    'magenta': MAGENTA,
    'gray': GRAY,
    'dark_gray': DARK_GRAY,
    'light_gray': LIGHT_GRAY,
    'orange': ORANGE,
    'pink': PINK,
    'purple': PURPLE,
    'brown': BROWN,
    'dark_red': DARK_RED,
    'dark_green': DARK_GREEN,
    'dark_blue': DARK_BLUE,
    'light_red': LIGHT_RED,
    'light_green': LIGHT_GREEN,
    'light_blue': LIGHT_BLUE,
}

def get_color(name):
    """
    根据颜色名称获取颜色值

    参数:
        name: 颜色名称 (字符串)

    返回:
        RGB565格式的颜色值，如果颜色名称不存在则返回黑色
    """
    return COLORS.get(name.lower(), BLACK)
