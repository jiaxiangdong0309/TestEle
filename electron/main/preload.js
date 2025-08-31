const electron = require('electron')
const { contextBridge, ipcRenderer } = electron
const clipboard = electron.clipboard

// 安全地暴露Electron API给渲染进程
contextBridge.exposeInMainWorld('electronAPI', {
  // 应用信息
  getAppVersion: () => ipcRenderer.invoke('get-app-version'),
  getPlatform: () => ipcRenderer.invoke('get-platform'),
  getAppPath: () => ipcRenderer.invoke('get-app-path'),
  getScaleFactor: () => ipcRenderer.invoke('get-scale-factor'),

  // 悬浮球控制
  showFloatingBall: () => ipcRenderer.invoke('show-floating-ball'),
  hideFloatingBall: () => ipcRenderer.invoke('hide-floating-ball'),
  toggleFloatingBall: () => ipcRenderer.invoke('toggle-floating-ball'),
  updateFloatingBallPosition: (x, y) => ipcRenderer.invoke('update-floating-ball-position', x, y),

  // 窗口管理
  openRagWindow: () => ipcRenderer.invoke('open-rag-window'),
  openComputerControlWindow: () => ipcRenderer.invoke('open-computer-control-window'),

  // 系统通知
  showNotification: (title, body) => ipcRenderer.invoke('show-notification', title, body),

  // 文件操作
  openFile: () => ipcRenderer.invoke('open-file'),

  // 对话框
  showDialog: (message) => ipcRenderer.invoke('show-dialog', message),

  // PyAutoGUI 功能
  moveMouse: (x, y) => ipcRenderer.invoke('robot-move-mouse', x, y),
  clickMouse: (button) => ipcRenderer.invoke('robot-click-mouse', button),
  scrollMouse: (clicks, x, y) => ipcRenderer.invoke('robot-scroll-mouse', clicks, x, y),
  typeText: (text) => ipcRenderer.invoke('robot-type-text', text),
  getMousePosition: () => ipcRenderer.invoke('robot-get-mouse-position'),
  getPixelColor: (x, y) => ipcRenderer.invoke('robot-get-pixel-color', x, y),
  getScreenSize: () => ipcRenderer.invoke('robot-get-screen-size'),
  takeScreenshot: (region) => ipcRenderer.invoke('robot-take-screenshot', region),
  pressKey: (key) => ipcRenderer.invoke('robot-press-key', key),
  hotkey: (...keys) => ipcRenderer.invoke('robot-hotkey', keys),
  copyText: (text) => ipcRenderer.invoke('copy-text', text),
  systemPaste: () => ipcRenderer.invoke('system-paste'),
  findTemplateInScreenshot: (...args) => ipcRenderer.invoke('find-template-in-screenshot', ...args),
  printResolution: () => ipcRenderer.invoke('print-resolution'),

  // 文字识别功能
  findTextInScreenshot: (...args) => ipcRenderer.invoke('find-text-in-screenshot', ...args),
  findAllTextInScreenshot: (...args) => ipcRenderer.invoke('find-all-text-in-screenshot', ...args),
  findTextByRegex: (...args) => ipcRenderer.invoke('find-text-by-regex', ...args),
})
