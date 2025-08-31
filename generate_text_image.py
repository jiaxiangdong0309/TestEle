#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
生成文字图片的简单脚本
"""

import cv2
import numpy as np
from PIL import Image, ImageDraw, ImageFont

def generate_text_image(text, output_path="text_image.png", font_size=60, color=(0, 0, 0), bg_color=(255, 255, 255), padding=20):
    """生成包含指定文字的图片，自动计算尺寸"""

    # 先创建一个临时图片来测量文字尺寸
    temp_img = Image.new('RGB', (1, 1), bg_color)
    draw = ImageDraw.Draw(temp_img)

    try:
        # 尝试使用系统字体
        font = ImageFont.truetype("/System/Library/Fonts/PingFang.ttc", font_size)
    except:
        try:
            # 备选字体
            font = ImageFont.truetype("/System/Library/Fonts/STHeiti Light.ttc", font_size)
        except:
            # 如果都找不到，使用默认字体
            font = ImageFont.load_default()

    # 计算文字尺寸
    bbox = draw.textbbox((0, 0), text, font=font)
    text_width = bbox[2] - bbox[0]
    text_height = bbox[3] - bbox[1]

    # 计算图片尺寸（文字尺寸 + 内边距）
    img_width = text_width + padding * 2
    img_height = text_height + padding * 2

    print(f"文字尺寸: {text_width} x {text_height}")
    print(f"图片尺寸: {img_width} x {img_height}")

    # 创建合适尺寸的白色背景图片
    img = np.ones((img_height, img_width, 3), dtype=np.uint8) * 255

    # 转换为PIL Image对象（用于绘制中文）
    pil_img = Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))
    draw = ImageDraw.Draw(pil_img)

    # 计算文字位置（居中）
    x = (img_width - text_width) // 2
    y = (img_height - text_height) // 2

    # 绘制文字
    draw.text((x, y), text, font=font, fill=color)

    # 转换回OpenCV格式
    img = cv2.cvtColor(np.array(pil_img), cv2.COLOR_RGB2BGR)

    # 保存图片
    cv2.imwrite(output_path, img)
    print(f"文字图片已保存: {output_path}")

    return img

def generate_simple_text_image(text, output_path="simple_text.png", font_size=60, color=(0, 0, 0), padding=20):
    """使用OpenCV生成简单文字图片（仅支持英文），自动计算尺寸"""

    # 先计算文字尺寸
    font = cv2.FONT_HERSHEY_SIMPLEX
    font_scale = font_size / 30  # 根据字体大小调整scale
    thickness = max(1, font_size // 20)  # 根据字体大小调整粗细

    # 获取文字大小
    (text_width, text_height), baseline = cv2.getTextSize(text, font, font_scale, thickness)

    # 计算图片尺寸（文字尺寸 + 内边距）
    img_width = text_width + padding * 2
    img_height = text_height + padding * 2

    print(f"文字尺寸: {text_width} x {text_height}")
    print(f"图片尺寸: {img_width} x {img_height}")

    # 创建合适尺寸的白色背景图片
    img = np.ones((img_height, img_width, 3), dtype=np.uint8) * 255

    # 计算文字位置（居中）
    x = (img_width - text_width) // 2
    y = (img_height + text_height) // 2

    # 绘制文字
    cv2.putText(img, text, (x, y), font, font_scale, color, thickness)

    # 保存图片
    cv2.imwrite(output_path, img)
    print(f"简单文字图片已保存: {output_path}")

    return img

if __name__ == "__main__":
    # 生成"贾向阳"文字图片
    print("生成'贾向阳'文字图片...")
    generate_text_image("贾向阳", "贾向阳.png", font_size=60)

    # 生成英文文字图片
    print("生成英文文字图片...")
    generate_simple_text_image("Hello World", "hello_world.png", font_size=60)

    print("所有图片生成完成！")
