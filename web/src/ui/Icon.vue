<script setup lang="ts">
const paths = {
  chat: 'M4 5h16v11H9l-5 4V5zm4 4h8m-8 3h5',
  book: 'M3 5c4-1 7 0 9 2 2-2 5-3 9-2v13c-4-1-7 0-9 2-2-2-5-3-9-2zm9 2v13',
  box: 'm12 3 9 5-9 5-9-5 9-5zm-9 5v9l9 5 9-5V8m-9 5v9m-4-17 9 5',
  arrow: 'M5 12h14m-6-6 6 6-6 6',
  send: 'M12 19V5m-6 6 6-6 6 6',
  plus: 'M12 5v14m-7-7h14',
  refresh: 'M20 11a8 8 0 1 0-2 7m2-14v7h-7',
  search: 'M16 16l5 5M18 10a8 8 0 1 1-16 0 8 8 0 0 1 16 0',
  leaf: 'M4 18C1 8 9 4 20 4c1 12-6 17-13 14m-3 3 10-11',
  shield: 'm12 2 8 4v6c0 4-3 8-8 10-5-2-8-6-8-10V6zm-4 10 3 3 5-6',
  truck:
    'M2 6h12v10H2zm12 4h4l4 4v2h-8M7 18a2 2 0 1 0-4 0 2 2 0 0 0 4 0zm13 0a2 2 0 1 0-4 0 2 2 0 0 0 4 0z',
  tag: 'M3 4h9l9 9-8 8-10-10zm5 4h.01',
  list: 'M8 6h13M8 12h13M8 18h13M3 6h.01M3 12h.01M3 18h.01',
  spark: 'm12 3 2.1 6.9L21 12l-6.9 2.1L12 21l-2.1-6.9L3 12l6.9-2.1z',
  info: 'M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0zm-9-1v5m0-9h.01',
  monitor: 'M3 4h18v13H3zm5 17h8m-4-4v4',
  panel: 'M3 4h18v16H3zm6 0v16',
  return: 'M20 6v7H5m5-5-5 5 5 5',
  user: 'M15 8a3 3 0 1 1-6 0 3 3 0 0 1 6 0zM5 20v-2a7 7 0 0 1 14 0v2',
} as const
defineProps<{ name: keyof typeof paths; size?: number }>()
</script>
<template>
  <svg
    :width="size || 18"
    :height="size || 18"
    viewBox="0 0 24 24"
    fill="none"
    stroke="currentColor"
    stroke-width="1.6"
    stroke-linecap="round"
    stroke-linejoin="round"
    aria-hidden="true"
  >
    <path :d="paths[name]" />
  </svg>
</template>
