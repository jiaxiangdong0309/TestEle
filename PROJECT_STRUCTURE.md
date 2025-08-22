# 项目结构说明

## 📁 目录结构

```
testElectron/
├── 📁 src/                          # Vue源码目录
│   ├── 📁 components/               # 可复用组件
│   │   └── (空 - 待添加组件)
│   ├── 📁 views/                    # 页面组件
│   │   ├── Home.vue                 # 主页组件
│   │   ├── RagWindow.vue            # RAG页面组件
│   │   └── ComputerControl.vue      # 电脑控制页面组件
│   ├── 📁 utils/                    # 工具函数
│   │   └── electron.js              # Electron相关工具
│   ├── 📁 styles/                   # 样式文件
│   │   ├── global.css               # 全局样式
│   │   └── (空 - 待添加样式)
│   ├── 📁 types/                    # 类型定义
│   │   └── index.js                 # 类型常量
│   ├── 📁 constants/                # 应用常量
│   │   └── index.js                 # 常量定义
│   ├── App.vue                      # 应用主入口
│   ├── main.js                      # Vue应用入口
│   └── router.js                    # 路由配置
├── 📁 electron/                     # Electron主进程
│   ├── 📁 main/                     # 主进程文件
│   │   ├── main.js                  # 主进程入口
│   │   └── preload.js               # 预加载脚本
│   ├── 📁 ipc/                      # IPC通信处理
│   │   └── (空 - 待添加IPC处理器)
│   └── 📁 utils/                    # 主进程工具
│       └── (空 - 待添加工具)
├── 📁 public/                       # 静态资源
│   ├── index.html                   # 主页面
│   ├── rag.html                     # RAG页面
│   └── control.html                 # 控制页面
├── 📁 assets/                       # 资源文件
│   ├── 📁 images/                   # 图片资源
│   │   └── icon.png                 # 应用图标
│   └── 📁 icons/                    # 图标资源
│       └── (空 - 待添加图标)
├── 📁 node_modules/                 # 依赖包
├── 📄 package.json                  # 项目配置
├── 📄 package-lock.json             # 依赖锁定
├── 📄 vite.config.js                # Vite配置
├── 📄 postcss.config.js             # PostCSS配置
├── 📄 .gitignore                    # Git忽略文件
├── 📄 README.md                     # 项目说明
├── 📄 README-Vue.md                 # Vue重构说明
└── 📄 PROJECT_STRUCTURE.md          # 项目结构说明
```

## 🏗️ 架构设计

### 前端架构 (Vue 3)
- **组件化**: 使用Vue 3 Composition API
- **路由管理**: 单页面应用，条件渲染切换页面
- **状态管理**: 使用provide/inject进行主题管理
- **样式系统**: 模块化CSS，全局样式与组件样式分离

### 后端架构 (Electron)
- **主进程**: 窗口管理、系统集成
- **渲染进程**: Vue应用运行环境
- **IPC通信**: 安全的进程间通信
- **预加载脚本**: 安全的API暴露

## 🔧 技术栈

- **前端**: Vue 3 + Vite
- **后端**: Electron + Node.js
- **构建工具**: Vite
- **样式**: CSS3 + PostCSS
- **开发工具**: ESLint + Prettier (待配置)

## 📱 功能模块

### 1. 主页模块
- 功能选择导航
- 应用信息显示
- 主题切换

### 2. RAG模块
- RAG技术介绍
- 功能演示
- 问答交互

### 3. 电脑控制模块
- 控制功能说明
- 功能演示
- 操作界面

## 🚀 开发规范

### 文件命名
- 组件文件: PascalCase (如 `Home.vue`)
- 工具文件: camelCase (如 `electron.js`)
- 常量文件: camelCase (如 `index.js`)

### 目录命名
- 使用小写字母
- 单词间用连字符分隔
- 语义化命名

### 代码组织
- 每个功能模块独立目录
- 公共代码提取到utils
- 常量统一管理
- 类型定义集中化

## 🔄 开发流程

1. **开发环境**: `npm run dev`
2. **构建应用**: `npm run build`
3. **打包应用**: `npm run pack`
4. **发布应用**: `npm run dist`

## 📋 待完善功能

- [ ] 添加更多可复用组件
- [ ] 配置ESLint和Prettier
- [ ] 添加单元测试
- [ ] 完善错误处理
- [ ] 添加日志系统
- [ ] 国际化支持
- [ ] PWA功能

## 🎯 项目优势

1. **结构清晰**: 按功能模块划分，易于维护
2. **代码复用**: 工具函数和组件可复用
3. **类型安全**: 类型定义集中管理
4. **配置集中**: 常量统一配置
5. **扩展性强**: 模块化设计，易于扩展
6. **开发友好**: 热重载、类型提示等

---

**注意**: 这是一个重构后的项目，保持了原有功能的同时，提供了更好的代码组织和开发体验。
