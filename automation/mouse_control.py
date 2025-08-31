#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
鼠标控制脚本
通过 PyAutoGUI 实现鼠标相关操作
"""

import pyautogui
import sys
import json

# 设置安全措施
pyautogui.FAILSAFE = True

def move_mouse(x, y):
    """移动鼠标到指定坐标"""
    try:
        current_pos = pyautogui.position()
        pyautogui.moveTo(x, y, duration=0.5)
        result = {
            "success": True,
            "message": f"鼠标已从 ({current_pos.x}, {current_pos.y}) 移动到 ({x}, {y})",
            "from": {"x": current_pos.x, "y": current_pos.y},
            "to": {"x": x, "y": y}
        }
        return result
    except Exception as e:
        return {"success": False, "message": f"移动鼠标失败: {str(e)}"}

def click_mouse(button="left"):
    """在当前位置点击鼠标"""
    try:
        current_pos = pyautogui.position()
        if button == "left":
            pyautogui.click()
        elif button == "right":
            pyautogui.rightClick()
        elif button == "middle":
            pyautogui.middleClick()
        else:
            pyautogui.click()

        result = {
            "success": True,
            "message": f"已在位置 ({current_pos.x}, {current_pos.y}) 执行{button}键点击",
            "position": {"x": current_pos.x, "y": current_pos.y},
            "button": button
        }
        return result
    except Exception as e:
        return {"success": False, "message": f"点击鼠标失败: {str(e)}"}

def scroll_mouse(clicks=3, x=None, y=None):
    """模拟鼠标滚动"""
    try:
        current_pos = pyautogui.position()
        target_x = x if x is not None else current_pos.x
        target_y = y if y is not None else current_pos.y

        # 验证坐标是否在屏幕范围内
        screen_width, screen_height = pyautogui.size()
        if target_x < 0 or target_x >= screen_width or target_y < 0 or target_y >= screen_height:
            return {"success": False, "message": f"坐标 ({target_x}, {target_y}) 超出屏幕范围 ({screen_width}x{screen_height})"}

        # 执行滚动
        pyautogui.scroll(clicks, x=target_x, y=target_y)

        # 添加短暂延迟确保滚动完成
        pyautogui.sleep(0.1)

        result = {
            "success": True,
            "message": f"已在位置 ({target_x}, {target_y}) 执行鼠标滚动，滚动量: {clicks}",
            "position": {"x": target_x, "y": target_y},
            "clicks": clicks,
            "direction": "向下" if clicks > 0 else "向上",
            "screen_size": {"width": screen_width, "height": screen_height}
        }
        return result
    except Exception as e:
        return {"success": False, "message": f"鼠标滚动失败: {str(e)}"}

def get_mouse_position():
    """获取当前鼠标位置"""
    try:
        pos = pyautogui.position()
        result = {
            "success": True,
            "message": f"当前鼠标位置: ({pos.x}, {pos.y})",
            "position": {"x": pos.x, "y": pos.y}
        }
        return result
    except Exception as e:
        return {"success": False, "message": f"获取鼠标位置失败: {str(e)}"}

def main():
    """主函数"""
    if len(sys.argv) < 2:
        print(json.dumps({"success": False, "message": "缺少操作参数"}))
        return

    action = sys.argv[1]

    if action == "move":
        if len(sys.argv) < 4:
            print(json.dumps({"success": False, "message": "移动鼠标需要 x, y 坐标参数"}))
            return
        x, y = int(sys.argv[2]), int(sys.argv[3])
        result = move_mouse(x, y)
        print(json.dumps(result))

    elif action == "click":
        button = sys.argv[2] if len(sys.argv) > 2 else "left"
        result = click_mouse(button)
        print(json.dumps(result))

    elif action == "scroll":
        clicks = int(sys.argv[2]) if len(sys.argv) > 2 else 3
        x = int(sys.argv[3]) if len(sys.argv) > 3 else None
        y = int(sys.argv[4]) if len(sys.argv) > 4 else None
        result = scroll_mouse(clicks, x, y)
        print(json.dumps(result))

    elif action == "position":
        result = get_mouse_position()
        print(json.dumps(result))

    else:
        print(json.dumps({"success": False, "message": f"未知操作: {action}"}))

if __name__ == "__main__":
    main()
