<script setup lang="ts">
import { nextTick, onMounted, ref } from 'vue'
import { api, explain } from '../../api'
import Icon from '../../ui/Icon.vue'
import PanelTitle from '../../ui/PanelTitle.vue'
interface Message {
  role: 'user' | 'assistant'
  content: string
}
const key = 'demo-chat-v1',
  id = ref(sessionStorage.getItem(key) || ''),
  messages = ref<Message[]>([])
const draft = ref(''),
  busy = ref(false),
  error = ref(''),
  log = ref<HTMLElement>(),
  input = ref<HTMLTextAreaElement>()
const examples = [
  { icon: 'truck', title: '查询物流', text: '查物流' },
  { icon: 'book', title: '咨询运费', text: '陶瓷杯包邮吗？' },
] as const
async function create() {
  const chat = await api<{ id: string }>('/sessions', 'POST')
  id.value = chat.id
  sessionStorage.setItem(key, id.value)
  messages.value = []
}
async function scrollEnd() {
  await nextTick()
  if (log.value) log.value.scrollTop = log.value.scrollHeight
}
async function history() {
  messages.value = await api<Message[]>('/sessions/' + id.value + '/messages')
  await scrollEnd()
}
async function act(fn: () => Promise<void>) {
  if (busy.value) return
  busy.value = true
  error.value = ''
  try {
    await fn()
  } catch (e) {
    error.value = explain(e)
  } finally {
    busy.value = false
  }
}
async function send(value = draft.value) {
  const text = value.trim()
  if (!text || busy.value) return
  draft.value = text
  await act(async () => {
    if (!id.value) await create()
    const msg = await api<Message>('/sessions/' + id.value + '/messages', 'POST', { text })
    messages.value.push({ role: 'user', content: text }, msg)
    draft.value = ''
    await scrollEnd()
  })
  await nextTick()
  input.value?.focus()
}
function enter(e: KeyboardEvent) {
  if (!e.isComposing && e.keyCode !== 229 && !e.shiftKey) {
    e.preventDefault()
    void send()
  }
}
onMounted(() => {
  if (id.value) void act(history)
})
</script>
<template>
  <section class="panel chat-panel">
    <PanelTitle label="01 / CONVERSATION" title="会话控制台"
      ><button
        class="btn subtle"
        :disabled="busy"
        @click="
          act(async () => {
            await create()
            draft = ''
          })
        "
      >
        <Icon name="plus" :size="15" />新会话</button
      ><button
        class="btn square"
        title="刷新记录"
        aria-label="刷新记录"
        :disabled="!id || busy"
        @click="act(history)"
      >
        <Icon name="refresh" :size="15" /></button
    ></PanelTitle>
    <div v-if="!messages.length" class="welcome">
      <div class="assistant-badge"><Icon name="spark" :size="25" /></div>
      <div class="eyebrow">DESK ASSISTANT</div>
      <h3>{{ busy ? '正在连接会话…' : '有什么可以帮你？' }}</h3>
      <p>选择一个常见问题，或直接输入你的诉求。</p>
      <div class="suggest">
        <button v-for="s in examples" :key="s.title" :disabled="busy" @click="send(s.text)">
          <Icon :name="s.icon" />{{ s.title }}<Icon name="arrow" :size="14" />
        </button>
      </div>
    </div>
    <ol v-else ref="log" class="transcript" aria-label="对话记录" aria-live="polite">
      <li v-for="(m, i) in messages" :key="i" :class="m.role">
        <span class="sender">{{ m.role === 'user' ? '我' : '栈台助手' }}</span>
        <p>{{ m.content }}</p>
      </li>
    </ol>
    <div class="composer-wrap">
      <div v-if="error" class="error" role="alert">{{ error }}。可刷新记录或新建会话。</div>
      <form class="composer" @submit.prevent="send()">
        <textarea
          ref="input"
          v-model="draft"
          aria-label="客服消息"
          maxlength="1000"
          rows="2"
          placeholder="输入问题、订单号，或补充上一轮的信息…"
          :disabled="busy"
          @keydown.enter="enter"
        />
        <div class="compose-bottom">
          <small><Icon name="return" :size="14" /> Enter 发送 · Shift + Enter 换行</small
          ><button class="btn primary" :disabled="busy || !draft.trim()">
            {{ busy ? '处理中…' : '发送' }}<Icon name="send" :size="15" />
          </button>
        </div>
      </form>
    </div>
  </section>
</template>
