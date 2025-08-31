#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
文字识别测试脚本
测试OpenCV + Tesseract的文字识别功能
"""

import cv2
import numpy as np
import pytesseract
from PIL import Image
import json
import os

# 设置Tesseract路径 (macOS)
pytesseract.pytesseract.tesseract_cmd = '/opt/homebrew/bin/tesseract'

def test_text_recognition():
    """测试文字识别功能"""

    # 创建一个测试图片（包含文字）
    print("创建测试图片...")

    # 创建一个白色背景的图片
    img = np.ones((400, 600, 3), dtype=np.uint8) * 255

    # 添加一些文字
    cv2.putText(img, "Hello World", (50, 100), cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 0, 0), 3)
    cv2.putText(img, "OpenCV + Tesseract", (50, 200), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 0), 2)
    cv2.putText(img, "文字识别测试", (50, 300), cv2.FONT_HERSHEY_SIMPLEX, 1.5, (0, 0, 0), 2)
    cv2.putText(img, "12345", (50, 350), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 0, 0), 2)

    # 保存测试图片
    test_image_path = "test_text_image.png"
    cv2.imwrite(test_image_path, img)
    print("测试图片已保存: {}".format(test_image_path))

    # 测试1: 查找特定文字
    print("\n=== 测试1: 查找特定文字 ===")
    result = find_text_in_screenshot(test_image_path, "Hello")
    print(json.dumps(result, ensure_ascii=False, indent=2))

    # 测试2: 获取所有文字
    print("\n=== 测试2: 获取所有文字 ===")
    result = find_all_text_in_screenshot(test_image_path)
    print(json.dumps(result, ensure_ascii=False, indent=2))

    # 测试3: 使用正则表达式查找
    print("\n=== 测试3: 使用正则表达式查找 ===")
    result = find_text_by_regex(test_image_path, r"\d+")  # 查找数字
    print(json.dumps(result, ensure_ascii=False, indent=2))

    # 清理测试文件
    if os.path.exists(test_image_path):
        os.remove(test_image_path)
        print("\n测试文件已清理: {}".format(test_image_path))

def find_text_in_screenshot(screenshot_path, target_text, confidence=60):
    """在截图中查找指定文字，返回位置信息"""
    try:
        # 读取图片
        img = cv2.imread(screenshot_path)
        if img is None:
            return {"success": False, "message": "图片读取失败"}

        # 转换为PIL Image对象
        pil_image = Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))

        # 使用Tesseract进行OCR识别
        data = pytesseract.image_to_data(pil_image, output_type=pytesseract.Output.DICT)

        found_texts = []
        for i, text in enumerate(data['text']):
            if text.strip() and target_text.lower() in text.lower():
                # 获取文字位置和置信度
                x = data['left'][i]
                y = data['top'][i]
                w = data['width'][i]
                h = data['height'][i]
                conf = data['conf'][i]

                if conf > confidence:
                    found_texts.append({
                        "text": text,
                        "position": {"x": x, "y": y},
                        "size": {"width": w, "height": h},
                        "confidence": conf,
                        "center": {"x": x + w//2, "y": y + h//2}
                    })

        if not found_texts:
            return {"success": False, "message": f"未找到包含 '{target_text}' 的文字"}

        return {
            "success": True,
            "message": f"找到 {len(found_texts)} 个匹配文字",
            "matches": found_texts
        }

    except Exception as e:
        return {"success": False, "message": f"文字识别失败: {str(e)}"}

def find_all_text_in_screenshot(screenshot_path, confidence=60):
    """获取截图中所有文字及其位置"""
    try:
        # 读取图片
        img = cv2.imread(screenshot_path)
        if img is None:
            return {"success": False, "message": "图片读取失败"}

        # 转换为PIL Image对象
        pil_image = Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))

        # 使用Tesseract进行OCR识别
        data = pytesseract.image_to_data(pil_image, output_type=pytesseract.Output.DICT)

        all_texts = []
        for i, text in enumerate(data['text']):
            if text.strip() and data['conf'][i] > confidence:
                all_texts.append({
                    "text": text,
                    "position": {"x": data['left'][i], "y": data['top'][i]},
                    "size": {"width": data['width'][i], "height": data['height'][i]},
                    "confidence": data['conf'][i],
                    "center": {
                        "x": data['left'][i] + data['width'][i]//2,
                        "y": data['top'][i] + data['height'][i]//2
                    }
                })

        return {
            "success": True,
            "message": f"识别到 {len(all_texts)} 个文字",
            "texts": all_texts
        }

    except Exception as e:
        return {"success": False, "message": f"文字识别失败: {str(e)}"}

def find_text_by_regex(screenshot_path, pattern, confidence=60):
    """使用正则表达式查找文字"""
    try:
        import re

        # 获取所有文字
        result = find_all_text_in_screenshot(screenshot_path, confidence)
        if not result['success']:
            return result

        # 使用正则表达式匹配
        regex = re.compile(pattern, re.IGNORECASE)
        matched_texts = []

        for text_info in result['texts']:
            if regex.search(text_info['text']):
                matched_texts.append(text_info)

        if not matched_texts:
            return {"success": False, "message": f"未找到匹配正则表达式 '{pattern}' 的文字"}

        return {
            "success": True,
            "message": f"找到 {len(matched_texts)} 个匹配文字",
            "matches": matched_texts
        }

    except Exception as e:
        return {"success": False, "message": f"正则表达式匹配失败: {str(e)}"}

if __name__ == "__main__":
    test_text_recognition()
