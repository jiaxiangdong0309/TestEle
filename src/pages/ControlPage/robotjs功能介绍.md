# robotjs 功能介绍

## 一、简介

robotjs 是一个基于 Node.js 的桌面自动化库，支持跨平台（Windows、macOS、Linux），可用于模拟鼠标、键盘操作。适合自动化办公、自动化测试、游戏脚本等场景。

---

## 二、主要功能

1. **鼠标控制**
   - 移动鼠标到指定坐标
   - 鼠标点击、双击、拖拽
   - 获取当前鼠标位置
2. **键盘控制**
   - 输入字符串
   - 按下、松开任意键
   - 组合键操作
3. **屏幕操作**
   - 获取屏幕像素颜色
   - 截屏（获取屏幕像素数据）

---

## 三、常用 API 及用法

### 1. 移动鼠标到指定坐标
- 使用 `robot.moveMouse(x, y)`
```js
const robot = require('robotjs');
robot.moveMouse(500, 300); // 移动到屏幕坐标(500, 300)
```

### 2. 鼠标点击
- 使用 `robot.mouseClick([button], [double])`
```js
robot.mouseClick('left'); // 左键点击
robot.mouseClick('right'); // 右键点击
robot.mouseClick('left', true); // 左键双击
```

### 3. 键盘输入
- 使用 `robot.typeString(text)`
```js
robot.typeString('Hello, robotjs!');
```
- 按下/松开按键
```js
robot.keyTap('enter'); // 按下回车
robot.keyToggle('a', 'down'); // 按下A键
robot.keyToggle('a', 'up');   // 松开A键
```

### 4. 获取鼠标位置
```js
const pos = robot.getMousePos();
console.log(pos); // { x: ..., y: ... }
```

### 5. 获取屏幕像素颜色
```js
const color = robot.getPixelColor(100, 100);
console.log(color); // 16进制颜色字符串
```

---

## 四、适用场景

- 自动化办公、批量操作
- 自动化测试（UI自动化、回归测试等）
- 游戏脚本、挂机工具
- 远程控制、辅助工具开发

---

## 五、简单代码示例

```js
const robot = require('robotjs');

// 移动鼠标到(400, 400)
robot.moveMouse(400, 400);
// 左键点击
robot.mouseClick('left');
// 输入内容并回车
robot.typeString('robotjs demo');
robot.keyTap('enter');
// 获取鼠标位置
const pos = robot.getMousePos();
console.log(pos);
// 获取屏幕颜色
const color = robot.getPixelColor(400, 400);
console.log(color);
```

---

## 六、参考资料

- 官方文档：https://robotjs.io/
- GitHub 项目：https://github.com/octalmage/robotjs

如需更详细的 API 或集成方案，可参考官方文档或联系开发者。
