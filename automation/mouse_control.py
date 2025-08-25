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

    elif action == "position":
        result = get_mouse_position()
        print(json.dumps(result))

    else:
        print(json.dumps({"success": False, "message": f"未知操作: {action}"}))

if __name__ == "__main__":
    main()
