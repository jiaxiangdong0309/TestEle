# Test Electron App

一个功能完整的Electron测试应用，展示了Electron的主要特性和最佳实践。

## 🚀 功能特性

- ✨ 现代化的UI设计，支持深色/浅色主题切换
- 📱 响应式布局，适配不同屏幕尺寸
- 🔧 完整的应用菜单和快捷键支持
- 📊 实时日志输出和状态监控
- 🎯 计数器功能演示
- 🔔 系统通知支持
- 📁 文件选择功能
- 💬 对话框交互
- ⌨️ 键盘快捷键支持

## 🛠️ 技术栈

- **Electron** - 跨平台桌面应用框架
- **HTML5** - 页面结构
- **CSS3** - 现代化样式和动画
- **Vanilla JavaScript** - 原生JavaScript，无框架依赖
- **Node.js** - 后端运行时环境

## 📦 安装和运行

### 前置要求

- Node.js (版本 14 或更高)
- npm 或 yarn

### 安装依赖

```bash
npm install
```

### 开发模式运行

```bash
npm run dev
```

### 生产模式运行

```bash
npm start
```

### 构建应用

```bash
# 打包应用
npm run pack

# 构建分发包
npm run dist
```

## 🎮 使用说明

### 基本操作

1. **应用信息查看** - 查看应用版本、操作系统等信息
2. **主题切换** - 点击"切换主题"按钮或使用 `Ctrl/Cmd + T`
3. **计数器操作** - 使用 +/- 按钮或 `Ctrl/Cmd + ↑/↓`
4. **日志查看** - 实时查看应用操作日志

### 快捷键

- `Ctrl/Cmd + T` - 切换主题
- `Ctrl/Cmd + ↑` - 计数器增加
- `Ctrl/Cmd + ↓` - 计数器减少
- `Ctrl/Cmd + R` - 重置计数器

### 功能演示

- **显示通知** - 测试系统通知功能
- **选择文件** - 演示文件选择对话框
- **显示对话框** - 测试用户输入交互
- **主题切换** - 在深色和浅色主题间切换

## 🏗️ 项目结构

```
testElectron/
├── main.js              # 主进程文件
├── index.html           # 主页面
├── styles.css           # 样式文件
├── renderer.js          # 渲染进程脚本
├── package.json         # 项目配置
└── README.md            # 项目说明
```

## 🔧 开发指南

### 主进程 (main.js)

- 应用生命周期管理
- 窗口创建和管理
- 菜单配置
- IPC 通信处理

### 渲染进程 (renderer.js)

- DOM 操作和事件处理
- 用户交互逻辑
- IPC 通信调用
- 应用状态管理

### 样式 (styles.css)

- 响应式设计
- 现代化UI组件
- 深色主题支持
- 动画效果

## 📱 跨平台支持

- ✅ macOS
- ✅ Windows
- ✅ Linux

## 🚀 部署和分发

### 使用 electron-builder

项目已配置 `electron-builder` 用于构建分发包：

```bash
# 构建 macOS 应用
npm run dist -- --mac

# 构建 Windows 应用
npm run dist -- --win

# 构建 Linux 应用
npm run dist -- --linux
```

### 自定义构建配置

在 `package.json` 的 `build` 部分可以自定义：

- 应用图标
- 应用名称和ID
- 构建输出目录
- 平台特定配置

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

## 📄 许可证

MIT License

## 🔗 相关链接

- [Electron 官方文档](https://www.electronjs.org/docs)
- [Electron Builder 文档](https://www.electron.build/)
- [Node.js 官网](https://nodejs.org/)

---

**注意**: 这是一个演示项目，展示了Electron的基本用法。在生产环境中使用时，请根据实际需求调整配置和功能。
