const { contextBridge, ipcRenderer } = require('electron')

// 安全地暴露Electron API给渲染进程
contextBridge.exposeInMainWorld('electronAPI', {
  // 应用信息
  getAppVersion: () => ipcRenderer.invoke('get-app-version'),
  getPlatform: () => ipcRenderer.invoke('get-platform'),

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

  // robotjs 功能
  moveMouse: (x, y) => ipcRenderer.invoke('robot-move-mouse', x, y),
  clickMouse: (button) => ipcRenderer.invoke('robot-click-mouse', button),
  typeText: (text) => ipcRenderer.invoke('robot-type-text', text),
  getMousePosition: () => ipcRenderer.invoke('robot-get-mouse-position'),
  getPixelColor: (x, y) => ipcRenderer.invoke('robot-get-pixel-color', x, y),
})
