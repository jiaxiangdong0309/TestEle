<template>
  <div class="container" :class="{ 'dark-theme': isDarkTheme }">
    <!-- 根据当前页面显示对应组件 -->
    <HomePage
      v-if="currentPage === 'home'"
      @navigate="showPage"
      @toggle-theme="toggleTheme"
    />

    <RagPage
      v-else-if="currentPage === 'rag'"
      @navigate="showPage"
    />

    <ControlPage
      v-else-if="currentPage === 'control'"
      @navigate="showPage"
    />
  </div>
</template>

<script>
import { ref } from 'vue'
import HomePage from './pages/Home/Home.vue'
import RagPage from './pages/RagPage/RagPage.vue'
import ControlPage from './pages/ControlPage/ControlPage.vue'

export default {
  name: 'App',
  components: {
    HomePage,
    RagPage,
    ControlPage
  },
  setup() {
    // 响应式数据
    const currentPage = ref('home')
    const isDarkTheme = ref(false)

    // 页面切换
    const showPage = (page) => {
      console.log('🔄 切换到页面:', page)
      currentPage.value = page
    }

    // 切换主题
    const toggleTheme = () => {
      console.log('🌙 切换主题')
      isDarkTheme.value = !isDarkTheme.value
    }

    return {
      currentPage,
      isDarkTheme,
      showPage,
      toggleTheme
    }
  }
}
</script>

<style>
/* 全局样式 */
* {
  margin: 0;
  padding: 0;
  box-sizing: border-box;
}

body {
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'Roboto', 'Oxygen', 'Ubuntu', 'Cantarell', sans-serif;
  line-height: 1.6;
  color: #333;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  min-height: 100vh;
}

.container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 20px;
}

/* 深色主题 */
.dark-theme {
  background: linear-gradient(135deg, #2c3e50 0%, #34495e 100%);
}

.dark-theme .main-content {
  background: #2c3e50;
  color: white;
}

.dark-theme section {
  background: #34495e;
  color: white;
}

.dark-theme .info-item {
  background: #2c3e50;
  color: white;
}

/* 响应式设计 */
@media (max-width: 768px) {
  .container {
    padding: 10px;
  }
}
</style>

