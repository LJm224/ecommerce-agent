<script setup lang="ts">
import { ref } from 'vue'
import { api, explain } from '../../api'
import PanelTitle from '../../ui/PanelTitle.vue'
import Icon from '../../ui/Icon.vue'
interface Order {
  order_id: string
  product: string
  status: string
  paid_fen: number
}
const id = ref('DEMO-1001'),
  order = ref<Order>(),
  progress = ref(''),
  error = ref(''),
  busy = ref(false)
async function run() {
  if (busy.value || !id.value.trim()) return
  busy.value = true
  error.value = ''
  order.value = undefined
  try {
    const route = '/orders/' + encodeURIComponent(id.value.trim().toUpperCase())
    const [o, l] = await Promise.all([
      api<Order>(route),
      api<{ progress: string }>(route + '/logistics'),
    ])
    order.value = o
    progress.value = l.progress
  } catch (e) {
    error.value = explain(e)
  } finally {
    busy.value = false
  }
}
</script>
<template>
  <section class="panel">
    <PanelTitle label="03 / FULFILLMENT" title="订单查询"
      ><span class="chip">买家视角</span></PanelTitle
    >
    <div class="panel-body">
      <form @submit.prevent="run">
        <label for="order-id">订单号</label>
        <div class="input-row">
          <input id="order-id" v-model="id" placeholder="DEMO-1001" maxlength="32" /><button
            class="btn primary"
            :disabled="busy || !id.trim()"
          >
            <Icon name="search" />{{ busy ? '查询中…' : '查询' }}
          </button>
        </div>
        <small class="helper">仅返回当前演示买家有权查看的记录。</small>
      </form>
      <div v-if="error" class="error" role="alert">{{ error }}</div>
      <div aria-live="polite">
        <div class="result-label eyebrow">ORDER FILE <span>/ 订单档案</span></div>
        <article v-if="order" class="order-file">
          <div class="hit-top">
            <code>{{ order.order_id }}</code><span class="chip">{{ order.status }}</span>
          </div>
          <h3>{{ order.product }}</h3>
          <p>
            实付金额 <strong>¥{{ (order.paid_fen / 100).toFixed(2) }}</strong>
          </p>
          <div class="tracking">
            <Icon name="truck" />
            <div>
              <b>最新物流</b>
              <p>{{ progress }}</p>
            </div>
          </div>
        </article>
        <div v-else class="empty">
          <Icon name="box" :size="26" /><b>{{ busy ? '正在查询…' : '等待查询订单' }}</b
          ><span>输入订单号，查看商品、实付金额和物流进度。</span>
        </div>
      </div>
    </div>
  </section>
</template>
