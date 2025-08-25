#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
键盘控制脚本
通过 PyAutoGUI 实现键盘相关操作
"""

import pyautogui
import sys
import json
import time

# 设置安全措施
pyautogui.FAILSAFE = True

def type_text(text):
    """输入文字"""
    try:
        # 等待一下，让用户有时间切换到目标窗口
        time.sleep(0.5)
        pyautogui.typewrite(text, interval=0.05)
        result = {
            "success": True,
            "message": f"已输入文字: {text}",
            "text": text
        }
        return result
    except Exception as e:
        return {"success": False, "message": f"输入文字失败: {str(e)}"}

def press_key(key):
    """按指定按键"""
    try:
        pyautogui.press(key)
        result = {
            "success": True,
            "message": f"已按下按键: {key}",
            "key": key
        }
        return result
    except Exception as e:
        return {"success": False, "message": f"按键失败: {str(e)}"}

def hotkey(*keys):
    """组合键"""
    try:
        pyautogui.hotkey(*keys)
        result = {
            "success": True,
            "message": f"已执行组合键: {' + '.join(keys)}",
            "keys": list(keys)
        }
        return result
    except Exception as e:
        return {"success": False, "message": f"执行组合键失败: {str(e)}"}

def main():
    """主函数"""
    if len(sys.argv) < 2:
        print(json.dumps({"success": False, "message": "缺少操作参数"}))
        return

    action = sys.argv[1]

    if action == "type":
        if len(sys.argv) < 3:
            print(json.dumps({"success": False, "message": "输入文字需要文字参数"}))
            return
        # 合并所有参数为一个字符串，支持空格
        text = " ".join(sys.argv[2:])
        result = type_text(text)
        print(json.dumps(result))

    elif action == "press":
        if len(sys.argv) < 3:
            print(json.dumps({"success": False, "message": "按键需要按键参数"}))
            return
        key = sys.argv[2]
        result = press_key(key)
        print(json.dumps(result))

    elif action == "hotkey":
        if len(sys.argv) < 3:
            print(json.dumps({"success": False, "message": "组合键需要按键参数"}))
            return
        keys = sys.argv[2:]
        result = hotkey(*keys)
        print(json.dumps(result))

    else:
        print(json.dumps({"success": False, "message": f"未知操作: {action}"}))

if __name__ == "__main__":
    main()
