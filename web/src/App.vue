<script setup lang="ts">
import { computed, onMounted, onUnmounted, ref } from 'vue'
import Dialogue from './features/dialogue/Page.vue'
import Knowledge from './features/knowledge/Page.vue'
import AfterSales from './features/aftersales/Page.vue'
import Icon from './ui/Icon.vue'
const modules = {
  dialogue: {
    view: Dialogue,
    icon: 'chat',
    nav: '客服对话',
    en: 'CONVERSATIONS',
    title: '客服对话工作台',
    desc: '从一句提问开始，查询订单进度，或找到有据可循的政策答复。',
  },
  knowledge: {
    view: Knowledge,
    icon: 'book',
    nav: '知识检索',
    en: 'KNOWLEDGE',
    title: '知识检索工作台',
    desc: '沿着问题找到资料片段，核对每条答复的来源与版本。',
  },
  aftersales: {
    view: AfterSales,
    icon: 'box',
    nav: '订单物流',
    en: 'FULFILLMENT',
    title: '订单与物流工作台',
    desc: '按订单号核对实付金额、履约状态和最近一次物流进度。',
  },
} as const
type Key = keyof typeof modules
const fromHash = (): Key => {
  const id = location.hash.slice(1)
  return Object.hasOwn(modules, id) ? (id as Key) : 'dialogue'
}
const active = ref<Key>(fromHash()),
  page = computed(() => modules[active.value])
const sync = () => {
  active.value = fromHash()
}
onMounted(() => window.addEventListener('hashchange', sync))
onUnmounted(() => window.removeEventListener('hashchange', sync))
</script>
<template>
  <a class="skip" href="#main" @click.prevent="($refs.content as HTMLElement)?.focus()"
    >跳到工作区</a
  >
  <div class="layout">
    <aside class="side">
      <div class="brand">
        <img src="/mark.svg" alt="" />
        <div><b>栈台</b><span>DESKLINE</span></div>
      </div>
      <div class="nav-label eyebrow">WORKSPACE <i>/</i> 导航</div>
      <nav aria-label="工作区导航">
        <a
          v-for="(m, k, i) in modules"
          :key="k"
          :href="'#' + k"
          :class="{ selected: active === k }"
          :aria-current="active === k ? 'page' : undefined"
          ><Icon :name="m.icon" /><span>{{ m.nav }}</span
          ><small>0{{ i + 1 }}</small></a
        >
      </nav>
      <div class="side-foot">
        <span class="avatar"><Icon name="user" /></span>
        <div><b>演示买家</b><small>本地工作空间</small></div>
      </div>
    </aside>
    <main id="main" ref="content" tabindex="-1">
      <div class="crumb">
        <span
          ><Icon name="panel" :size="15" /> 工作空间 <i>/</i> <b>{{ page.nav }}</b></span
        ><span class="mode"><i></i>模拟环境</span>
      </div>
      <div class="hero">
        <div>
          <div class="hero-kicker"><i></i> SERVICE DESK <span>/</span> {{ page.en }}</div>
          <h1>{{ page.title }}</h1>
          <p>{{ page.desc }}</p>
        </div>
        <img src="/dispatch.svg" alt="" class="hero-art" />
      </div>
      <div class="work-grid">
        <KeepAlive><component :is="page.view" /></KeepAlive>
        <aside class="notes" aria-label="工作区参考">
          <div class="note-head">
            <span class="eyebrow">FIELD NOTES</span><Icon name="list" :size="16" />
          </div>
          <h2>联调手册</h2>
          <p class="muted">当前工作区的可用数据与边界。</p>
          <div class="note-row">
            <span class="note-icon"><Icon name="tag" /></span>
            <div><b>示例订单</b><code>DEMO-1001</code><small>演示买家 · 陶瓷杯</small></div>
          </div>
          <div class="note-row">
            <span class="note-icon amber"><Icon name="book" /></span>
            <div><b>政策资料</b><code>POL-SHIP-01</code><small>配送政策 · 版本 1</small></div>
          </div>
          <div class="note-bottom">
            <Icon name="shield" />
            <p>只读业务工具<br /><small>不连接真实支付，不提交退款。</small></p>
          </div>
        </aside>
      </div>
      <footer>
        <span>栈台 <i>/</i> 客服与售后智能体</span><span>DEVELOPMENT EDITION</span>
      </footer>
    </main>
  </div>
</template>
