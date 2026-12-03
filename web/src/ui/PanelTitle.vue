<script setup lang="ts">
defineProps<{ label: string; title: string }>()
</script>
<template>
  <header class="panel-head">
    <div>
      <div class="eyebrow">{{ label }}</div>
      <h2>{{ title }}</h2>
    </div>
    <div class="head-actions"><slot /></div>
  </header>
</template>
