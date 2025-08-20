"""
图片转换工具 - 将图片转换为 GC9D01 LCD 可用的 RGB565 格式
作者: rapierzhang
版本: 0.0.1
日期: 2025-08-18

使用方法:
1. 安装依赖: pip install Pillow
2. 将要转换的图片放在同一目录下
3. 运行此脚本，输入图片文件名
4. 脚本会生成相应的 Python 文件，包含图片数据

支持的图片格式: PNG, JPG, JPEG, BMP, GIF 等
"""

from PIL import Image

import os


def rgb888_to_rgb565(r, g, b):
    """将 RGB888 转换为 RGB565 格式"""
    # RGB565: 5位红色 + 6位绿色 + 5位蓝色
    r = (r >> 3) & 0x1F  # 8位 -> 5位
    g = (g >> 2) & 0x3F  # 8位 -> 6位
    b = (b >> 3) & 0x1F  # 8位 -> 5位

    # 组合成16位数据 (大端序)
    rgb565 = (r << 11) | (g << 5) | b
    return rgb565


def convert_image_to_rgb565(image_path, target_width=160, target_height=160):
    """
    将图片转换为 RGB565 格式的字节数组

    参数:
        image_path: 图片文件路径
        target_width: 目标宽度 (默认160)
        target_height: 目标高度 (默认160)

    返回:
        (width, height, rgb565_data)
    """
    try:
        # 打开并调整图片大小
        img = Image.open(image_path)
        print(f"原始图片尺寸: {img.size}")

        # 转换为 RGB 模式 (去除透明通道)
        if img.mode != 'RGB':
            img = img.convert('RGB')

        # 调整大小
        img = img.resize((target_width, target_height), Image.Resampling.LANCZOS)
        print(f"调整后尺寸: {img.size}")

        # 获取像素数据
        pixels = list(img.getdata())

        # 转换为 RGB565 格式
        rgb565_data = []
        for r, g, b in pixels:
            rgb565 = rgb888_to_rgb565(r, g, b)
            # 分离高低字节 (大端序)
            rgb565_data.append((rgb565 >> 8) & 0xFF)  # 高字节
            rgb565_data.append(rgb565 & 0xFF)         # 低字节

        return target_width, target_height, bytes(rgb565_data)

    except Exception as e:
        print(f"转换图片时出错: {e}")
        return None, None, None


def save_as_python_file(filename, width, height, image_data):
    """将图片数据保存为 Python 文件"""
    output_filename = f"{os.path.splitext(filename)[0]}_data.py"

    with open(output_filename, 'w') as f:
        f.write(f'"""\n')
        f.write(f'图片数据文件 - 从 {filename} 转换而来\n')
        f.write(f'尺寸: {width} x {height}\n')
        f.write(f'格式: RGB565\n')
        f.write(f'生成时间: {__import__("datetime").datetime.now().strftime("%Y-%m-%d %H:%M:%S")}\n')
        f.write(f'"""\n\n')

        f.write(f'IMAGE_WIDTH = {width}\n')
        f.write(f'IMAGE_HEIGHT = {height}\n')
        f.write(f'IMAGE_SIZE = IMAGE_WIDTH * IMAGE_HEIGHT * 2\n\n')

        f.write('image_data = bytes([\n')

        # 每行写入16个字节
        for i in range(0, len(image_data), 16):
            line_data = image_data[i:i+16]
            hex_values = ','.join(f'0X{b:02X}' for b in line_data)
            f.write(f'{hex_values},\n')

        f.write('])\n')

    print(f"图片数据已保存到: {output_filename}")
    return output_filename


def main():
    """主函数"""
    print("GC9D01 LCD 图片转换工具")
    print("=" * 40)

    # 获取当前目录下的图片文件
    image_extensions = ('.png', '.jpg', '.jpeg', '.bmp', '.gif')
    image_files = [f for f in os.listdir('..') if f.lower().endswith(image_extensions)]

    if not image_files:
        print("当前目录下没有找到图片文件")
        print(f"支持的格式: {', '.join(image_extensions)}")
        return

    print("找到的图片文件:")
    for i, filename in enumerate(image_files, 1):
        print(f"{i}. {filename}")

    # 用户选择图片
    try:
        choice = input("\n请选择要转换的图片 (输入序号): ")
        index = int(choice) - 1

        if index < 0 or index >= len(image_files):
            print("无效的选择")
            return

        selected_file = image_files[index]

    except ValueError:
        print("请输入有效的数字")
        return

    # 获取目标尺寸
    try:
        width = input("请输入目标宽度 (默认160): ").strip()
        width = int(width) if width else 160

        height = input("请输入目标高度 (默认160): ").strip()
        height = int(height) if height else 160

        if width <= 0 or height <= 0 or width > 160 or height > 160:
            print("尺寸必须在 1-160 之间")
            return

    except ValueError:
        print("请输入有效的数字")
        return

    print(f"\n开始转换 {selected_file}...")
    print(f"目标尺寸: {width} x {height}")

    # 转换图片
    img_width, img_height, img_data = convert_image_to_rgb565(selected_file, width, height)

    if img_data is None:
        print("转换失败!")
        return

    # 保存为 Python 文件
    output_file = save_as_python_file(selected_file, img_width, img_height, img_data)

    print(f"\n转换完成!")
    print(f"数据大小: {len(img_data)} 字节")
    print(f"输出文件: {output_file}")

    print(f"\n使用方法:")
    print(f"1. 将 {output_file} 复制到您的 MicroPython 项目中")
    print(f"2. 在代码中导入: from {os.path.splitext(output_file)[0]} import image_data, IMAGE_WIDTH, IMAGE_HEIGHT")
    print(f"3. 显示图片: display.draw_image(x, y, IMAGE_WIDTH, IMAGE_HEIGHT, image_data)")


if __name__ == "__main__":
    main()
