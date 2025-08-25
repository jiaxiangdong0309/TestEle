#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
PyAutoGUI 功能测试脚本
测试基本的鼠标键盘自动化功能
"""

import pyautogui
import time
import sys

# 设置安全措施：鼠标移动到屏幕左上角会停止程序
pyautogui.FAILSAFE = True

def test_mouse_move():
    """测试鼠标移动功能"""
    print("🧭 测试鼠标移动...")
    current_pos = pyautogui.position()
    print(f"当前鼠标位置: {current_pos}")

    # 移动鼠标到指定位置
    target_x, target_y = 500, 300
    pyautogui.moveTo(target_x, target_y, duration=1)
    print(f"已移动鼠标到 ({target_x}, {target_y})")

    # 获取移动后的位置
    new_pos = pyautogui.position()
    print(f"移动后位置: {new_pos}")

    # 返回原位置
    pyautogui.moveTo(current_pos.x, current_pos.y, duration=1)
    print("已返回原位置")
    return True

def test_mouse_click():
    """测试鼠标点击功能"""
    print("👆 测试鼠标点击...")
    current_pos = pyautogui.position()

    # 在当前位置点击
    pyautogui.click()
    print(f"已在位置 {current_pos} 执行左键点击")

    # 右键点击
    pyautogui.rightClick()
    print(f"已在位置 {current_pos} 执行右键点击")

    return True

def test_keyboard_input():
    """测试键盘输入功能"""
    print("⌨️ 测试键盘输入...")

    # 输入一些文字
    test_text = "Hello PyAutoGUI!"
    pyautogui.typewrite(test_text, interval=0.1)
    print(f"已输入文字: {test_text}")

    # 按回车键
    pyautogui.press('enter')
    print("已按回车键")

    return True

def test_screen_info():
    """测试屏幕信息获取"""
    print("🖥️ 测试屏幕信息...")

    # 获取屏幕尺寸
    screen_width, screen_height = pyautogui.size()
    print(f"屏幕尺寸: {screen_width} x {screen_height}")

    # 获取当前鼠标位置
    mouse_pos = pyautogui.position()
    print(f"当前鼠标位置: {mouse_pos}")

    return True

def main():
    """主函数"""
    print("🚀 PyAutoGUI 功能测试开始...")
    print("=" * 50)

    try:
        # 等待3秒，让用户准备
        print("⏰ 3秒后开始测试，请确保鼠标不在屏幕左上角...")
        for i in range(3, 0, -1):
            print(f"倒计时: {i}")
            time.sleep(1)

        print("\n开始测试...")

        # 执行各项测试
        test_screen_info()
        print()

        test_mouse_move()
        print()

        test_mouse_click()
        print()

        test_keyboard_input()
        print()

        print("✅ 所有测试完成！")

    except pyautogui.FailSafeException:
        print("❌ 安全机制触发：鼠标移动到屏幕左上角，测试停止")
    except Exception as e:
        print(f"❌ 测试过程中出现错误: {e}")
        return False

    return True

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)
