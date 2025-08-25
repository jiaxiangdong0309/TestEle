<template>
  <div class="robotjs-page">
    <header class="robotjs-header">
      <h1>🤖 PyAutoGUI 自动化测试</h1>
      <p class="subtitle">通过 Python + PyAutoGUI 实现桌面自动化功能演示</p>
    </header>
    <main class="robotjs-content">
      <div class="robotjs-actions">
        <!-- 基础功能 -->
        <div class="section-title">基础功能</div>
        <div class="action-row">
          <button class="apple-btn" @click="moveMouse">🖱️ 移动鼠标</button>
          <button class="apple-btn" @click="clickMouse">👆 模拟点击</button>
          <button class="apple-btn" @click="typeText">⌨️ 模拟输入</button>
          <button class="apple-btn" @click="getMousePosition">📍 获取鼠标位置</button>
          <button class="apple-btn" @click="getPixelColor">🎨 获取屏幕颜色</button>
        </div>

        <!-- 屏幕控制 -->
        <div class="section-title">屏幕控制</div>
        <div class="action-row">
          <button class="apple-btn" @click="getScreenSize">📱 获取屏幕尺寸</button>
          <button class="apple-btn" @click="takeScreenshot">📸 全屏截图</button>
          <button class="apple-btn" @click="takeRegionScreenshot">🖼️ 区域截图</button>
        </div>

        <!-- 键盘控制 -->
        <div class="section-title">键盘控制</div>
        <div class="action-row">
          <button class="apple-btn" @click="pressKey">🔑 按键测试</button>
          <button class="apple-btn" @click="hotkey">⌨️ 组合键测试</button>
          <button class="apple-btn" @click="typeCustomText">✍️ 自定义输入</button>
        </div>

        <!-- 自定义文字输入 -->
        <div class="section-title">自定义文字输入</div>
        <div class="custom-text-section">
          <div class="text-inputs-container">
            <div class="input-group">
              <label for="custom-text">要输入的文字:</label>
              <input
                id="custom-text"
                v-model="customText"
                type="text"
                placeholder="输入要模拟输入的文字"
                class="text-input"
              />
            </div>
          </div>

          <!-- 大输入框：左边获取坐标，右边实际输入 -->
          <div class="big-input-container">
            <div class="coordinate-section">
              <div class="coordinate-circle" @click="markTargetPosition">
                <span>点击获取坐标</span>
              </div>
              <div class="coordinate-info" v-if="hasTargetPosition">
                参考坐标: ({{ targetX }}, {{ targetY }})
              </div>
            </div>
            <div class="actual-input-section">
              <input
                id="actual-input"
                v-model="actualInputText"
                type="text"
                placeholder="这是真正的输入框"
                class="actual-input"
              />
              <div class="offset-info" v-if="hasTargetPosition">
                实际位置: ({{ actualX }}, {{ actualY }})
              </div>
            </div>
          </div>

          <button class="apple-btn custom-text-btn" @click="moveClickAndType" :disabled="!hasTargetPosition">
            🎯 移动到目标位置并输入
          </button>
        </div>

        <!-- 结果展示 -->
        <!--
        <div class="section-title">执行结果 <button class='clear-btn' @click="clearResults">清空</button></div>
        <div class="result-group">
          <div class="result" v-for="(item, idx) in resultList" :key="idx">{{ item }}</div>
        </div>
        -->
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
    const resultList = ref([])

    // 自定义文字输入
    const customText = ref('Hello PyAutoGUI!')
    const targetX = ref(0)
    const targetY = ref(0)
    const actualX = ref(0)
    const actualY = ref(0)
    const actualInputText = ref('')
    const hasTargetPosition = ref(false)

    // 公共日志输出函数
    const logResult = (msg) => {
      resultList.value.push(msg)
      console.log(msg)
    }

    const moveMouse = async () => {
      try {
        await window.electronAPI.moveMouse(500, 300)
        logResult('已移动鼠标到 (500, 300)')
      } catch (e) {
        logResult('操作失败：' + e.message)
      }
    }

    const clickMouse = async () => {
      try {
        await window.electronAPI.clickMouse('left')
        logResult('已模拟鼠标左键点击')
      } catch (e) {
        logResult('操作失败：' + e.message)
      }
    }

    const typeText = async () => {
      try {
        await window.electronAPI.typeText('Hello PyAutoGUI!')
        logResult('已输入：Hello PyAutoGUI!')
      } catch (e) {
        logResult('操作失败：' + e.message)
      }
    }

    const getMousePosition = async () => {
      try {
        const pos = await window.electronAPI.getMousePosition()
        logResult(`X: ${pos.position.x}, Y: ${pos.position.y}`)
      } catch (e) {
        logResult('操作失败：' + e.message)
      }
    }

    const getPixelColor = async () => {
      try {
        const pos = await window.electronAPI.getMousePosition()
        const color = await window.electronAPI.getPixelColor(pos.position.x, pos.position.y)
        logResult(`(${pos.position.x}, ${pos.position.y}) 颜色：${color.color.hex}`)
      } catch (e) {
        logResult('操作失败：' + e.message)
      }
    }

    const getScreenSize = async () => {
      try {
        const size = await window.electronAPI.getScreenSize()
        logResult(`屏幕尺寸：${size.size.width} x ${size.size.height}`)
      } catch (e) {
        logResult('操作失败：' + e.message)
      }
    }

    const takeScreenshot = async () => {
      try {
        const result = await window.electronAPI.takeScreenshot()
        logResult(`截图已保存：${result.filename}`)
      } catch (e) {
        logResult('操作失败：' + e.message)
      }
    }

    const takeRegionScreenshot = async () => {
      try {
        const result = await window.electronAPI.takeScreenshot([100, 100, 400, 300])
        logResult(`区域截图已保存：${result.filename}`)
      } catch (e) {
        logResult('操作失败：' + e.message)
      }
    }

    const pressKey = async () => {
      try {
        await window.electronAPI.pressKey('enter')
        logResult('已按下回车键')
      } catch (e) {
        logResult('操作失败：' + e.message)
      }
    }

    const hotkey = async () => {
      try {
        await window.electronAPI.hotkey('ctrl', 'c')
        logResult('已执行组合键：Ctrl + C')
      } catch (e) {
        logResult('操作失败：' + e.message)
      }
    }

    const typeCustomText = async () => {
      try {
        const text = prompt('请输入要模拟输入的文字：', 'Hello PyAutoGUI!')
        if (text) {
          await window.electronAPI.typeText(text)
          logResult(`已输入：${text}`)
        } else {
          logResult('已取消输入')
        }
      } catch (e) {
        logResult('操作失败：' + e.message)
      }
    }

    const markTargetPosition = async () => {
      try {
        const pos = await window.electronAPI.getMousePosition()
        targetX.value = pos.position.x
        targetY.value = pos.position.y
        actualX.value = pos.position.x + 200
        actualY.value = pos.position.y
        hasTargetPosition.value = true
        logResult(`参考坐标已标记: (${targetX.value}, ${targetY.value})，实际位置: (${actualX.value}, ${actualY.value})`)
      } catch (e) {
        logResult('操作失败：' + e.message)
      }
    }

    const moveClickAndType = async () => {
      if (!hasTargetPosition.value) {
        logResult('请先点击左边圆形区域标记参考坐标')
        return
      }
      try {
        // 1. 复制内容到剪贴板
        await window.electronAPI.copyText(customText.value)
        logResult('已复制内容到剪贴板')
        // 2. 移动到实际输入位置
        await window.electronAPI.moveMouse(actualX.value, actualY.value)
        logResult(`已移动到 (${actualX.value}, ${actualY.value})`)
        await new Promise(resolve => setTimeout(resolve, 2000))
        // 3. 点击激活输入框
        await window.electronAPI.clickMouse('left')
        logResult('已点击输入框')
        await new Promise(resolve => setTimeout(resolve, 2000))
        // 4. 系统级粘贴
        await window.electronAPI.systemPaste()
        logResult('已系统级粘贴内容到输入框')
      } catch (e) {
        logResult('操作失败：' + e.message)
      }
    }

    // 清空结果
    const clearResults = () => {
      resultList.value = []
      console.log('已清空所有执行结果')
    }

    return {
      moveMouse,
      clickMouse,
      typeText,
      getMousePosition,
      getPixelColor,
      getScreenSize,
      takeScreenshot,
      takeRegionScreenshot,
      pressKey,
      hotkey,
      typeCustomText,
      customText,
      targetX,
      targetY,
      actualX,
      actualY,
      actualInputText,
      markTargetPosition,
      moveClickAndType,
      hasTargetPosition,
      resultList,
      clearResults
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
  padding: 40px 60px 30px 60px;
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

.section-title {
  font-size: 1.3rem;
  font-weight: 600;
  color: #333;
  margin: 20px 0 15px 0;
  padding-left: 10px;
  border-left: 4px solid #007AFF;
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

.custom-text-section {
  display: flex;
  flex-direction: column;
  gap: 15px;
  margin-top: 20px;
  padding-left: 10px;
}

.text-inputs-container {
  display: flex;
  gap: 15px;
  align-items: center;
  flex-wrap: wrap;
}

.text-input {
  padding: 10px;
  border: 1px solid #ccc;
  border-radius: 8px;
  font-size: 1rem;
  width: 200px;
  text-align: left;
}

.input-group {
  display: flex;
  align-items: center;
  gap: 10px;
}

.input-group label {
  font-size: 1rem;
  color: #555;
  min-width: 60px;
}

.big-input-container {
  display: flex;
  gap: 20px;
  align-items: center;
  margin: 20px 0;
  padding: 20px;
  border: 2px solid #e0e0e0;
  border-radius: 16px;
  background: linear-gradient(135deg, #f8f9fa 0%, #e9ecef 100%);
}

.coordinate-section {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 10px;
}

.coordinate-circle {
  width: 80px;
  height: 80px;
  border-radius: 50%;
  background: linear-gradient(135deg, #007AFF 0%, #0056b3 100%);
  color: white;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: all 0.3s ease;
  box-shadow: 0 4px 15px rgba(0, 122, 255, 0.3);
}

.coordinate-circle:hover {
  transform: scale(1.1);
  box-shadow: 0 6px 20px rgba(0, 122, 255, 0.4);
}

.coordinate-circle span {
  font-size: 0.8rem;
  text-align: center;
  line-height: 1.2;
}

.coordinate-info {
  font-size: 0.9rem;
  color: #666;
  text-align: center;
}

.actual-input-section {
  display: flex;
  flex-direction: column;
  gap: 10px;
  flex: 1;
}

.actual-input {
  padding: 12px;
  border: 2px solid #28a745;
  border-radius: 8px;
  font-size: 1rem;
  width: 100%;
  text-align: left;
  background-color: white;
  color: #333;
  cursor: text;
  transition: border-color 0.2s ease;
}

.actual-input:focus {
  outline: none;
  border-color: #1e7e34;
  box-shadow: 0 0 0 3px rgba(40, 167, 69, 0.1);
}

.offset-info {
  font-size: 0.9rem;
  color: #28a745;
  text-align: center;
}

.target-input {
  padding: 10px;
  border: 2px dashed #007AFF;
  border-radius: 8px;
  font-size: 1rem;
  width: 200px;
  text-align: center;
  cursor: pointer;
  background-color: #f8f9ff;
  color: #007AFF;
  transition: all 0.2s ease;
}

.target-input:hover {
  background-color: #e3f2fd;
  border-color: #0056b3;
  transform: scale(1.02);
}

.target-input:focus {
  outline: none;
  border-color: #0056b3;
  box-shadow: 0 0 0 3px rgba(0, 122, 255, 0.1);
}

.custom-text-btn {
  background: linear-gradient(135deg, #007AFF 0%, #0056b3 100%);
  color: white;
  font-weight: 600;
  padding: 14px 24px;
  border: none;
  border-radius: 16px;
  box-shadow: 0 2px 8px rgba(0, 122, 255, 0.2), 0 1.5px 0 #fff inset;
  cursor: pointer;
  transition: box-shadow 0.2s, transform 0.2s;
  outline: none;
  min-width: 120px;
}

.custom-text-btn:hover {
  box-shadow: 0 6px 24px rgba(0, 122, 255, 0.3), 0 1.5px 0 #fff inset;
  transform: translateY(-2px) scale(1.03);
}

.result-group {
  display: flex;
  flex-direction: column;
  gap: 8px;
  justify-content: flex-start;
  align-items: stretch;
  margin-top: 8px;
}

.result {
  min-height: 22px;
  color: #888;
  font-size: 1rem;
  margin-bottom: 0;
  margin-left: 0;
  min-width: 120px;
  text-align: left;
  padding: 8px 12px;
  background: #f7f7fa;
  border-radius: 6px;
  box-shadow: 0 1px 2px rgba(0,0,0,0.03);
  word-break: break-all;
}

.clear-btn {
  background: linear-gradient(135deg, #f5f6fa 0%, #e0e5ec 100%);
  border: none;
  border-radius: 16px;
  box-shadow: 0 2px 8px rgba(31,38,135,0.08), 0 1.5px 0 #fff inset;
  color: #222;
  font-size: 1rem;
  font-weight: 600;
  padding: 10px 16px;
  cursor: pointer;
  transition: box-shadow 0.2s, transform 0.2s;
  outline: none;
  min-width: 80px;
  text-align: center;
}

.clear-btn:hover {
  box-shadow: 0 6px 24px rgba(31,38,135,0.16), 0 1.5px 0 #fff inset;
  transform: translateY(-2px) scale(1.03);
}

@media (max-width: 900px) {
  .robotjs-content {
    padding: 20px 16px 16px 16px;
  }
  .robotjs-header h1 {
    font-size: 2rem;
  }
  .action-row, .result-group {
    flex-direction: column;
    gap: 12px;
  }
  .custom-text-section {
    flex-direction: column;
    gap: 10px;
  }
  .text-input {
    width: 100%;
    text-align: left;
  }
  .input-group {
    flex-direction: column;
    align-items: flex-start;
    gap: 5px;
  }
  .text-inputs-container {
    flex-direction: column;
    gap: 10px;
  }
  .big-input-container {
    flex-direction: column;
    gap: 15px;
  }
  .coordinate-section {
    order: 1;
  }
  .actual-input-section {
    order: 2;
  }
}
</style>
