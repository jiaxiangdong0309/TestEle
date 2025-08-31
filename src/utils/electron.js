/**
 * Electron API 工具函数
 */

/**
 * 获取应用版本
 */
export const getAppVersion = async () => {
  try {
    return await window.electronAPI.getAppVersion()
  } catch (error) {
    console.error('获取应用版本失败:', error)
    return '未知'
  }
}

/**
 * 获取操作系统平台
 */
export const getPlatform = async () => {
  try {
    return await window.electronAPI.getPlatform()
  } catch (error) {
    console.error('获取平台信息失败:', error)
    return '未知'
  }
}

/**
 * 获取系统信息
 */
export const getSystemInfo = async () => {
  try {
    const [platform, version] = await Promise.all([
      getPlatform(),
      getAppVersion()
    ])

    return {
      platform,
      version,
      nodeVersion: '通过Electron API获取',
      electronVersion: '通过Electron API获取'
    }
  } catch (error) {
    console.error('获取系统信息失败:', error)
    return {
      platform: '获取失败',
      version: '获取失败',
      nodeVersion: '未知',
      electronVersion: '未知'
    }
  }
}

/**
 * 检查Electron环境
 */
export const isElectron = () => {
  return window && window.electronAPI
}

/**
 * 安全调用Electron API
 */
export const safeElectronCall = async (apiName, ...args) => {
  if (!isElectron()) {
    throw new Error('不在Electron环境中')
  }

  if (!window.electronAPI[apiName]) {
    throw new Error(`API ${apiName} 不存在`)
  }

  try {
    return await window.electronAPI[apiName](...args)
  } catch (error) {
    console.error(`调用 ${apiName} 失败:`, error)
    throw error
  }
}

// 防抖工具函数
export function debounce(fn, delay = 500) {
  let timer = null
  return function (...args) {
    if (timer) clearTimeout(timer)
    timer = setTimeout(() => {
      fn.apply(this, args)
    }, delay)
  }
}
