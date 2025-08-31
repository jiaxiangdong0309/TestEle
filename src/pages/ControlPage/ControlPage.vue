<template>
  <div class="robotjs-page">
    <header class="robotjs-header">
      <h3>基于PyAutoGUI 自动化测试</h3>
      <p class="subtitle">通过 Python + PyAutoGUI 实现桌面自动化功能演示</p>
    </header>
    <main class="robotjs-content">
      <div class="robotjs-actions">
        <!-- 基础功能 -->
        <div class="section-title">基础功能</div>
        <div class="action-row">
          <button class="apple-btn" @click="moveMouse">🖱️ 移动鼠标</button>
          <button class="apple-btn" @click="clickMouse">👆 模拟点击</button>
          <button class="apple-btn" @click="scrollMouse">🔄 鼠标滚动</button>
          <button class="apple-btn" @click="scrollMouseUp">⬆️ 向上滚动</button>
          <button class="apple-btn" @click="scrollMouseDown">⬇️ 向下滚动</button>
          <button class="apple-btn" @click="typeText">⌨️ 模拟输入</button>
          <button class="apple-btn" @click="getMousePosition">📍 获取鼠标位置</button>
          <button class="apple-btn" @click="getPixelColor">🎨 获取屏幕颜色</button>
          <!-- 新增：移动鼠标到指定位置 -->
          <div class="move-custom-row">
            <input type="number" v-model="moveToX" placeholder="X坐标" class="move-input" />
            <input type="number" v-model="moveToY" placeholder="Y坐标" class="move-input" />
            <button class="apple-btn" @click="moveMouseToCustom">移动到指定位置</button>
          </div>

          <!-- 新增：鼠标滚动控制 -->
          <div class="scroll-control-row">
            <input type="number" v-model="scrollAmount" placeholder="滚动量" class="scroll-input" />
            <select v-model="scrollDirection" class="scroll-select">
              <option value="down">向下滚动</option>
              <option value="up">向上滚动</option>
            </select>
            <button class="apple-btn" @click="scrollMouseCustom">自定义滚动</button>
          </div>
          <!-- 新增：打印分辨率按钮 -->
          <button class="apple-btn" @click="printResolution">打印分辨率</button>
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
                <span>点击</span>
              </div>
              <div class="coordinate-info" >
                 {{ targetX }}, {{ targetY }}
              </div>
            </div>
            <div class="actual-input-section">
              <input
                id="actual-input"
                v-model="actualInputText"
                type="text"
                placeholder="目标输入框"
                class="actual-input"
              />
              <div class="offset-info" >
                实际位置: ({{ actualX }}, {{ actualY }})
              </div>
            </div>
          </div>

          <div class="custom-btn-row">
            <button class="apple-btn custom-text-btn" @click="moveClickAndType" :disabled="!hasTargetPosition">
              模拟键盘输入
            </button>
            <button class="apple-btn custom-text-btn custom-text-btn2" @click="moveClickAndTypeByCopy" :disabled="!hasTargetPosition">
              模拟鼠标粘贴
            </button>
          </div>
        </div>

        <!-- 图像识别模块 -->
        <div class="section-title">图像识别</div>
        <div class="recognition-section">
          <!-- <div class="recognition-row">
            <label class="recognition-label">上传截图：</label>
            <input type="file" accept="image/*" @change="onScreenshotUpload" />
          </div>
          <div class="recognition-row">
            <span class="recognition-label">当前截图：</span>
            <span style="font-size:0.95rem; color:#888;">{{ screenshotPath }}</span>
          </div>

          <div class="recognition-row">
            <label class="recognition-label">上传模板（微信图标）：</label>
            <input type="file" accept="image/*" @change="onTemplateUpload" />
          </div>
          <div class="recognition-row">
            <span class="recognition-label">当前模板：</span>
            <span style="font-size:0.95rem; color:#888;">{{ templatePath }}</span>
          </div> -->

          <div class="recognition-row">
            <button class="apple-btn" @click="onRecognize">打开微信</button>
            <!-- 新增：找到文件传输助手按钮 -->
            <button class="apple-btn" @click="findFileTransferHelper">找到文件传输助手</button>
            <!-- 新增：模拟输入按钮 -->
            <button class="apple-btn" @click="simulateInput">模拟输入</button>
            <!-- 新增：文件传输助手（文字识别版）按钮 -->
            <button class="apple-btn" @click="findFileTransferHelperByText">文件传输助手（文字识别版）</button>
          </div>
          <div class="recognition-result" v-if="recognizeResult">
            <div v-if="recognizeResult.success">
              <span>识别成功，位置：({{ recognizeResult.position.x }}, {{ recognizeResult.position.y }})，匹配度：{{ recognizeResult.score }}</span>
            </div>
            <div v-else>
              <span>识别失败：{{ recognizeResult.message }}</span>
            </div>
          </div>
        </div>

        <!-- 文字查找功能 -->
        <div class="section-title">文字查找</div>
        <div class="text-search-section">
          <div class="text-search-row">
            <button class="apple-btn search-btn" @click="findTextPosition">确定</button>
            <input
              v-model="searchText"
              type="text"
              placeholder="输入要查找的文字"
              class="search-input"
            />
          </div>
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
import { ref, onMounted } from 'vue'
import { debounce } from '../../utils/electron.js'

/**
 * 代码优化说明：
 * 1. 提取了公共的模板识别逻辑到 findAndClickTemplate 函数
 * 2. 创建了模板配置对象 templateConfigs 来管理所有模板信息
 * 3. 实现了通用的操作执行函数 executeTemplateOperation，支持额外操作和自定义截图路径
 * 4. 新增了通用的文字查找和点击函数 findAndClickText
 * 5. 重构了 onRecognize、findFileTransferHelper、simulateInput、findTextPosition、findFileTransferHelperByText 函数
 * 6. 支持先截图再查找的模式，提高效率
 * 7. 提高了代码的可维护性和可扩展性
 */

export default {
  name: 'ControlPage',
  setup() {
    // 结果展示
    const resultList = ref([])

    // 新增：模板配置对象
    const templateConfigs = {
      wechat: {
        name: '微信图标',
        path: '/assets/images/微信图标.png',
        operation: '微信识别'
      },
      fileTransfer: {
        name: '文件传输助手',
        path: '/assets/images/文件传输助手.png',
        operation: '文件传输助手识别'
      },
      inputBox: {
        name: '微信输入框',
        path: '/assets/images/微信输入框.png',
        operation: '输入框识别'
      }
    }

    // 新增：通用的操作执行函数
    const executeTemplateOperation = async (templateKey, additionalActions = [], screenshotPath = null) => {
      const config = templateConfigs[templateKey]
      if (!config) {
        logResult(`[错误] 未找到模板配置: ${templateKey}`)
        return { success: false, error: '模板配置不存在' }
      }

      // 如果没有传入截图路径，则先截图
      let shotRes = screenshotPath
      if (!shotRes) {
        shotRes = await window.electronAPI.takeScreenshot()
        if (!shotRes || !shotRes.filename) {
          logResult(`[${config.operation}] 截图失败，无法查找${config.name}`)
          return { success: false, error: '截图失败' }
        }
      }

      const result = await findAndClickTemplate(config.name, config.path, config.operation, shotRes.filepath || shotRes)

      if (result.success && additionalActions.length > 0) {
        for (const action of additionalActions) {
          try {
            await action()
            logResult(`[${config.operation}] 执行额外操作: ${action.name || '未知操作'}`)
          } catch (e) {
            logResult(`[${config.operation}] 额外操作执行失败: ${e.message}`)
          }
        }
      }

      return result
    }

    // 新增：通用的文字查找和点击函数
    const findAndClickText = async (text, operationName, screenshotPath = null, confidence = 60) => {
      try {
        logResult(`[${operationName}] 开始查找文字: "${text}"...`)

        // 1. 如果没有传入截图路径，则先截图
        let shotRes = screenshotPath
        if (!shotRes) {
          shotRes = await window.electronAPI.takeScreenshot()
          if (!shotRes || !shotRes.filename) {
            logResult(`[${operationName}] 截图失败，无法进行文字识别`)
            return { success: false, error: '截图失败' }
          }
        }

        // 2. 使用文字识别查找指定文字
        logResult(`[${operationName}] 开始文字识别...`)
        const result = await window.electronAPI.findTextInScreenshot(shotRes.filepath || shotRes, text, confidence)
        logResult(`[${operationName}] 文字识别结果: ${JSON.stringify(result)}`)

        if (!result.success || !result.matches || result.matches.length === 0) {
          logResult(`[${operationName}] 未找到文字: "${text}"`)
          return { success: false, error: '未找到指定文字' }
        }

        // 3. 选择第一个匹配结果（通常是最准确的）
        const match = result.matches[0]
        logResult(`[${operationName}] 找到文字: "${match.text}"，位置: (${match.position.x}, ${match.position.y})，置信度: ${match.confidence}`)

        // 4. 计算中心点并适配缩放因子
        const scale = scaleFactor.value || 2
        const centerX = match.center.x
        const centerY = match.center.y
        const logicX = Math.round(centerX / scale)
        const logicY = Math.round(centerY / scale)

        logResult(`[${operationName}] 逻辑坐标: (${logicX}, ${logicY})，缩放因子: ${scale}`)

        // 5. 健壮性校验
        const screenW = window.screen?.width || 1920
        const screenH = window.screen?.height || 1080
        if (
          logicX < 0 || logicY < 0 ||
          logicX > screenW || logicY > screenH ||
          isNaN(logicX) || isNaN(logicY)
        ) {
          logResult(`[${operationName}] 识别到的坐标异常：(${logicX}, ${logicY})，请检查缩放设置。`)
          return { success: false, error: '坐标异常' }
        }

        // 6. 移动鼠标并点击
        logResult(`[${operationName}] 移动鼠标到 (${logicX}, ${logicY})...`)
        await window.electronAPI.moveMouse(logicX, logicY)
        await new Promise(resolve => setTimeout(resolve, 1000))

        logResult(`[${operationName}] 点击文字位置...`)
        await window.electronAPI.clickMouse('left')

        logResult(`[${operationName}] 操作完成！已成功找到并点击文字"${text}"`)
        return { success: true, position: { x: logicX, y: logicY }, match }

      } catch (e) {
        logResult(`[${operationName}] 操作失败：${e.message}`)
        return { success: false, error: e.message }
      }
    }

    // 自定义文字输入
    const customText = ref('Hello PyAutoGUI!')
    const targetX = ref(0)
    const targetY = ref(0)
    const actualX = ref(0)
    const actualY = ref(0)
    const actualInputText = ref('')
    const hasTargetPosition = ref(false)

    // 新增：移动鼠标到指定位置
    const moveToX = ref('')
    const moveToY = ref('')

    // 新增：鼠标滚动控制
    const scrollAmount = ref(5)
    const scrollDirection = ref('down')

    const moveMouseToCustom = async () => {
      const x = Number(moveToX.value)
      const y = Number(moveToY.value)
      if (isNaN(x) || isNaN(y)) return
      try {
        await window.electronAPI.moveMouse(x, y)
        logResult(`已移动鼠标到 (${x}, ${y})`)
      } catch (e) {
        logResult('操作失败：' + e.message)
      }
    }

    // 打印分辨率
    const printResolution = async () => {
      try {
        const result = await window.electronAPI.printResolution()
        logResult(result.message)
      } catch (e) {
        logResult('操作失败：' + e.message)
      }
    }

    // 图像识别相关
    // const screenshotPath = ref('')
    // const templatePath = ref('')
    const recognizeResult = ref(null)
    const scaleFactor = ref(2) // 默认2，实际会自动获取

    // 文字查找相关
    const searchText = ref('')

    onMounted(async () => {
      // if (window.electronAPI.getAppPath) {
      //   const appPath = await window.electronAPI.getAppPath()
      //   screenshotPath.value = appPath + '/assets/images/桌面.png'
      //   templatePath.value = appPath + '/assets/images/微信图标.png'
      // } else {
      //   screenshotPath.value = 'assets/images/桌面.png'
      //   templatePath.value = 'assets/images/微信图标.png'
      // }
      // 自动获取缩放因子
      if (window.electronAPI.getScaleFactor) {
        const res = await window.electronAPI.getScaleFactor()
        if (res.success && res.scale) {
          scaleFactor.value = res.scale
        }
      }
    })
    // 处理截图上传
    // const onScreenshotUpload = (e) => {
    //   const file = e.target.files[0]
    //   if (file) {
    //     screenshotPath.value = file.path || ''
    //   }
    // }
    // // 处理模板上传
    // const onTemplateUpload = (e) => {
    //   const file = e.target.files[0]
    //   if (file) {
    //     templatePath.value = file.path || ''
    //   }
    // }
    // 公共日志输出函数
    const logResult = (msg) => {
      resultList.value.push(msg)
      console.log(msg)
    }

    // 新增：通用的模板识别和点击函数
    const findAndClickTemplate = async (templateName, templatePath, operationName, screenshotPath = null) => {
      try {
        logResult(`[${operationName}] 开始查找${templateName}...`)

        // 1. 全屏截图
        let shotRes = screenshotPath
        if (!shotRes) {
          shotRes = await window.electronAPI.takeScreenshot()
          if (!shotRes || !shotRes.filename) {
            logResult(`[${operationName}] 截图失败，无法查找${templateName}`)
            return
          }
        }

        // 2. 模板地址
        let template = ''
        if (window.electronAPI.getAppPath) {
          const appPath = await window.electronAPI.getAppPath()
          template = appPath + templatePath
        } else {
          template = templatePath
        }

        // 3. 识别
        const result = await window.electronAPI.findTemplateInScreenshot(shotRes.filepath, template)
        if (!(result.success && result.position && result.size)) {
          logResult(`[${operationName}] 未找到${templateName}或识别异常`)
          return
        }

        // 4. 计算中心点并适配缩放因子
        const scale = scaleFactor.value || 2
        const centerX = result.position.x + Math.round(result.size.width / 2)
        const centerY = result.position.y + Math.round(result.size.height / 2)
        const logicX = Math.round(centerX / scale)
        const logicY = Math.round(centerY / scale)

        // 5. 健壮性校验
        const screenW = window.screen?.width || 1920
        const screenH = window.screen?.height || 1080
        if (
          logicX < 0 || logicY < 0 ||
          logicX > screenW || logicY > screenH ||
          isNaN(logicX) || isNaN(logicY)
        ) {
          logResult(`[${operationName}] 识别到的坐标异常：(${logicX}, ${logicY})，请检查模板和截图是否匹配，或缩放设置。`)
          return
        }

        // 6. 移动鼠标并点击
        await window.electronAPI.moveMouse(logicX, logicY)
        await new Promise(resolve => setTimeout(resolve, 1000))
        await window.electronAPI.clickMouse('left')
        logResult(`[${operationName}] 已点击${templateName}`)

        return { success: true, position: { x: logicX, y: logicY } }
      } catch (e) {
        logResult(`[${operationName}] 操作失败：${e.message}`)
        return { success: false, error: e.message }
      }
    }

    // 识别按钮 - 重构后使用通用函数
    const onRecognize = async () => {
      await executeTemplateOperation('wechat')
    }

    // 找到文件传输助手 - 重构后使用通用函数
    const findFileTransferHelper = async () => {
      await executeTemplateOperation('fileTransfer')
    }

    // 模拟输入 - 重构后使用通用函数
    const simulateInput = async () => {
      try {
        logResult('[模拟输入] 开始')
        // 1. 复制文本到剪贴板
        await window.electronAPI.copyText('这是一段模拟的话')
        logResult('[模拟输入] 已复制文本到剪贴板')

        // 2. 查找并点击输入框，然后执行额外操作
        const additionalActions = [
          async () => {
            await new Promise(resolve => setTimeout(resolve, 1000))
            await window.electronAPI.systemPaste()
          },
          async () => {
            await new Promise(resolve => setTimeout(resolve, 1000))
            await window.electronAPI.pressKey('enter')
          }
        ]

        await executeTemplateOperation('inputBox', additionalActions)
        logResult('[模拟输入] 操作完成')
      } catch (e) {
        logResult('[模拟输入] 操作失败：' + e.message)
      }
    }

    // 文件传输助手（文字识别版）- 重构后使用通用函数
    const findFileTransferHelperByText = async () => {
      try {
        logResult('[文字识别版] 开始查找"文件传输助手"...')

        // 1. 全屏截图
        logResult('[文字识别版] 开始截图...')
        const shotRes = await window.electronAPI.takeScreenshot()
        if (!shotRes || !shotRes.filename) {
          logResult('[文字识别版] 截图失败，无法进行文字识别')
          return
        }
        logResult(`[文字识别版] 截图成功: ${shotRes.filename}`)

        // 2. 使用通用文字查找函数查找并点击"文件传输助手"
        const result = await findAndClickText('文件传输助手', '文字识别版', shotRes.filepath, 60)

        if (result.success) {
          logResult('[文字识别版] 操作完成！已成功找到并点击"文件传输助手"')
        } else {
          logResult('[文字识别版] 未找到"文件传输助手"文字')
        }

      } catch (e) {
        logResult('[文字识别版] 操作失败：' + e.message)
      }
    }

    // 文字查找功能 - 重构后使用通用函数
    const findTextPosition = async () => {
      if (!searchText.value.trim()) {
        logResult('请先输入要查找的文字')
        return
      }

      try {
        const textToSearch = searchText.value.trim()
        logResult(`[文字查找] 开始查找文字: "${textToSearch}"...`)

        // 1. 先清空输入框
        searchText.value = ''

        // 2. 全屏截图
        logResult('[文字查找] 开始截图...')
        const shotRes = await window.electronAPI.takeScreenshot()
        if (!shotRes || !shotRes.filename) {
          logResult('[文字查找] 截图失败，无法进行文字识别')
          return
        }
        logResult(`[文字查找] 截图成功: ${shotRes.filename}`)

        // 3. 使用通用文字查找函数查找并点击
        const result = await findAndClickText(textToSearch, '文字查找', shotRes.filepath, 60)

        if (result.success) {
          logResult(`[文字查找] 成功找到并点击文字: "${textToSearch}"，位置: (${result.position.x}, ${result.position.y})`)
        } else {
          logResult(`[文字查找] 未找到文字: "${textToSearch}"`)
        }

      } catch (e) {
        logResult('[文字查找] 操作失败：' + e.message)
      }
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

        const scrollMouse = async () => {
      try {
        // 获取当前鼠标位置
        const pos = await window.electronAPI.getMousePosition()
        if (!pos.success) {
          logResult('获取鼠标位置失败，无法执行滚动')
          return
        }

        logResult(`准备在位置 (${pos.position.x}, ${pos.position.y}) 执行滚动...`)

        // 使用较小的滚动量进行测试
        const result = await window.electronAPI.scrollMouse(-3, pos.position.x, pos.position.y)
        if (result.success) {
          logResult(`已执行鼠标滚动：${result.message}`)
        } else {
          logResult('鼠标滚动失败：' + result.message)
        }
      } catch (e) {
        logResult('操作失败：' + e.message)
      }
    }

    const scrollMouseCustom = async () => {
      try {
        const amount = Number(scrollAmount.value)
        if (isNaN(amount) || amount === 0) {
          logResult('请输入有效的滚动量')
          return
        }

        // 获取当前鼠标位置
        const pos = await window.electronAPI.getMousePosition()
        if (!pos.success) {
          logResult('获取鼠标位置失败，无法执行滚动')
          return
        }

        // 根据方向确定滚动量（向下为正，向上为负）
        const scrollValue = scrollDirection.value === 'down' ? amount : -amount

        logResult(`准备在位置 (${pos.position.x}, ${pos.position.y}) 执行${scrollDirection.value}滚动，滚动量: ${Math.abs(amount)}...`)

        const result = await window.electronAPI.scrollMouse(scrollValue, pos.position.x, pos.position.y)
        if (result.success) {
          logResult(`已执行鼠标滚动：${result.message}`)
        } else {
          logResult('鼠标滚动失败：' + result.message)
        }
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
        // 1. 移动到实际输入位置
        await window.electronAPI.moveMouse(actualX.value, actualY.value)
        logResult(`已移动到 (${actualX.value}, ${actualY.value})`)
        await new Promise(resolve => setTimeout(resolve, 1000))
        // 2. 点击激活输入框
        await window.electronAPI.clickMouse('left')
        logResult('已点击输入框')
        await new Promise(resolve => setTimeout(resolve, 1000))
        // 3. 输入
        await window.electronAPI.typeText(customText.value)
        logResult('已输入内容：' + customText.value)
      } catch (e) {
        logResult('操作失败：' + e.message)
      }
    }

    const moveClickAndTypeByCopy = async () => {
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
        await new Promise(resolve => setTimeout(resolve, 1000))
        // 3. 点击激活输入框
        await window.electronAPI.clickMouse('left')
        logResult('已点击输入框')
        await new Promise(resolve => setTimeout(resolve, 1000))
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
      scrollMouse,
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
      moveClickAndTypeByCopy,
      hasTargetPosition,
      resultList,
      clearResults,
      // 图像识别相关 - 重构后使用通用函数
      recognizeResult,
      onRecognize,
      // 新增：移动鼠标到指定位置
      moveToX,
      moveToY,
      moveMouseToCustom,
      // 新增：鼠标滚动控制
      scrollAmount,
      scrollDirection,
      scrollMouseCustom,
      printResolution,
      findFileTransferHelper: debounce(findFileTransferHelper, 1000),
      simulateInput,
      findFileTransferHelperByText,
      // 文字查找相关 - 重构后使用通用函数
      searchText,
      findTextPosition,
      // 新增：通用函数（用于调试和扩展）
      findAndClickTemplate,
      executeTemplateOperation,
      findAndClickText,
      templateConfigs,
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
  margin-top: 30px;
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
  padding: 40px 30px 30px 60px;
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
  min-width: 180px;
  font-size: 1.08rem;
  font-weight: 600;
  border-radius: 20px;
  box-shadow: 0 2px 8px rgba(0,122,255,0.10), 0 1.5px 0 #fff inset;
  padding: 16px 32px;
  transition: box-shadow 0.2s, transform 0.2s, background 0.2s;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: #fff;
  border: none;
  outline: none;
  cursor: pointer;
}
.custom-text-btn2 {
  background: linear-gradient(135deg, #f093fb 0%, #f5576c 100%);
}


.custom-text-btn:disabled {
  background: #ccc;
  color: #fff;
  cursor: not-allowed;
  box-shadow: none;
}

.custom-text-btn:hover:not(:disabled) {
  box-shadow: 0 6px 24px rgba(0,122,255,0.18), 0 1.5px 0 #fff inset;
  transform: translateY(-2px) scale(1.04);
  background: linear-gradient(135deg, #0056b3 0%, #388e3c 100%);
}

.custom-btn-row {
  display: flex;
  flex-direction: row;
  gap: 32px;
  margin: 18px 0 10px 0;
  align-items: center;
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

.recognition-section {
  margin: 32px 0 0 0;
  padding: 24px 20px;
  background: #f7f7fa;
  border-radius: 18px;
  box-shadow: 0 2px 8px rgba(31,38,135,0.06);
}
.recognition-row {
  display: flex;
  align-items: center;
  gap: 16px;
  margin-bottom: 18px;
}
.recognition-label {
  min-width: 120px;
  color: #555;
  font-size: 1rem;
}
.recognition-result {
  margin-top: 18px;
  font-size: 1.08rem;
  color: #007AFF;
}

.move-input {
  padding: 8px;
  border: 1px solid #ccc;
  border-radius: 8px;
  font-size: 1rem;
  margin-right: 6px;
}

.move-custom-row {
  display: flex;
  flex-direction: row;
  align-items: center;
  gap: 8px;
  margin-left: 12px;
}

.scroll-control-row {
  display: flex;
  flex-direction: row;
  align-items: center;
  gap: 8px;
  margin-left: 12px;
  margin-top: 8px;
}

.scroll-input {
  padding: 8px;
  border: 1px solid #ccc;
  border-radius: 8px;
  font-size: 1rem;
  width: 80px;
}

.scroll-select {
  padding: 8px;
  border: 1px solid #ccc;
  border-radius: 8px;
  font-size: 1rem;
  background-color: white;
}

.text-search-section {
  margin-top: 20px;
  padding-left: 10px;
}

.text-search-row {
  display: flex;
  align-items: center;
  gap: 15px;
  flex-wrap: wrap;
}

.search-btn {
  min-width: 100px;
  font-size: 1.08rem;
  font-weight: 600;
  border-radius: 20px;
  box-shadow: 0 2px 8px rgba(0,122,255,0.10), 0 1.5px 0 #fff inset;
  padding: 16px 32px;
  transition: box-shadow 0.2s, transform 0.2s, background 0.2s;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: #fff;
  border: none;
  outline: none;
  cursor: pointer;
}

.search-btn:hover {
  box-shadow: 0 6px 24px rgba(0,122,255,0.18), 0 1.5px 0 #fff inset;
  transform: translateY(-2px) scale(1.04);
}

.search-input {
  padding: 12px 16px;
  border: 2px solid #e0e0e0;
  border-radius: 12px;
  font-size: 1rem;
  width: 250px;
  text-align: left;
  background-color: white;
  transition: border-color 0.2s ease, box-shadow 0.2s ease;
}

.search-input:focus {
  outline: none;
  border-color: #667eea;
  box-shadow: 0 0 0 3px rgba(102, 126, 234, 0.1);
}

/* 移除不再使用的结果展示样式 */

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

  /* 文字查找功能响应式 */
  .text-search-row {
    flex-direction: column;
    align-items: stretch;
    gap: 12px;
  }
  .search-input {
    width: 100%;
  }
}

@media (max-width: 700px) {
  .custom-btn-row {
    flex-direction: column;
    gap: 12px;
    align-items: stretch;
  }
  .custom-text-btn {
    min-width: 120px;
    width: 100%;
    padding: 14px 0;
    font-size: 1rem;
  }
}
</style>
