# GC9D01 LCD 驱动程序 - MicroPython版本

这是一个用于ESP32和MicroPython的GC9D01圆形LCD显示器驱动程序。

## 作者
- 作者: rapierzhang (rapierzhang@gmail.com)
- 版本: 0.0.1
- 日期: 2025-08-20

## 特性

- ✅ 完整的GC9D01初始化序列
- ✅ 基本绘图功能 (像素、线条、圆形、矩形、三角形)
- ✅ 文本显示 (ASCII字符)
- ✅ 中文字符显示 (16x16字模)
- ✅ 图像显示支持
- ✅ 颜色管理 (RGB565格式)
- ✅ 多种字体支持
- ✅ 高性能SPI通信

## 硬件连接

| GC9D01引脚 | ESP32引脚 | 说明 |
|-----------|----------|------|
| VCC | 3.3V | 电源正极 |
| GND | GND | 电源负极 |
| SCL | GPIO18 | SPI时钟 |
| SDA | GPIO23 | SPI数据 |
| RST | GPIO4 | 复位 |
| DC | GPIO2 | 数据/命令选择 |
| CS | GPIO5 | 片选 |
| BLK | GPIO15 | 背光控制 |

## 安装

1. 将整个`lib`文件夹复制到您的ESP32 MicroPython项目\lib中
2. 确保您的ESP32已经安装了MicroPython固件

## 快速开始

```python
from machine import Pin, SPI
from lib.gc9d01 import GC9D01
import colors

# 初始化SPI
spi = SPI(2, baudrate=66000000, polarity=0, phase=0,
          sck=Pin(18), mosi=Pin(23))

# 创建显示器对象
display = GC9D01(spi, cs=Pin(5), dc=Pin(2), rst=Pin(4), bl=Pin(15))

# 初始化显示器
display.init()

# 清屏
display.clear()

# 填充颜色
display.fill(colors.BLUE)

# 绘制图形
display.draw_circle(120, 120, 50, colors.WHITE)
display.draw_rect(70, 70, 100, 100, colors.YELLOW)

# 显示文本
from fonts import FONT_6x12

display.text(10, 10, "Hello World!", FONT_6x12, colors.WHITE)
```

## 文件结构

```
.
├── image_converter
│├── eye.py             # 示例图片脚本
│└── image_converter.py # 转换图片脚本
├── lib
│├── __init__.py
│├── chinese.py   # 中文字库
│├── colors.py    # 颜色
│├── fonts.py     # 字体
│└── gc9d01.py    # GC9D01驱动
├── chinese_example.py  # 中文字符显示示例
├── example.py          # 示例程序
├── LICENSE
```

## API参考

### GC9D01类

#### 初始化
```python
display = GC9D01(spi, cs, dc, rst, bl=None, width=160, height=160)
```

#### 基本方法
- `init()` - 初始化显示器
- `clear()` - 清屏 (填充黑色)
- `fill(color)` - 填充整个屏幕
- `draw_pixel(x, y, color)` - 绘制像素点
- `set_addr(x_start, y_start, x_end, y_end)` - 设置绘制区域

#### 图形绘制
- `draw_line(x0, y0, x1, y1, color)` - 绘制直线
- `draw_circle(x0, y0, r, color)` - 绘制圆形
- `draw_rect(x0, y0, width, height, color)` - 绘制矩形
- `draw_triangle(x0, y0, x1, y1, x2, y2, color)` - 绘制三角形
- `fill_rect(x, y, width, height, color)` - 填充矩形

#### 文本显示
- `putchar(x, y, char, font, color, bg_color=None)` - 显示单个字符
- `text(x, y, text, font, color, bg_color=None, char_spacing=1, line_spacing=1)` - 显示文本

#### 中文支持
- `draw_chinese(x, y, chinese_data, color)` - 显示16x16中文字符

#### 图像显示
- `draw_image(x, y, width, height, image_data)` - 显示图像

#### 其他
- `backlight(state)` - 控制背光开关

### 颜色模块

#### 基本颜色常量
```python
import colors

colors.BLACK    # 黑色
colors.WHITE    # 白色
colors.RED      # 红色
colors.GREEN    # 绿色
colors.BLUE     # 蓝色
colors.YELLOW   # 黄色
colors.CYAN     # 青色
colors.MAGENTA  # 洋红色
```

#### 颜色转换
```python
# RGB888转RGB565
color = colors.rgb565(255, 128, 64)

# 根据名称获取颜色
color = colors.get_color('red')
```

### 字体模块

#### 可用字体
```python
import fonts

fonts.FONT_6x12  # 6x12字体
fonts.FONT_8x8   # 8x8字体 (简化版)
fonts.DEFAULT_FONT  # 默认字体

# 根据名称获取字体
font = fonts.get_font('6x12')
```

### 中文字符模块

#### 中文字符支持
```python
from chinese import get_chinese_char, get_available_chars

# 获取字符字模数据
char_data = get_chinese_char('你')

# 获取所有可用字符
chars = get_available_chars()

# 显示中文字符
if char_data:
    display.draw_chinese(x, y, char_data, colors.WHITE)
```

## 示例程序

### 运行完整示例
```python
exec(open('example.py').read())
```

## 性能优化建议

1. **SPI速度**: 建议使用66MHz的SPI时钟以获得最佳性能
2. **批量绘制**: 对于大量像素操作，使用`fill_rect`比逐个`draw_pixel`更快
3. **颜色缓存**: 预先计算并缓存常用颜色值
4. **字体选择**: 较小的字体渲染更快

## 故障排除

### 常见问题

1. **屏幕无显示**
   - 检查硬件连接
   - 确认电源供应 (3.3V)
   - 验证SPI引脚配置

2. **颜色显示异常**
   - 检查RGB565颜色格式
   - 验证SPI极性和相位设置

3. **文本显示乱码**
   - 确认字体数据格式
   - 检查字符编码

4. **中文字符无法显示**
   - 确认字符在字库中存在
   - 检查字模数据格式 (32字节)

5. **内存不足**
   - 请使用SPRAM的固件
   - 请使用N16R8的ESP32S3的板子
   - 
6. **初始化时重启**
   - SPI配置错误
   ```python
   spi = SPI(
         1, # 1，2，3都试试
         baudrate=66000000,
         polarity=0,
         phase=0,
         sck=Pin(SPI_SCK),
         mosi=Pin(SPI_MOSI)
     )
   ```

### 调试技巧

```python
# 启用调试信息
print(f"显示器尺寸: {display.width}x{display.height}")
print(f"SPI配置: {spi}")

# 测试基本功能
display.draw_pixel(0, 0, colors.WHITE)  # 左上角像素
display.draw_pixel(239, 239, colors.RED)  # 右下角像素
```

## 更新日志

### 版本 0.0.1 (2025-08-20)
- 初始版本发布
- 完整的GC9D01驱动支持
- 基本图形绘制功能
- ASCII字符显示
- 中文字符支持
- 示例程序

## 许可证

本项目采用MIT许可证，详见LICENSE文件。

## 贡献

欢迎提交问题报告和功能请求。如果您想贡献代码，请提交Pull Request。

