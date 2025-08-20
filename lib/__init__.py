"""
GC9D01 驱动程序包 - MicroPython版本
作者: rapierzhang (rapierzhang@gmail.com)
版本: 0.0.1
日期: 2025-08-20

GC9D01圆形LCD显示器的完整驱动程序，适用于ESP32S3 MicroPython。

主要模块:
- gc9d01: 主驱动类
- colors: 颜色定义和转换
- fonts: 字体数据
- chinese: 中文字符支持

使用示例:
    from gc9d01 import GC9D01
    import colors
    import fonts

    # 初始化显示器...
"""

from lib.gc9d01 import GC9D01

__version__ = "0.0.1"
__author__ = "rapierzhang (rapierzhang@gmail.com)"
__all__ = ["GC9D01", "colors", "fonts", "chinese"]
