# Test Electron App - Vue 重构版

这是一个使用 **Electron + Vue 3** 构建的桌面应用，从原来的纯HTML/JavaScript重构而来。

## 🚀 技术栈

- **Electron**: 跨平台桌面应用框架
- **Vue 3**: 渐进式JavaScript框架
- **Vite**: 现代化构建工具
- **Composition API**: Vue 3的响应式API

## 📁 项目结构

```
testElectron/
├── src/                    # Vue源码目录
│   ├── App.vue            # 主应用组件
│   └── main.js            # Vue入口文件
├── electron/               # Electron主进程
│   └── main.js            # 主进程文件
├── preload.js             # 预加载脚本
├── index.html              # 主页面
├── vite.config.js          # Vite配置
├── package.json            # 项目配置
└── styles.css              # 全局样式（保留）
```

## 🛠️ 开发环境

### 安装依赖
```bash
npm install
```

### 开发模式
```bash
npm run dev
```
这会同时启动：
- Vite开发服务器 (端口3000)
- Electron应用

### 构建应用
```bash
npm run build        # 构建Vue应用
npm run pack         # 打包Electron应用
npm run dist         # 构建分发包
```

## 🔧 主要功能

### 1. 应用信息显示
- 应用版本
- 操作系统信息
- Node.js版本
- Electron版本

### 2. 功能演示
- 系统通知
- 文件选择
- 对话框显示
- 主题切换
- 悬浮球控制

### 3. 计数器功能
- 增加/减少计数
- 重置计数器
- 键盘快捷键支持

### 4. 日志系统
- 实时日志显示
- 时间戳记录
- 日志清空功能

## 🔌 Vue组件特性

### 响应式数据
```javascript
const counter = ref(0)
const logs = ref(['应用已启动，欢迎使用！'])
const isDarkTheme = ref(false)
```

### 生命周期管理
```javascript
onMounted(() => {
  // 组件挂载后的初始化
})

onUnmounted(() => {
  // 组件卸载前的清理
})
```

### 事件处理
```javascript
const handleKeydown = (e) => {
  // 键盘事件处理
}

const toggleTheme = () => {
  isDarkTheme.value = !isDarkTheme.value
}
```

## 🔒 安全性改进

### 预加载脚本
- 使用 `contextBridge` 安全地暴露API
- 禁用 `nodeIntegration`
- 启用 `contextIsolation`

### IPC通信
```javascript
// 安全的API调用
const version = await window.electronAPI.getAppVersion()
const platformInfo = await window.electronAPI.getPlatform()
```

## 🎨 样式系统

### 组件化样式
- 使用 `scoped` 样式
- 响应式设计
- 深色主题支持
- 动画效果

### CSS特性
- CSS Grid布局
- Flexbox对齐
- 渐变背景
- 阴影效果
- 悬停动画

## 📱 响应式设计

- 移动端适配
- 弹性布局
- 触摸友好
- 自适应网格

## 🚀 性能优化

- Vite热重载
- 组件懒加载
- 事件监听器清理
- 内存泄漏防护

## 🔧 开发工具

### Vite开发服务器
- 快速热重载
- ES模块支持
- 源码映射
- 插件系统

### Electron开发
- 开发者工具
- 调试支持
- 错误监控
- 性能分析

## 📦 构建流程

1. **开发阶段**: Vite + Electron
2. **构建阶段**: Vite构建Vue应用
3. **打包阶段**: Electron Builder打包

## 🐛 故障排除

### 常见问题

1. **Vite服务器未启动**
   ```bash
   npm run dev
   ```

2. **Electron应用无法加载**
   - 检查预加载脚本路径
   - 验证IPC处理器

3. **样式未加载**
   - 确认CSS文件路径
   - 检查Vite配置

## 🔮 未来扩展

- Vue Router集成
- Pinia状态管理
- TypeScript支持
- 单元测试
- E2E测试
- 国际化支持
- PWA功能

## 📄 许可证

MIT License

## 🤝 贡献

欢迎提交Issue和Pull Request！

---

**注意**: 这是一个重构项目，保持了原有的所有功能，同时提供了更好的开发体验和代码组织。
