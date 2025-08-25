<template>
  <div class="home-page">
    <header class="header">
      <h1>🚀 Test Electron App</h1>
      <p>欢迎来到我的应用</p>
    </header>

    <main class="main-content">
      <section class="features-section">
        <h2>功能选择</h2>
        <div class="feature-buttons">
          <button @click="$emit('navigate', 'rag')" class="btn btn-primary">
            大石头
          </button>
          <button @click="$emit('navigate', 'control')" class="btn btn-secondary">
            PyAutoGUI
          </button>

        </div>
      </section>

      <!-- <section class="info-section">
        <h2>应用信息</h2>
        <div class="info-grid">
          <div class="info-item">
            <label>应用版本:</label>
            <span>{{ appVersion }}</span>
          </div>
          <div class="info-item">
            <label>操作系统:</label>
            <span>{{ platform }}</span>
          </div>
          <div class="info-item">
            <label>Node.js版本:</label>
            <span>{{ nodeVersion }}</span>
          </div>
          <div class="info-item">
            <label>Electron版本:</label>
            <span>{{ electronVersion }}</span>
          </div>
        </div>
      </section> -->

      <!-- <section class="theme-section">
        <h2>主题设置</h2>
        <button @click="$emit('toggle-theme')" class="btn btn-warning">
          🌙 切换主题
        </button>
      </section> -->
    </main>

    <footer class="footer">
      <p>&copy; 2024 Test Electron App. 使用 Electron + Vue 构建。</p>
    </footer>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'

export default {
  name: 'HomePage',
  emits: ['navigate', 'toggle-theme'],
  setup() {
    const appVersion = ref('加载中...')
    const platform = ref('加载中...')
    const nodeVersion = ref('加载中...')
    const electronVersion = ref('加载中...')

    // 初始化应用信息
    const initializeApp = async () => {
      try {
        if (window.electronAPI) {
          const version = await window.electronAPI.getAppVersion()
          const platformInfo = await window.electronAPI.getPlatform()

          appVersion.value = version
          platform.value = platformInfo
        } else {
          appVersion.value = '1.0.0'
          platform.value = 'Web'
        }

        nodeVersion.value = '通过Electron API获取'
        electronVersion.value = '通过Electron API获取'
      } catch (error) {
        console.error('初始化失败:', error)
        appVersion.value = '获取失败'
        platform.value = '获取失败'
      }
    }

    onMounted(() => {
      initializeApp()
    })

    return {
      appVersion,
      platform,
      nodeVersion,
      electronVersion
    }
  }
}
</script>

<style scoped>
.home-page {
  min-height: 100vh;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  padding: 20px;
}

.header {
  text-align: center;
  margin-bottom: 40px;
}

.header h1 {
  font-size: 3rem;
  margin-bottom: 10px;
  text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
}

.header p {
  font-size: 1.2rem;
  opacity: 0.9;
}

.main-content {
  max-width: 1200px;
  margin: 0 auto;
  background: white;
  border-radius: 20px;
  padding: 40px;
  box-shadow: 0 20px 40px rgba(0,0,0,0.1);
  margin-bottom: 30px;
}

section {
  margin-bottom: 40px;
  padding: 30px;
  border-radius: 15px;
  background: #f8f9fa;
  border-left: 5px solid #667eea;
}

section h2 {
  color: #667eea;
  margin-bottom: 20px;
  font-size: 1.8rem;
  display: flex;
  align-items: center;
  gap: 10px;
}

.feature-buttons {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 20px;
  margin-top: 20px;
}

.btn {
  padding: 20px 30px;
  border: none;
  border-radius: 15px;
  font-size: 1.2rem;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.3s ease;
  margin: 5px;
  display: inline-block;
  text-decoration: none;
  text-align: center;
  min-height: 80px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.btn:hover {
  transform: translateY(-3px);
  box-shadow: 0 10px 25px rgba(0,0,0,0.2);
}

.btn-primary {
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
}

.btn-secondary {
  background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
  color: white;
}

.btn-warning {
  background: linear-gradient(135deg, #43e97b 0%, #38f9d7 100%);
  color: white;
}

.info-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 20px;
}

.info-item {
  display: flex;
  justify-content: space-between;
  align-items: center;
  padding: 15px;
  background: white;
  border-radius: 10px;
  box-shadow: 0 2px 10px rgba(0,0,0,0.1);
}

.info-item label {
  font-weight: 600;
  color: #555;
}

.info-item span {
  background: #667eea;
  color: white;
  padding: 5px 12px;
  border-radius: 20px;
  font-size: 0.9rem;
}

.footer {
  text-align: center;
  color: white;
  opacity: 0.8;
  margin-top: 30px;
}

/* 响应式设计 */
@media (max-width: 768px) {
  .home-page {
    padding: 10px;
  }

  .header h1 {
    font-size: 2rem;
  }

  .main-content {
    padding: 0 10px;
  }

  .feature-buttons {
    grid-template-columns: 1fr;
  }

  .info-grid {
    grid-template-columns: 1fr;
  }
}

/* 动画效果 */
@keyframes fadeIn {
  from {
    opacity: 0;
    transform: translateY(20px);
  }
  to {
    opacity: 1;
    transform: translateY(0);
  }
}

section {
  animation: fadeIn 0.6s ease-out;
}

.btn {
  animation: fadeIn 0.8s ease-out;
}

/* 悬停效果 */
.info-item:hover {
  transform: translateY(-2px);
  box-shadow: 0 5px 20px rgba(0,0,0,0.15);
  transition: all 0.3s ease;
}
</style>
