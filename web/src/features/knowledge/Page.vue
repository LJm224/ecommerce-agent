<script setup lang="ts">
import {ref} from 'vue'
import {api,explain} from '../../api'
interface Hit {source:string; version:number; snippet:string; score:number}
const q=ref('陶瓷杯包邮吗？'), hits=ref<Hit[]>(), error=ref(''), busy=ref(false)
async function run(){busy.value=true;error.value='';hits.value=undefined;try{hits.value=(await api<{hits:Hit[]}>('/knowledge/search','POST',{query:q.value})).hits}catch(e){error.value=explain(e)}finally{busy.value=false}}
</script>
<template><h2>知识检索调试</h2><p>当前使用关键词基线，可试试「包邮」或「运费」。</p><form @submit.prevent="run"><el-input v-model="q" aria-label="检索问题"/><el-button native-type="submit" :loading="busy">检索</el-button></form><p role="alert">{{error}}</p><ul><li v-for="h in hits" :key="h.source">{{h.snippet}}<br><small>{{h.source}} · v{{h.version}} · 关键词分 {{h.score}}</small></li></ul><p v-if="hits?.length===0">未命中资料。</p></template>
