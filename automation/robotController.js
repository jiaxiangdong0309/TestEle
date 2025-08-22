// const robot = require('robotjs');

// 移动鼠标到指定坐标
function moveMouseTo(x, y) {
  // robot.moveMouse(x, y);
}

// 鼠标点击
function clickMouse(button = 'left') {
  // robot.mouseClick(button);
}

// 键盘输入
function typeText(text) {
  // robot.typeString(text);
}

// 获取鼠标位置
function getMousePosition() {
  // return robot.getMousePos();
  return { x: 0, y: 0 };
}

// 获取屏幕像素颜色
function getPixelColor(x, y) {
  // return robot.getPixelColor(x, y);
  return '000000';
}

module.exports = {
  moveMouseTo,
  clickMouse,
  typeText,
  getMousePosition,
  getPixelColor,
};
