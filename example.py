"""
硬件连接：
GC9D01引脚  ->  ESP32-S3引脚  ->  功能
1  GND     ->  GND          ->  地线
2  LEDK    ->  GPIO 20      ->  背光负极（PWM控制）
3  LEDA    ->  3.3V         ->  背光正极
4  VDD     ->  3.3V         ->  电源正极
5  GND     ->  GND          ->  地线
6  GND     ->  GND          ->  地线
7  D/C     ->  GPIO 2       ->  数据/命令选择
8  CS      ->  GPIO 5        ->  片选信号
9  SCL     ->  GPIO 18       ->  SPI时钟
10 SDA     ->  GPIO 11       ->  SPI数据
11 RESET   ->  GPIO 4       ->  复位信号
12 GND     ->  GND          ->  地线
"""

from machine import Pin, SPI
import time
from lib.gc9d01 import GC9D01
import colors
import fonts

# 配置引脚 (根据您的硬件连接修改)
SPI_SCK = 18  # SPI时钟引脚 SCL
SPI_MOSI = 11  # SPI数据引脚 SDA
CS_PIN = 5  # 片选引脚
DC_PIN = 2  # 数据/命令引脚
RST_PIN = 4  # 复位引脚
BL_PIN = None  # 背光引脚 (可选)


def init_display():
    try:
        """初始化显示器"""
        # 初始化SPI
        spi = SPI(
            1,
            baudrate=66000000,
            polarity=0,
            phase=0,
            sck=Pin(SPI_SCK),
            mosi=Pin(SPI_MOSI)
        )

        # 创建显示器对象
        display = GC9D01(
            spi,
            cs=Pin(CS_PIN),
            dc=Pin(DC_PIN),
            rst=Pin(RST_PIN),
            bl=Pin(BL_PIN) if BL_PIN else None
        )

        # 初始化显示器
        print("正在初始化GC9D01显示器...")
        display.init()
        print("显示器初始化完成!")

        return display
    except Exception as e:
        print(f"显示器初始化失败: {e}")
        raise RuntimeError("无法初始化显示器，请检查连接和配置。")


def basic_test(display):
    """基础功能测试"""
    print("开始基础功能测试...")

    # 清屏
    display.clear()
    time.sleep(1)

    # 填充不同颜色
    colors_list = [colors.RED, colors.GREEN, colors.BLUE, colors.YELLOW, colors.CYAN, colors.MAGENTA]
    for color in colors_list:
        print(f"填充颜色: {color}")
        display.fill(color)
        time.sleep(0.5)

    # 清屏为黑色
    display.clear()
    print("基础功能测试完成!")


def draw_shapes_test(display):
    """图形绘制测试"""
    print("开始图形绘制测试...")

    display.clear()

    # 绘制像素点
    for i in range(20):
        display.draw_pixel(i * 5, i * 3, colors.WHITE)

    # 绘制线条
    display.draw_line(0, 0, 239, 239, colors.RED)
    display.draw_line(0, 239, 239, 0, colors.GREEN)
    display.draw_line(120, 0, 120, 239, colors.BLUE)
    display.draw_line(0, 120, 239, 120, colors.YELLOW)

    time.sleep(2)

    # 绘制圆形
    display.clear()
    display.draw_circle(120, 120, 50, colors.RED)
    display.draw_circle(120, 120, 80, colors.GREEN)
    display.draw_circle(120, 120, 110, colors.BLUE)

    time.sleep(2)

    # 绘制矩形
    display.clear()
    display.draw_rect(50, 50, 140, 100, colors.CYAN)
    display.draw_rect(70, 70, 100, 60, colors.MAGENTA)
    display.draw_rect(90, 90, 60, 20, colors.YELLOW)

    time.sleep(2)

    # 绘制三角形
    display.clear()
    display.draw_triangle(120, 50, 80, 150, 160, 150, colors.WHITE)
    display.draw_triangle(60, 60, 100, 100, 20, 100, colors.RED)
    display.draw_triangle(140, 60, 180, 100, 220, 60, colors.GREEN)

    time.sleep(2)
    print("图形绘制测试完成!")


def text_test(display):
    """文本显示测试"""
    print("开始文本显示测试...")

    display.clear()

    # 显示不同颜色的文本
    display.text(10, 10, "Hello, World!", fonts.FONT_6x12, colors.WHITE)
    display.text(10, 30, "GC9D01 Display", fonts.FONT_6x12, colors.RED)
    display.text(10, 50, "MicroPython", fonts.FONT_6x12, colors.GREEN)
    display.text(10, 70, "ESP32 & LCD", fonts.FONT_6x12, colors.BLUE)

    # 显示数字和特殊字符
    display.text(10, 100, "0123456789", fonts.FONT_6x12, colors.YELLOW)
    display.text(10, 120, "!@#$%^&*()", fonts.FONT_6x12, colors.CYAN)
    display.text(10, 140, "[]{}\\|/<>?", fonts.FONT_6x12, colors.MAGENTA)

    # 显示带背景色的文本
    display.text(10, 170, "Background", fonts.FONT_6x12, colors.BLACK, colors.WHITE)
    display.text(10, 190, "Colored", fonts.FONT_6x12, colors.WHITE, colors.RED)

    time.sleep(3)
    print("文本显示测试完成!")


def color_test(display):
    """颜色测试"""
    print("开始颜色测试...")

    # 显示色彩渐变
    display.clear()

    # 红色渐变
    print("绘制红色渐变...")
    for x in range(160):
        color = colors.rgb565(x, 0, 0)
        display.draw_line(x, 0, x, 60, color)

    print("绘制绿色渐变...")
    # 绿色渐变
    for x in range(160):
        color = colors.rgb565(0, x, 0)
        display.draw_line(x, 60, x, 120, color)

    print("绘制蓝色渐变...")
    # 蓝色渐变
    for x in range(160):
        color = colors.rgb565(0, 0, x)
        display.draw_line(x, 120, x, 180, color)

    print("绘制彩虹渐变...")
    # 彩虹渐变
    for x in range(160):
        if x < 40:
            color = colors.rgb565(255, x * 6, 0)
        elif x < 80:
            color = colors.rgb565(255 - (x - 40) * 6, 255, 0)
        elif x < 120:
            color = colors.rgb565(0, 255, (x - 80) * 6)
        elif x < 160:
            color = colors.rgb565(0, 255 - (x - 120) * 6, 255)
        elif x < 200:
            color = colors.rgb565((x - 160) * 6, 0, 255)
        else:
            color = colors.rgb565(255, 0, 255 - (x - 200) * 6)

        display.draw_line(x, 180, x, 160, color)

    time.sleep(3)
    print("颜色测试完成!")


def fill_test(display):
    """填充测试"""
    print("开始填充测试...")

    # 分块填充不同颜色
    display.clear()

    block_colors = [
        colors.RED, colors.GREEN, colors.BLUE, colors.YELLOW,
        colors.CYAN, colors.MAGENTA, colors.WHITE, colors.GRAY
    ]

    block_width = 160 // 4
    block_height = 160 // 2

    for i, color in enumerate(block_colors):
        x = (i % 4) * block_width
        y = (i // 4) * block_height
        display.fill_rect(x, y, block_width, block_height, color)
        time.sleep(0.3)

    time.sleep(2)
    print("填充测试完成!")


def animation_test(display):
    """动画测试"""
    print("开始动画测试...")

    # 移动的圆
    display.clear()

    for frame in range(100):
        display.clear()

        # 计算圆的位置
        x = int(120 + 80 * (frame / 50.0 - 1))
        y = int(120 + 50 * ((frame / 25.0) % 2 - 1))
        print(f"绘制圆位置: ({x}, {y})")
        # 绘制移动的圆
        display.draw_circle(x % 160, y % 160, 20, colors.RED)

        print(f"绘制轨迹点, 当前帧: {frame}")
        # 绘制轨迹点
        for i in range(0, frame, 5):
            trail_x = int(120 + 80 * (i / 50.0 - 1))
            trail_y = int(120 + 50 * ((i / 25.0) % 2 - 1))
            display.draw_pixel(trail_x % 160, trail_y % 160, colors.BLUE)

        time.sleep(0.05)

    print("动画测试完成!")


def comprehensive_demo(display):
    """综合演示"""
    print("开始综合演示...")

    display.clear()

    # 绘制表盘样式
    center_x, center_y = 120, 120
    radius = 100

    print("绘制表盘...")
    # 绘制外圆
    display.draw_circle(center_x, center_y, radius, colors.WHITE)
    display.draw_circle(center_x, center_y, radius - 5, colors.WHITE)

    # 绘制时钟刻度
    import math
    for i in range(12):
        angle = i * 30 * math.pi / 180
        start_x = int(center_x + (radius - 15) * math.sin(angle))
        start_y = int(center_y - (radius - 15) * math.cos(angle))
        end_x = int(center_x + (radius - 5) * math.sin(angle))
        end_y = int(center_y - (radius - 5) * math.cos(angle))
        display.draw_line(start_x, start_y, end_x, end_y, colors.YELLOW)

    # 绘制指针 (示例时间 3:15)
    # 时针
    hour_angle = (3 + 15 / 60) * 30 * math.pi / 180
    hour_x = int(center_x + 40 * math.sin(hour_angle))
    hour_y = int(center_y - 40 * math.cos(hour_angle))
    display.draw_line(center_x, center_y, hour_x, hour_y, colors.RED)

    # 分针
    minute_angle = 15 * 6 * math.pi / 180
    minute_x = int(center_x + 70 * math.sin(minute_angle))
    minute_y = int(center_y - 70 * math.cos(minute_angle))
    display.draw_line(center_x, center_y, minute_x, minute_y, colors.GREEN)

    # 中心点
    display.fill_rect(center_x - 3, center_y - 3, 6, 6, colors.WHITE)

    # 显示时间文本
    display.text(center_x - 24, center_y + 130, "03:15", fonts.FONT_6x12, colors.CYAN)

    time.sleep(3)
    print("综合演示完成!")

def image_test(display):
    """图像显示测试"""
    print("开始图像显示测试...")
    from eye import image_data, IMAGE_WIDTH, IMAGE_HEIGHT

    # 显示预定义的图像数据
    print("正在显示图像...")
    # 计算居中显示的位置
    x = (160 - IMAGE_WIDTH) // 2
    y = (160 - IMAGE_HEIGHT) // 2

    # 显示图像
    display.draw_image(x, y, IMAGE_WIDTH, IMAGE_HEIGHT, image_data)

    time.sleep(3)
    print("图像显示测试完成!")

def main():
    """主函数"""
    print("GC9D01 LCD 显示器测试程序")
    print("=" * 40)

    try:
        # 初始化显示器
        display = init_display()

        # 运行各种测试
        basic_test(display)
        draw_shapes_test(display)
        text_test(display)
        color_test(display)
        fill_test(display)
        animation_test(display)
        comprehensive_demo(display)
        image_test(display)

        print("\n所有测试完成!")
        print("显示器将保持当前画面...")

    except Exception as e:
        print(f"错误: {e}")
        import sys
        sys.print_exception(e)


if __name__ == "__main__":
    main()
