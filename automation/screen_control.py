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

    else:
        print(json.dumps({"success": False, "message": f"未知操作: {action}"}))

if __name__ == "__main__":
    main()
