const { app, BrowserWindow, Menu, ipcMain, Tray, nativeImage, screen, clipboard } = require('electron');
const path = require('path');
const robotController = require('../../automation/robotController');

// 开发模式启用自动重载
if (process.argv.includes('--dev')) {
  try {
    require('electron-reload')(__dirname, {
      awaitWriteFinish: { stabilityThreshold: 200, pollInterval: 100 },
      ignored: [/node_modules/, /dist/]
    });
    console.log('已启用 electron-reload');
  } catch (e) {
    console.log('electron-reload 未安装，跳过自动重载');
  }
}

// 保持对窗口对象的全局引用，如果不这样做的话，当JavaScript对象被
// 垃圾回收的时候，窗口会被自动地关闭
let mainWindow;
let tray = null;
let floatingBall = null;
let isFloatingBallVisible = false;

function createWindow() {
  // 创建浏览器窗口
  mainWindow = new BrowserWindow({
    width: 1200,
    height: 800,
    webPreferences: {
      nodeIntegration: false,
      contextIsolation: true,
      preload: path.join(__dirname, 'preload.js')
    },
    icon: path.join(__dirname, 'assets/icon.png'), // 应用图标
    show: false // 先隐藏窗口
  });

  // 加载应用的 index.html
  if (process.argv.includes('--dev')) {
    // 开发模式：加载Vite开发服务器
    console.log('🚀 开发模式：尝试加载Vite开发服务器 http://localhost:5173/');

    // 添加错误处理
    mainWindow.webContents.on('did-fail-load', (event, errorCode, errorDescription, validatedURL) => {
      console.error('❌ 页面加载失败:', {
        errorCode,
        errorDescription,
        validatedURL
      });

      // 如果加载失败，尝试重新加载
      setTimeout(() => {
        console.log('🔄 尝试重新加载页面...');
        mainWindow.loadURL('http://localhost:5173/');
      }, 2000);
    });

    // 添加加载成功处理
    mainWindow.webContents.on('did-finish-load', () => {
      console.log('✅ 页面加载成功');
    });

    mainWindow.loadURL('http://localhost:5173/');
  } else {
    // 生产模式：加载本地文件
    console.log('🏭 生产模式：加载本地文件 index.html');
    mainWindow.loadFile('index.html');
  }

  // 当窗口准备好显示时显示窗口
  mainWindow.once('ready-to-show', () => {
    console.log('🎯 窗口准备就绪，显示窗口');
    mainWindow.show();
  });

  // 当窗口被关闭时发出
  mainWindow.on('closed', () => {
    // 取消引用 window 对象，如果你的应用支持多窗口的话，
    // 通常会把多个 window 对象存放在一个数组里面，
    // 与此同时，你应该删除相应的元素。
    mainWindow = null;
  });

  // 在开发模式下打开开发者工具
  if (process.argv.includes('--dev')) {
    console.log('🔧 开发模式：打开开发者工具');
    mainWindow.webContents.openDevTools();
  }
}

// 当 Electron 完成初始化并准备创建浏览器窗口时调用此方法
app.whenReady().then(() => {
    createWindow();
    createTray();
    createFloatingBall();
});

// 当所有窗口都被关闭时退出应用
app.on('window-all-closed', () => {
  // 在 macOS 上，除非用户用 Cmd + Q 确定地退出，
  // 否则绝大部分应用及其菜单栏会保持激活。
  if (process.platform !== 'darwin') {
    app.quit();
  }
});

app.on('activate', () => {
  // 在macOS上，当单击dock图标并且没有其他窗口打开时，
  // 通常在应用程序中重新创建一个窗口。
  if (BrowserWindow.getAllWindows().length === 0) {
    createWindow();
  }
});

// 在这个文件中，你可以续写应用剩下主进程代码。
// 也可以拆分成几个文件，然后用 require 导入。

// IPC 通信示例
ipcMain.handle('get-app-version', () => {
  return app.getVersion();
});

ipcMain.handle('get-platform', () => {
  return process.platform;
});

ipcMain.handle('get-app-path', () => {
  return app.getAppPath();
});

// 创建应用菜单
function createMenu() {
  const template = [
    {
      label: '文件',
      submenu: [
        {
          label: '新建',
          accelerator: 'CmdOrCtrl+N',
          click: () => {
            console.log('新建文件');
          }
        },
        {
          label: '打开',
          accelerator: 'CmdOrCtrl+O',
          click: () => {
            console.log('打开文件');
          }
        },
        { type: 'separator' },
        {
          label: '退出',
          accelerator: process.platform === 'darwin' ? 'Cmd+Q' : 'Ctrl+Q',
          click: () => {
            app.quit();
          }
        }
      ]
    },
    {
      label: '编辑',
      submenu: [
        { role: 'undo', label: '撤销' },
        { role: 'redo', label: '重做' },
        { type: 'separator' },
        { role: 'cut', label: '剪切' },
        { role: 'copy', label: '复制' },
        { role: 'paste', label: '粘贴' }
      ]
    },
    {
      label: '视图',
      submenu: [
        { role: 'reload', label: '重新加载' },
        { role: 'forceReload', label: '强制重新加载' },
        { role: 'toggleDevTools', label: '切换开发者工具' },
        { type: 'separator' },
        { role: 'resetZoom', label: '实际大小' },
        { role: 'zoomIn', label: '放大' },
        { role: 'zoomOut', label: '缩小' },
        { type: 'separator' },
        { role: 'togglefullscreen', label: '切换全屏' }
      ]
    },
    {
      label: '帮助',
      submenu: [
        {
          label: '关于',
          click: () => {
            console.log('关于应用');
          }
        }
      ]
    }
  ];

  const menu = Menu.buildFromTemplate(template);
  Menu.setApplicationMenu(menu);
}

// 创建菜单
createMenu();

// 创建系统托盘
function createTray() {
    // 创建托盘图标
    const iconPath = path.join(__dirname, 'assets/icon.png');
    const icon = nativeImage.createFromPath(iconPath).resize({ width: 16, height: 16 });

    tray = new Tray(icon);
    tray.setToolTip('Test Electron App');

    // 创建托盘菜单
    const trayMenu = Menu.buildFromTemplate([
        {
            label: '显示主窗口',
            click: () => {
                if (mainWindow) {
                    mainWindow.show();
                    mainWindow.focus();
                }
            }
        },
        {
            label: '显示悬浮球',
            click: () => {
                toggleFloatingBall();
            }
        },
        { type: 'separator' },
        {
            label: '退出',
            click: () => {
                app.quit();
            }
        }
    ]);

    tray.setContextMenu(trayMenu);

    // 点击托盘图标显示主窗口
    tray.on('click', () => {
        if (mainWindow) {
            mainWindow.show();
            mainWindow.focus();
        }
    });
}

// 创建悬浮球
function createFloatingBall() {
    // 暂时禁用悬浮球功能，避免文件不存在错误
    console.log('悬浮球功能暂时禁用');
    return;

    /*
    floatingBall = new BrowserWindow({
        width: 100,
        height: 100,
        frame: false,
        transparent: true,
        alwaysOnTop: true,
        resizable: false,
        skipTaskbar: true,
        webPreferences: {
            nodeIntegration: false,
            contextIsolation: true,
            preload: path.join(__dirname, 'preload.js')
        }
    });

    // 加载悬浮球页面
    floatingBall.loadFile('floating-ball.html');

    // 等待页面渲染完成再显示，避免闪烁
    floatingBall.once('ready-to-show', () => {
        floatingBall.show();
        isFloatingBallVisible = true;
    });

    // 防止窗口被关闭
    floatingBall.on('close', (e) => {
        e.preventDefault();
        floatingBall.hide();
        isFloatingBallVisible = false;
    });
    */
}

// 切换悬浮球显示状态
function toggleFloatingBall() {
    if (isFloatingBallVisible) {
        floatingBall.hide();
        isFloatingBallVisible = false;
    } else {
        floatingBall.show();
        isFloatingBallVisible = true;
    }
}

// 显示悬浮球
function showFloatingBall() {
    if (floatingBall) {
        floatingBall.show();
        isFloatingBallVisible = true;
    }
}

// 隐藏悬浮球
function hideFloatingBall() {
    if (floatingBall) {
        floatingBall.hide();
        isFloatingBallVisible = false;
    }
}

// 添加新的IPC处理器
/*
ipcMain.handle('show-floating-ball', () => {
    showFloatingBall();
});

ipcMain.handle('hide-floating-ball', () => {
    hideFloatingBall();
});

ipcMain.handle('toggle-floating-ball', () => {
    toggleFloatingBall();
});

// 处理悬浮球位置更新
ipcMain.handle('update-floating-ball-position', (event, x, y) => {
    if (floatingBall) {
        floatingBall.setPosition(x, y);
    }
});
*/

// 处理RAG窗口打开
ipcMain.handle('open-rag-window', () => {
    const ragWindow = new BrowserWindow({
        width: 800,
        height: 600,
        title: 'RAG 智能助手',
        webPreferences: {
            nodeIntegration: false,
            contextIsolation: true,
            preload: path.join(__dirname, 'preload.js')
        }
    });

    // 加载RAG页面
    ragWindow.loadFile('rag-window.html');

    // 开发模式下打开开发者工具
    if (process.argv.includes('--dev')) {
        ragWindow.webContents.openDevTools();
    }
});

// 处理电脑操作窗口打开
ipcMain.handle('open-computer-control-window', () => {
    const controlWindow = new BrowserWindow({
        width: 900,
        height: 700,
        title: '电脑操作控制台',
        webPreferences: {
            nodeIntegration: false,
            contextIsolation: true,
            preload: path.join(__dirname, 'preload.js')
        }
    });

    // 加载控制台页面
    controlWindow.loadFile('computer-control.html');

    // 开发模式下打开开发者工具
    if (process.argv.includes('--dev')) {
        controlWindow.webContents.openDevTools();
    }
});

ipcMain.handle('robot-move-mouse', (event, x, y) => {
  robotController.moveMouseTo(x, y);
  return 'ok';
});
ipcMain.handle('robot-click-mouse', (event, button) => {
  robotController.clickMouse(button || 'left');
  return 'ok';
});
ipcMain.handle('robot-scroll-mouse', (event, clicks, x, y) => {
  return robotController.scrollMouse(clicks, x, y);
});
ipcMain.handle('robot-type-text', (event, text) => {
  robotController.typeText(text);
  return 'ok';
});
ipcMain.handle('robot-get-mouse-position', () => {
  return robotController.getMousePosition();
});
ipcMain.handle('robot-get-pixel-color', (event, x, y) => {
  return robotController.getPixelColor(x, y);
});
ipcMain.handle('robot-get-screen-size', () => {
  return robotController.getScreenSize();
});
ipcMain.handle('robot-take-screenshot', (event, region) => {
  return robotController.takeScreenshot(region);
});
ipcMain.handle('robot-press-key', (event, key) => {
  return robotController.pressKey(key);
});
ipcMain.handle('robot-hotkey', (event, keys) => {
  return robotController.hotkey(...keys);
});

ipcMain.handle('copy-text', (event, text) => {
  clipboard.writeText(text)
  return 'ok'
})

ipcMain.handle('system-paste', () => {
  return robotController.systemPaste();
});

ipcMain.handle('find-template-in-screenshot', (event, screenshotPath, templatePath, threshold) => {
  return robotController.findTemplateInScreenshot(screenshotPath, templatePath, threshold);
});

ipcMain.handle('print-resolution', () => {
  return robotController.printResolution();
});

ipcMain.handle('get-scale-factor', () => {
  return robotController.getScaleFactor();
});

// 文字识别相关IPC处理器
ipcMain.handle('find-text-in-screenshot', (event, screenshotPath, targetText, confidence) => {
  return robotController.findTextInScreenshot(screenshotPath, targetText, confidence);
});

ipcMain.handle('find-all-text-in-screenshot', (event, screenshotPath, confidence) => {
  return robotController.findAllTextInScreenshot(screenshotPath, confidence);
});

ipcMain.handle('find-text-by-regex', (event, screenshotPath, pattern, confidence) => {
  return robotController.findTextByRegex(screenshotPath, pattern, confidence);
});
