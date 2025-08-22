# nut.js 功能介绍

## 一、简介

nut.js 是一个基于 Node.js 的现代桌面自动化库，支持跨平台（Windows、macOS、Linux），可用于模拟鼠标、键盘操作、屏幕图像识别等。nut.js 适合自动化办公、自动化测试、游戏脚本、远程控制等多种场景。

---

## 二、主要功能

1. **鼠标控制**
   - 移动鼠标到指定坐标
   - 鼠标点击、双击、拖拽
   - 获取当前鼠标位置
2. **键盘控制**
   - 按下、松开任意键
   - 输入字符串、组合键
3. **屏幕操作**
   - 截屏、获取像素颜色
   - 图像识别（查找屏幕上的图片）
4. **插件扩展**
   - OCR 文字识别、窗口管理、多语言键盘等

---

## 三、常用 API 及用法

### 1. 移动鼠标到指定坐标
- 使用 `mouse.setPosition()` 函数
```js
const { mouse, Point } = require("@nut-tree/nut-js");
await mouse.setPosition(new Point(500, 300)); // 移动到屏幕坐标(500, 300)
```

### 2. 鼠标点击
- 使用 `mouse.click()`
```js
const { Button, mouse } = require("@nut-tree/nut-js");
await mouse.click(Button.LEFT); // 左键点击
```

### 3. 键盘输入
- 使用 `keyboard.type()`
```js
const { keyboard, Key } = require("@nut-tree/nut-js");
await keyboard.type("Hello, nut.js!");
await keyboard.pressKey(Key.Enter); // 按下回车
```

### 4. 图片识别
- nut.js 内置图像识别功能，底层依赖 [opencv4nodejs](https://github.com/justadudewhohacks/opencv4nodejs) 或 [scikit-image](https://scikit-image.org/)（具体依赖可配置）。
- 使用 `screen.find()` 查找屏幕上的图片：
```js
const { screen } = require("@nut-tree/nut-js");
const imagePath = "./assets/images/icon.png";
const region = await screen.find(imagePath); // 返回图片在屏幕上的区域
```

### 5. 获取屏幕像素颜色
```js
const { screen, Point } = require("@nut-tree/nut-js");
const color = await screen.colorAt(new Point(100, 100));
console.log(color); // 输出颜色值
```

---

## 四、插件生态

- **@nut-tree/plugin-imagefinder**：增强图像识别能力
- **@nut-tree/plugin-ocr**：OCR 文字识别
- **@nut-tree/plugin-window**：窗口管理
- **@nut-tree/plugin-keyboard-layout**：多语言键盘支持

插件可通过 npm 安装并在 nut.js 中注册使用。

---

## 五、适用场景

- 自动化办公、批量操作
- 自动化测试（UI自动化、回归测试等）
- 游戏脚本、挂机工具
- 远程控制、辅助工具开发
- 需要图像识别、屏幕分析的自动化场景

---

## 六、简单代码示例

```js
const { mouse, keyboard, screen, Button, Point, Key } = require("@nut-tree/nut-js");

(async () => {
  // 移动鼠标到(400, 400)
  await mouse.setPosition(new Point(400, 400));
  // 左键点击
  await mouse.click(Button.LEFT);
  // 输入内容并回车
  await keyboard.type("nut.js demo");
  await keyboard.pressKey(Key.Enter);
  // 查找图片
  const region = await screen.find("./assets/images/icon.png");
  console.log(region);
})();
```

---

## 七、参考资料

- 官方文档：https://nutjs.dev/
- GitHub 项目：https://github.com/nut-tree/nut.js
- 插件列表：https://nutjs.dev/plugins/

如需更详细的 API 或集成方案，可参考官方文档或联系开发者。
