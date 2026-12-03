<script setup lang="ts">
import {ref,onMounted} from 'vue'
import {api,explain} from '../../api'
interface Msg {role:'assistant'|'user'; content:string}
const key='demo-chat-v1', id=ref(sessionStorage.getItem(key)||''), msgs=ref<Msg[]>([]), text=ref(''), busy=ref(false), error=ref('')
async function history(){msgs.value=await api<Msg[]>('/sessions/'+id.value+'/messages')}
async function act(fn:()=>Promise<void>){if(busy.value)return;busy.value=true;error.value='';try{await fn()}catch(e){error.value=explain(e)}finally{busy.value=false}}
async function create(){id.value=(await api<{id:string}>('/sessions','POST')).id; sessionStorage.setItem(key,id.value);msgs.value=[]}
async function send(){if(!text.value.trim())return;await act(async()=>{if(!id.value)await create();await api('/sessions/'+id.value+'/messages','POST',{text:text.value});text.value='';await history()})}
onMounted(()=>{if(id.value)void act(history)})
</script>
<template><h2>客服对话</h2><p>试试「查物流」，再回复「DEMO-1001」；或问「包邮吗」。</p><el-button size="small" :disabled="busy" @click="act(create)">新会话</el-button><el-button v-if="id" size="small" :disabled="busy" @click="act(history)">刷新记录</el-button><ol aria-live="polite"><li v-for="(m,i) in msgs" :key="i"><b>{{m.role==='assistant'?'客服':'我'}}：</b>{{m.content}}</li></ol><form @submit.prevent="send"><el-input v-model="text" maxlength="1000" aria-label="客服消息" placeholder="输入问题或补充订单号"/><el-button native-type="submit" :loading="busy">发送</el-button></form><p role="alert">{{error}}</p></template>
