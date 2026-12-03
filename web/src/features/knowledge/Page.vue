<script setup lang="ts">
import { ref } from 'vue'
import { api, explain } from '../../api'
import PanelTitle from '../../ui/PanelTitle.vue'
import Icon from '../../ui/Icon.vue'
interface Hit {
  source: string
  version: number
  snippet: string
  score: number
}
const q = ref('陶瓷杯包邮吗？'),
  product = ref(''),
  category = ref(''),
  hits = ref<Hit[]>(),
  error = ref(''),
  busy = ref(false)
async function run() {
  if (busy.value || !q.value.trim()) return
  busy.value = true
  error.value = ''
  hits.value = undefined
  try {
    hits.value = (
      await api<{ hits: Hit[] }>('/knowledge/search', 'POST', {
        query: q.value.trim(),
        product: product.value.trim() || null,
        category: category.value.trim() || null,
      })
    ).hits
  } catch (e) {
    error.value = explain(e)
  } finally {
    busy.value = false
  }
}
</script>
<template>
  <section class="panel">
    <PanelTitle label="02 / KNOWLEDGE" title="检索调试"
      ><span class="chip">关键词基线</span></PanelTitle
    >
    <div class="panel-body">
      <form @submit.prevent="run">
        <label for="query">检索问题</label>
        <div class="input-row">
          <input
            id="query"
            v-model="q"
            maxlength="1000"
            placeholder="例如：陶瓷杯包邮吗？"
          /><button class="btn primary" :disabled="busy || !q.trim()">
            <Icon name="search" />{{ busy ? '检索中…' : '检索' }}
          </button>
        </div>
        <details class="filters">
          <summary>筛选条件（可选）</summary>
          <div class="fields">
            <label>商品编码<input v-model="product" placeholder="例如 MUG" /></label
            ><label>资料类目<input v-model="category" placeholder="例如 配送" /></label>
          </div>
        </details>
      </form>
      <div v-if="error" class="error" role="alert">{{ error }}</div>
      <div aria-live="polite">
        <div class="result-label eyebrow">EVIDENCE <span> / 检索结果</span></div>
        <div v-if="hits?.length">
          <article v-for="h in hits" :key="h.source" class="hit">
            <div class="hit-top">
              <code>{{ h.source }}</code><span class="chip">v{{ h.version }}</span>
            </div>
            <p>{{ h.snippet }}</p>
            <small>关键词命中分 · {{ h.score }}</small>
          </article>
        </div>
        <div v-else class="empty">
          <Icon name="book" :size="24" /><b>{{
            busy ? '正在检索…' : hits ? '没有匹配的资料' : '等待检索'
          }}</b
          ><span>{{
            hits ? '试试「包邮」，或放宽筛选条件。' : '提交问题后，这里会展示命中片段、来源和版本。'
          }}</span>
        </div>
      </div>
    </div>
  </section>
</template>
