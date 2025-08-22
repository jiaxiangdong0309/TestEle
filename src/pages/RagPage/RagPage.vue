<template>
  <div class="rag-page">
    <header class="rag-header">
      <h1>🧠 RAG 智能助手</h1>
      <p>这是一个测试RAG功能的页面</p>
    </header>

    <main class="rag-content">
      <section class="rag-info">
        <h2>RAG 系统介绍</h2>
        <p>
          RAG (Retrieval-Augmented Generation) 是一种结合检索和生成的AI技术。
          它能够从知识库中检索相关信息，然后生成准确、可靠的回答。
        </p>

        <div class="rag-features">
          <div class="feature-item">
            <span class="feature-icon">🔍</span>
            <h3>智能检索</h3>
            <p>从海量知识库中快速找到相关信息</p>
          </div>

          <div class="feature-item">
            <span class="feature-icon">🤖</span>
            <h3>AI生成</h3>
            <p>基于检索结果生成准确、连贯的回答</p>
          </div>

          <div class="feature-item">
            <span class="feature-icon">📚</span>
            <h3>知识库</h3>
            <p>支持多种格式的知识库导入和管理</p>
          </div>
        </div>
      </section>

      <section class="rag-demo">
        <h2>功能演示</h2>
        <div class="demo-area">
          <div class="input-area">
            <label for="question">请输入您的问题：</label>
            <textarea
              id="question"
              v-model="question"
              placeholder="例如：什么是RAG技术？"
              rows="4"
            ></textarea>
            <button @click="askQuestion" class="btn btn-primary">
              🚀 提问
            </button>
          </div>

          <div class="output-area">
            <h3>回答：</h3>
            <div class="answer-box">
              <p v-if="!answer">等待您的问题...</p>
              <p v-else>{{ answer }}</p>
            </div>
          </div>
        </div>
      </section>
    </main>

    <footer class="rag-footer">
      <button @click="$emit('navigate', 'home')" class="btn btn-secondary">
        ← 返回主页
      </button>
    </footer>
  </div>
</template>

<script>
import { ref } from 'vue'

export default {
  name: 'RagPage',
  emits: ['navigate'],
  setup() {
    const question = ref('')
    const answer = ref('')

    // RAG页面功能
    const askQuestion = () => {
      if (!question.value.trim()) {
        alert('请输入问题！')
        return
      }

      console.log('🧠 提问:', question.value)
      // 模拟RAG回答
      answer.value = `这是一个模拟的RAG回答。您的问题是："${question.value}"。

RAG技术通过以下步骤工作：
1. 理解您的问题
2. 从知识库中检索相关信息
3. 结合检索结果生成回答
4. 提供准确、可靠的答案

目前这是一个演示页面，实际功能需要集成真实的RAG系统。`
    }

    return {
      question,
      answer,
      askQuestion
    }
  }
}
</script>

<style scoped>
.rag-page {
  min-height: 100vh;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  color: white;
  padding: 20px;
}

.rag-header {
  text-align: center;
  margin-bottom: 40px;
}

.rag-header h1 {
  font-size: 3rem;
  margin-bottom: 10px;
  text-shadow: 2px 2px 4px rgba(0,0,0,0.3);
}

.rag-header p {
  font-size: 1.2rem;
  opacity: 0.9;
}

.rag-content {
  max-width: 1200px;
  margin: 0 auto;
}

.rag-info, .rag-demo {
  background: rgba(255, 255, 255, 0.1);
  border-radius: 20px;
  padding: 30px;
  margin-bottom: 30px;
  backdrop-filter: blur(10px);
}

.rag-info h2, .rag-demo h2 {
  color: #fff;
  margin-bottom: 20px;
  font-size: 2rem;
}

.rag-info p {
  font-size: 1.1rem;
  line-height: 1.6;
  margin-bottom: 30px;
}

.rag-features {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
  gap: 20px;
}

.feature-item {
  text-align: center;
  padding: 20px;
  background: rgba(255, 255, 255, 0.1);
  border-radius: 15px;
  backdrop-filter: blur(5px);
}

.feature-icon {
  font-size: 3rem;
  display: block;
  margin-bottom: 15px;
}

.feature-item h3 {
  margin-bottom: 10px;
  font-size: 1.3rem;
}

.demo-area {
  display: grid;
  grid-template-columns: 1fr 1fr;
  gap: 30px;
}

.input-area, .output-area {
  background: rgba(255, 255, 255, 0.1);
  border-radius: 15px;
  padding: 20px;
  backdrop-filter: blur(5px);
}

.input-area label {
  display: block;
  margin-bottom: 10px;
  font-weight: 600;
}

.input-area textarea {
  width: 100%;
  padding: 15px;
  border: none;
  border-radius: 10px;
  background: rgba(255, 255, 255, 0.9);
  color: #333;
  font-size: 1rem;
  resize: vertical;
  margin-bottom: 15px;
}

.output-area h3 {
  margin-bottom: 15px;
  color: #fff;
}

.answer-box {
  background: rgba(255, 255, 255, 0.9);
  color: #333;
  padding: 20px;
  border-radius: 10px;
  min-height: 200px;
  line-height: 1.6;
}

.rag-footer {
  text-align: center;
  margin-top: 30px;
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

/* 响应式设计 */
@media (max-width: 768px) {
  .rag-page {
    padding: 10px;
  }

  .rag-header h1 {
    font-size: 2rem;
  }

  .rag-content {
    padding: 0 10px;
  }

  .demo-area {
    grid-template-columns: 1fr;
    gap: 20px;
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

.rag-info, .rag-demo {
  animation: fadeIn 0.6s ease-out;
}
</style>
