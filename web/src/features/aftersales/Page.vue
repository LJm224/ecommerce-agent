<script setup lang="ts">
import {ref} from 'vue'
import {api,explain} from '../../api'
interface Order {order_id:string; product:string; status:string; paid_fen:number}
const id=ref('DEMO-1001'), result=ref<Order>(), progress=ref(''), error=ref(''), busy=ref(false)
async function run(){busy.value=true; error.value=''; result.value=undefined;try{const route='/orders/'+encodeURIComponent(id.value.trim());const [o,l]=await Promise.all([api<Order>(route),api<{progress:string}>(route+'/logistics')]);result.value=o;progress.value=l.progress}catch(e){error.value=explain(e)}finally{busy.value=false}}
</script>
<template><h2>订单与模拟物流</h2><p>演示买家的订单为 DEMO-1001。</p><form @submit.prevent="run"><el-input v-model="id" aria-label="订单号"/><el-button native-type="submit" :loading="busy">查询</el-button></form><p role="alert">{{error}}</p><dl v-if="result"><dt>{{result.order_id}} · {{result.product}}</dt><dd>{{result.status}} · 实付 ¥{{(result.paid_fen/100).toFixed(2)}}</dd><dd>{{progress}}</dd></dl></template>
