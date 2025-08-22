<template>
  <div class="robotjs-page">
    <header class="robotjs-header">
      <h1>🤖 robotjs</h1>
      <p class="subtitle">Node.js 跨平台桌面自动化功能演示</p>
    </header>
    <main class="robotjs-content">
      <div class="robotjs-actions">
        <div class="action-row">
          <button class="apple-btn" @click="moveMouse">🖱️ 移动鼠标</button>
          <button class="apple-btn" @click="clickMouse">👆 模拟点击</button>
          <button class="apple-btn" @click="typeText">⌨️ 模拟输入</button>
          <button class="apple-btn" @click="getMousePosition">📍 获取鼠标位置</button>
          <button class="apple-btn" @click="getPixelColor">🎨 获取屏幕颜色</button>
        </div>
        <div class="result-group">
          <div class="result">{{ moveMouseResult }}</div>
          <div class="result">{{ clickMouseResult }}</div>
          <div class="result">{{ typeTextResult }}</div>
          <div class="result">{{ mousePositionResult }}</div>
          <div class="result">{{ pixelColorResult }}</div>
        </div>
      </div>
    </main>
  </div>
</template>

<script>
import { ref } from 'vue'

export default {
  name: 'ControlPage',
  setup() {
    // 结果展示
    const moveMouseResult = ref('')
    const clickMouseResult = ref('')
    const typeTextResult = ref('')
    const mousePositionResult = ref('')
    const pixelColorResult = ref('')

    // 事件方法
    const moveMouse = async () => {
      try {
        await window.electronAPI.moveMouse(500, 300)
        moveMouseResult.value = '已移动鼠标到 (500, 300)'
      } catch (e) {
        moveMouseResult.value = '操作失败：' + e.message
      }
    }
    const clickMouse = async () => {
      try {
        await window.electronAPI.clickMouse('left')
        clickMouseResult.value = '已模拟鼠标左键点击'
      } catch (e) {
        clickMouseResult.value = '操作失败：' + e.message
      }
    }
    const typeText = async () => {
      try {
        const text = prompt('请输入要模拟输入的文字：', 'Hello robotjs!')
        if (text) {
          await window.electronAPI.typeText(text)
          typeTextResult.value = `已输入：${text}`
        } else {
          typeTextResult.value = '已取消输入'
        }
      } catch (e) {
        typeTextResult.value = '操作失败：' + e.message
      }
    }
    const getMousePosition = async () => {
      try {
        const pos = await window.electronAPI.getMousePosition()
        mousePositionResult.value = `X: ${pos.x}, Y: ${pos.y}`
      } catch (e) {
        mousePositionResult.value = '操作失败：' + e.message
      }
    }
    const getPixelColor = async () => {
      try {
        const pos = await window.electronAPI.getMousePosition()
        const color = await window.electronAPI.getPixelColor(pos.x, pos.y)
        pixelColorResult.value = `(${pos.x}, ${pos.y}) 颜色：#${color}`
      } catch (e) {
        pixelColorResult.value = '操作失败：' + e.message
      }
    }

    return {
      moveMouse,
      clickMouse,
      typeText,
      getMousePosition,
      getPixelColor,
      moveMouseResult,
      clickMouseResult,
      typeTextResult,
      mousePositionResult,
      pixelColorResult
    }
  }
}
</script>

<style scoped>
.robotjs-page {
  min-height: 100vh;
  background: linear-gradient(135deg, #f5f6fa 0%, #e0e5ec 100%);
  display: flex;
  flex-direction: column;
  align-items: stretch;
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', 'PingFang SC', 'Hiragino Sans GB', 'Microsoft YaHei', Arial, sans-serif;
}
.robotjs-header {
  margin-top: 60px;
  text-align: left;
  width: 100%;
  max-width: 1200px;
  margin-left: auto;
  margin-right: auto;
  padding-left: 32px;
}
.robotjs-header h1 {
  font-size: 3rem;
  font-weight: 700;
  color: #222;
  letter-spacing: 2px;
  margin-bottom: 10px;
  text-align: left;
}
.subtitle {
  color: #888;
  font-size: 1.2rem;
  margin-bottom: 40px;
  text-align: left;
}
.robotjs-content {
  width: 100%;
  max-width: 1200px;
  margin: 0 auto;
  background: rgba(255,255,255,0.7);
  border-radius: 32px;
  box-shadow: 0 8px 32px 0 rgba(31,38,135,0.12);
  padding: 40px 60px 30px 60px; /* 左右留白由40px改为60px */
  margin-top: 30px;
}
.robotjs-actions {
  width: 100%;
  margin: 20px;
  box-sizing: border-box;
  display: flex;
  flex-direction: column;
  align-items: stretch;
}
.action-row {
  display: flex;
  flex-direction: row;
  gap: 24px;
  justify-content: flex-start;
  flex-wrap: wrap;
  margin-bottom: 24px;
}
.apple-btn {
  background: linear-gradient(135deg, #f5f6fa 0%, #e0e5ec 100%);
  border: none;
  border-radius: 16px;
  box-shadow: 0 2px 8px rgba(31,38,135,0.08), 0 1.5px 0 #fff inset;
  color: #222;
  font-size: 1.1rem;
  font-weight: 600;
  padding: 16px 24px;
  cursor: pointer;
  transition: box-shadow 0.2s, transform 0.2s;
  outline: none;
  min-width: 120px;
}
.apple-btn:hover {
  box-shadow: 0 6px 24px rgba(31,38,135,0.16), 0 1.5px 0 #fff inset;
  transform: translateY(-2px) scale(1.03);
}
.result-group {
  display: flex;
  flex-direction: row;
  gap: 24px;
  justify-content: flex-start;
  flex-wrap: wrap;
}
.result {
  min-height: 22px;
  color: #888;
  font-size: 1rem;
  margin-bottom: 8px;
  margin-left: 0;
  min-width: 120px;
  text-align: center;
  padding-top: 4px;
}
@media (max-width: 900px) {
  .robotjs-content {
    padding: 20px 16px 16px 16px; /* 移动端左右留白也适当增加 */
  }
  .robotjs-header h1 {
    font-size: 2rem;
  }
  .action-row, .result-group {
    flex-direction: column;
    gap: 12px;
  }
}
</style>
