#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
屏幕控制脚本
通过 PyAutoGUI 实现屏幕相关操作
"""

import pyautogui
import sys
import json
import os
from datetime import datetime
import cv2
import numpy as np
import pytesseract
from PIL import Image

# 设置Tesseract路径 (macOS)
pytesseract.pytesseract.tesseract_cmd = '/opt/homebrew/bin/tesseract'

# 设置安全措施
pyautogui.FAILSAFE = True

def get_screen_size():
    """获取屏幕尺寸"""
    try:
        width, height = pyautogui.size()
        result = {
            "success": True,
            "message": f"屏幕尺寸: {width} x {height}",
            "size": {"width": width, "height": height}
        }
        return result
    except Exception as e:
        return {"success": False, "message": f"获取屏幕尺寸失败: {str(e)}"}

def get_pixel_color(x, y):
    """获取指定坐标的像素颜色"""
    try:
        color = pyautogui.pixel(x, y)
        hex_color = '#{:02x}{:02x}{:02x}'.format(color[0], color[1], color[2])
        result = {
            "success": True,
            "message": f"坐标 ({x}, {y}) 的颜色: RGB{color} = {hex_color}",
            "position": {"x": x, "y": y},
            "color": {"rgb": color, "hex": hex_color}
        }
        return result
    except Exception as e:
        return {"success": False, "message": f"获取像素颜色失败: {str(e)}"}

def take_screenshot(region=None):
    """截图"""
    try:
        # 创建截图目录
        screenshot_dir = "screenshots"
        if not os.path.exists(screenshot_dir):
            os.makedirs(screenshot_dir)

        # 生成文件名
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"screenshot_{timestamp}.png"
        filepath = os.path.join(screenshot_dir, filename)

        if region:
            # 区域截图
            x, y, width, height = region
            screenshot = pyautogui.screenshot(region=(x, y, width, height))
        else:
            # 全屏截图
            screenshot = pyautogui.screenshot()

        screenshot.save(filepath)

        result = {
            "success": True,
            "message": f"截图已保存: {filepath}",
            "filepath": filepath,
            "filename": filename,
            "region": region if region else "fullscreen"
        }
        return result
    except Exception as e:
        return {"success": False, "message": f"截图失败: {str(e)}"}

def find_template_in_screenshot(screenshot_path, template_path, threshold=0.8):
    """在截图中查找模板图片，返回左上角坐标和匹配度"""
    try:
        img = cv2.imread(screenshot_path)
        template = cv2.imread(template_path)
        if img is None or template is None:
            return {"success": False, "message": "图片读取失败"}
        result = cv2.matchTemplate(img, template, cv2.TM_CCOEFF_NORMED)
        min_val, max_val, min_loc, max_loc = cv2.minMaxLoc(result)
        if max_val < threshold:
            return {"success": False, "message": f"未找到匹配区域，最大匹配度: {max_val:.2f}"}
        h, w = template.shape[:2]
        return {
            "success": True,
            "message": f"找到模板，位置: {max_loc}, 匹配度: {max_val:.2f}",
            "position": {"x": max_loc[0], "y": max_loc[1]},
            "size": {"width": w, "height": h},
            "score": max_val
        }
    except Exception as e:
        return {"success": False, "message": f"模板匹配失败: {str(e)}"}

def find_text_in_screenshot(screenshot_path, target_text, confidence=60):
    """在截图中查找指定文字，返回位置信息"""
    try:
        # 读取图片
        img = cv2.imread(screenshot_path)
        if img is None:
            return {"success": False, "message": "图片读取失败"}

        # 转换为PIL Image对象
        pil_image = Image.fromarray(cv2.cvtColor(img, cv2.COLOR_BGR2RGB))

        # 使用Tesseract进行OCR识别，添加中文支持
        # 获取详细的文字信息，包括位置
        data = pytesseract.image_to_data(pil_image, lang='chi_sim+eng', output_type=pytesseract.Output.DICT)

        found_texts = []

        # 方法1: 直接查找完整文字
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

        # 方法2: 如果没找到完整文字，尝试查找连续的词组组合
        if not found_texts:
            # 根据目标文字动态确定要查找的字符
            if "文件传输助手" in target_text:
                target_chars = ["文", "件", "传", "输", "助", "手"]
            elif "贾向阳" in target_text:
                target_chars = ["贾", "向", "阳"]
            elif "贾向虎" in target_text:
                target_chars = ["贾", "向", "虎"]
            else:
                # 默认按字符分割
                target_chars = list(target_text)

            # 查找包含这些字符的词组
            char_groups = []
            for i, text in enumerate(data['text']):
                if text.strip():
                    char_count = sum(1 for char in target_chars if char in text)
                    if char_count >= 1:  # 至少包含1个目标字符
                        char_groups.append({
                            "text": text,
                            "position": {"x": data['left'][i], "y": data['top'][i]},
                            "size": {"width": data['width'][i], "height": data['height'][i]},
                            "confidence": data['conf'][i],
                            "center": {"x": data['left'][i] + data['width'][i]//2, "y": data['top'][i] + data['height'][i]//2},
                            "char_count": char_count
                        })

            # 按y坐标排序，找到连续的词组
            char_groups.sort(key=lambda x: x['position']['y'])

            # 查找连续的词组组合
            for i in range(len(char_groups)):
                # 检查是否有连续的词组
                current_group = char_groups[i]
                next_groups = []

                # 查找与当前词组在同一行或接近的后续词组
                for j in range(i + 1, len(char_groups)):
                    next_group = char_groups[j]
                    # 检查y坐标是否接近（同一行）
                    if abs(next_group['position']['y'] - current_group['position']['y']) <= 10:
                        next_groups.append(next_group)

                # 如果找到了多个词组，尝试组合
                if len(next_groups) >= 1:  # 至少需要2个词组（当前+下一个）
                    # 按x坐标排序
                    all_groups = [current_group] + next_groups
                    all_groups.sort(key=lambda x: x['position']['x'])

                    # 检查是否包含所有必要的字符
                    combined_text = ''.join([g['text'] for g in all_groups])
                    if all(char in combined_text for char in target_chars):
                        # 计算组合后的位置
                        first_group = all_groups[0]
                        last_group = all_groups[-1]

                        combined_x = first_group["position"]["x"]
                        combined_y = first_group["position"]["y"]
                        combined_w = (last_group["position"]["x"] + last_group["size"]["width"]) - first_group["position"]["x"]
                        combined_h = max([g["size"]["height"] for g in all_groups])

                        found_texts.append({
                            "text": target_text,
                            "position": {"x": combined_x, "y": combined_y},
                            "size": {"width": combined_w, "height": combined_h},
                            "confidence": min([g["confidence"] for g in all_groups]),
                            "center": {"x": combined_x + combined_w//2, "y": combined_y + combined_h//2},
                            "method": "grouped_phrases",
                            "phrases": [g["text"] for g in all_groups]
                        })
                        break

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

        # 使用Tesseract进行OCR识别，添加中文支持
        data = pytesseract.image_to_data(pil_image, lang='chi_sim+eng', output_type=pytesseract.Output.DICT)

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

def print_resolution():
    try:
        img = pyautogui.screenshot()
        img_size = img.size
        screen_size = pyautogui.size()
        result = get_screen_size()
        msg = f"pyautogui.screenshot().size: {img_size}, pyautogui.size(): {screen_size}, getScreenSize(): {result['size']}"
        return {"success": True, "message": msg}
    except Exception as e:
        return {"success": False, "message": f"分辨率打印失败: {str(e)}"}

def get_scale_factor():
    try:
        img = pyautogui.screenshot()
        img_size = img.size
        screen_size = pyautogui.size()
        scale = img_size[0] / screen_size.width
        return {"success": True, "scale": scale, "img_size": img_size, "screen_size": (screen_size.width, screen_size.height)}
    except Exception as e:
        return {"success": False, "message": f"获取缩放因子失败: {str(e)}"}

def main():
    """主函数"""
    if len(sys.argv) < 2:
        print(json.dumps({"success": False, "message": "缺少操作参数"}))
        return

    action = sys.argv[1]

    if action == "size":
        result = get_screen_size()
        print(json.dumps(result))

    elif action == "pixel":
        if len(sys.argv) < 4:
            print(json.dumps({"success": False, "message": "获取像素颜色需要 x, y 坐标参数"}))
            return
        x, y = int(sys.argv[2]), int(sys.argv[3])
        result = get_pixel_color(x, y)
        print(json.dumps(result))

    elif action == "screenshot":
        if len(sys.argv) >= 6:
            # 区域截图
            x, y, width, height = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
            result = take_screenshot((x, y, width, height))
        else:
            # 全屏截图
            result = take_screenshot()
        print(json.dumps(result))

    elif action == "find_template":
        if len(sys.argv) < 4:
            print(json.dumps({"success": False, "message": "需要截图路径和模板路径参数"}))
            return
        screenshot_path = sys.argv[2]
        template_path = sys.argv[3]
        threshold = float(sys.argv[4]) if len(sys.argv) > 4 else 0.8
        result = find_template_in_screenshot(screenshot_path, template_path, threshold)
        print(json.dumps(result))

    elif action == "find_text":
        if len(sys.argv) < 4:
            print(json.dumps({"success": False, "message": "需要截图路径和目标文字参数"}))
            return
        screenshot_path = sys.argv[2]
        target_text = sys.argv[3]
        confidence = int(sys.argv[4]) if len(sys.argv) > 4 else 60
        result = find_text_in_screenshot(screenshot_path, target_text, confidence)
        print(json.dumps(result))

    elif action == "find_all_text":
        if len(sys.argv) < 3:
            print(json.dumps({"success": False, "message": "需要截图路径参数"}))
            return
        screenshot_path = sys.argv[2]
        confidence = int(sys.argv[3]) if len(sys.argv) > 3 else 60
        result = find_all_text_in_screenshot(screenshot_path, confidence)
        print(json.dumps(result))

    elif action == "find_text_by_regex":
        if len(sys.argv) < 4:
            print(json.dumps({"success": False, "message": "需要截图路径、正则表达式和置信度参数"}))
            return
        screenshot_path = sys.argv[2]
        pattern = sys.argv[3]
        confidence = int(sys.argv[4]) if len(sys.argv) > 4 else 60
        result = find_text_by_regex(screenshot_path, pattern, confidence)
        print(json.dumps(result))

    elif action == "print_resolution":
        result = print_resolution()
        print(json.dumps(result))

    elif action == "get_scale_factor":
        result = get_scale_factor()
        print(json.dumps(result))

    else:
        print(json.dumps({"success": False, "message": f"未知操作: {action}"}))

if __name__ == "__main__":
    main()
