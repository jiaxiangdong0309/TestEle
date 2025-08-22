import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'
import { resolve } from 'path'

export default defineConfig({
  plugins: [vue()],
  base: '/', // 改为绝对路径
  build: {
    outDir: 'dist',
    assetsDir: 'assets'
  },
  server: {
    port: 5173,
    host: '0.0.0.0', // 允许外部访问
    open: false,
    cors: true, // 启用CORS
    strictPort: true, // 严格端口模式
    hmr: {
      port: 5173
    }
  },
  resolve: {
    alias: {
      '@': resolve(__dirname, 'src')
    }
  },
  // 明确指定入口文件
  root: '.',
  publicDir: 'public'
})
