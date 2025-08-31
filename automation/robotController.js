const { exec } = require('child_process');
const path = require('path');

// Python 脚本路径
const PYTHON_SCRIPTS = {
  mouse: path.join(__dirname, 'mouse_control.py'),
  keyboard: path.join(__dirname, 'keyboard_control.py'),
  screen: path.join(__dirname, 'screen_control.py')
};

// 通用执行 Python 脚本的函数
function executePythonScript(scriptPath, args = []) {
  return new Promise((resolve, reject) => {
    const command = `python3 "${scriptPath}" ${args.join(' ')}`;

    exec(command, { cwd: __dirname }, (error, stdout, stderr) => {
      if (error) {
        reject(new Error(`执行失败: ${error.message}`));
        return;
      }

      if (stderr) {
        console.warn('Python 脚本警告:', stderr);
      }

      try {
        const result = JSON.parse(stdout.trim());
        if (result.success) {
          resolve(result);
        } else {
          reject(new Error(result.message));
        }
      } catch (parseError) {
        reject(new Error(`解析结果失败: ${parseError.message}`));
      }
    });
  });
}

// 移动鼠标到指定坐标
function moveMouseTo(x, y) {
  return executePythonScript(PYTHON_SCRIPTS.mouse, ['move', x, y]);
}

// 鼠标点击
function clickMouse(button = 'left') {
  return executePythonScript(PYTHON_SCRIPTS.mouse, ['click', button]);
}

// 鼠标滚动
function scrollMouse(clicks = 3, x = null, y = null) {
  const args = ['scroll', clicks];
  if (x !== null) args.push(x);
  if (y !== null) args.push(y);
  return executePythonScript(PYTHON_SCRIPTS.mouse, args);
}

// 键盘输入
function typeText(text) {
  return executePythonScript(PYTHON_SCRIPTS.keyboard, ['type', text]);
}

// 获取鼠标位置
function getMousePosition() {
  return executePythonScript(PYTHON_SCRIPTS.mouse, ['position']);
}

// 获取屏幕像素颜色
function getPixelColor(x, y) {
  return executePythonScript(PYTHON_SCRIPTS.screen, ['pixel', x, y]);
}

// 获取屏幕尺寸
function getScreenSize() {
  return executePythonScript(PYTHON_SCRIPTS.screen, ['size']);
}

// 截图
function takeScreenshot(region = null) {
  if (region) {
    const [x, y, width, height] = region;
    return executePythonScript(PYTHON_SCRIPTS.screen, ['screenshot', x, y, width, height]);
  } else {
    return executePythonScript(PYTHON_SCRIPTS.screen, ['screenshot']);
  }
}

// 按键
function pressKey(key) {
  return executePythonScript(PYTHON_SCRIPTS.keyboard, ['press', key]);
}

// 组合键
function hotkey(...keys) {
  return executePythonScript(PYTHON_SCRIPTS.keyboard, ['hotkey', ...keys]);
}

function systemPaste() {
  return new Promise((resolve, reject) => {
    exec(`osascript -e 'tell application "System Events" to keystroke "v" using command down'`, (error, stdout, stderr) => {
      if (error) {
        reject(new Error('AppleScript 粘贴失败: ' + error.message));
      } else {
        resolve('ok');
      }
    });
  });
}

// 模板匹配：在截图中查找按钮
function findTemplateInScreenshot(screenshotPath, templatePath, threshold = 0.8) {
  return executePythonScript(PYTHON_SCRIPTS.screen, ['find_template', screenshotPath, templatePath, threshold]);
}

function printResolution() {
  return executePythonScript(PYTHON_SCRIPTS.screen, ['print_resolution']);
}

function getScaleFactor() {
  return executePythonScript(PYTHON_SCRIPTS.screen, ['get_scale_factor']);
}

// 文字识别：在截图中查找指定文字
function findTextInScreenshot(screenshotPath, targetText, confidence = 60) {
  return executePythonScript(PYTHON_SCRIPTS.screen, ['find_text', screenshotPath, targetText, confidence]);
}

// 文字识别：获取截图中所有文字
function findAllTextInScreenshot(screenshotPath, confidence = 60) {
  return executePythonScript(PYTHON_SCRIPTS.screen, ['find_all_text', screenshotPath, confidence]);
}

// 文字识别：使用正则表达式查找文字
function findTextByRegex(screenshotPath, pattern, confidence = 60) {
  return executePythonScript(PYTHON_SCRIPTS.screen, ['find_text_by_regex', screenshotPath, pattern, confidence]);
}

module.exports = {
  moveMouseTo,
  clickMouse,
  scrollMouse,
  typeText,
  getMousePosition,
  getPixelColor,
  getScreenSize,
  takeScreenshot,
  pressKey,
  hotkey,
  systemPaste,
  findTemplateInScreenshot,
  printResolution,
  getScaleFactor,
  findTextInScreenshot,
  findAllTextInScreenshot,
  findTextByRegex,
};
