<script setup lang="ts">
import {ref} from 'vue'
import Dialogue from './features/dialogue/Page.vue'
import Knowledge from './features/knowledge/Page.vue'
import AfterSales from './features/aftersales/Page.vue'
const pages={'客服对话':Dialogue,'检索调试':Knowledge,'订单与物流':AfterSales}
const active=ref<keyof typeof pages>('客服对话')
</script>
<template><main><header><small>单商家模拟环境 · 开发联调</small><h1>电商客服工作台</h1><p>查资料、看物流，核对每一次答复的依据。</p></header>
<nav aria-label="模块"><el-button v-for="(_,key) in pages" :key="key" :type="active===key?'primary':'default'" @click="active=key">{{key}}</el-button></nav>
<section><KeepAlive><component :is="pages[active]"/></KeepAlive></section><footer>使用模拟数据，不连接真实支付或退款服务。</footer></main></template>
<style>body{margin:0;background:#f2f5f7;color:#173343;font:16px/1.6 system-ui,sans-serif}main{max-width:750px;margin:auto;padding:5vh 20px}header small,footer{color:#4f6b77}h1{margin:6px 0}nav,form{display:flex;gap:8px;align-items:center;flex-wrap:wrap}form .el-input{flex:1;min-width:160px}section{padding:24px;background:white;border:1px solid #d4dfe2;border-radius:12px;margin:20px 0}h2{margin-top:0}li{margin:.6em 0}footer{font-size:14px}[role=alert]{color:#a32527}</style>
