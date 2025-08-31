#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
调试文字识别脚本
"""

import cv2
import numpy as np
import pytesseract
from PIL import Image

# 设置Tesseract路径 (macOS)
pytesseract.pytesseract.tesseract_cmd = '/opt/homebrew/bin/tesseract'

def debug_text_recognition():
    """调试文字识别功能"""

    # 读取微信截图
    screenshot_path = "assets/images/微信截图.png"

    # 读取图片
    img = cv2.imread(screenshot_path)
    if img is None:
        print("图片读取失败")
        return

    # 转换为PIL Image对象
    pil_image = Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))

    # 使用Tesseract进行OCR识别，添加中文支持
    data = pytesseract.image_to_data(pil_image, lang='chi_sim+eng', output_type=pytesseract.Output.DICT)

    print(f"总共识别到 {len(data['text'])} 个文字")

    # 查找包含"文件"、"传输"、"助手"的文字
    target_chars = ["文", "件", "传", "输", "助", "手"]

    print("\n查找目标字符:")
    for char in target_chars:
        found = []
        for i, text in enumerate(data['text']):
            if text.strip() and char in text:
                found.append({
                    "text": text,
                    "x": data['left'][i],
                    "y": data['top'][i],
                    "conf": data['conf'][i]
                })

        if found:
            print(f"字符 '{char}' 在以下位置找到:")
            for item in found:
                print(f"  - 文字: '{item['text']}', 位置: ({item['x']}, {item['y']}), 置信度: {item['conf']}")
        else:
            print(f"字符 '{char}' 未找到")

    # 查找包含多个目标字符的文字
    print("\n查找包含多个目标字符的文字:")
    for i, text in enumerate(data['text']):
        if text.strip():
            char_count = sum(1 for char in target_chars if char in text)
            if char_count >= 2:  # 至少包含2个目标字符
                print(f"文字: '{text}', 位置: ({data['left'][i]}, {data['top'][i]}), 包含目标字符数: {char_count}")

    # 专门查找"贾"、"向"、"阳"等字符
    print("\n查找'贾'、'向'、'阳'等字符:")
    jia_chars = ["贾", "向", "阳", "虎"]
    for char in jia_chars:
        found = []
        for i, text in enumerate(data['text']):
            if text.strip() and char in text:
                found.append({
                    "text": text,
                    "x": data['left'][i],
                    "y": data['top'][i],
                    "conf": data['conf'][i]
                })

        if found:
            print(f"字符 '{char}' 在以下位置找到:")
            for item in found:
                print(f"  - 文字: '{item['text']}', 位置: ({item['x']}, {item['y']}), 置信度: {item['conf']}")
        else:
            print(f"字符 '{char}' 未找到")

    # 显示所有包含"贾"、"向"、"阳"、"虎"等字符的文字
    print("\n所有包含相关字符的文字:")
    for i, text in enumerate(data['text']):
        if text.strip():
            for char in jia_chars:
                if char in text:
                    print(f"文字: '{text}', 位置: ({data['left'][i]}, {data['top'][i]}), 置信度: {data['conf'][i]}")
                    break

if __name__ == "__main__":
    debug_text_recognition()
