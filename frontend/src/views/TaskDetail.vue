<template>
  <div class="max-w-5xl mx-auto p-6">
    <div class="card">
      <div class="flex items-center justify-between mb-4">
        <h1 class="text-xl font-semibold">Task #{{ task?.id }}</h1>
        <router-link to="/history" class="text-sm text-blue-600 hover:underline">Back to history</router-link>
      </div>

      <div v-if="loading" class="text-gray-500">Loading...</div>
      <div v-else-if="!task" class="text-gray-500">Task not found.</div>
      <div v-else>
        <div class="grid grid-cols-2 md:grid-cols-4 gap-4 text-sm mb-6">
          <div><div class="text-gray-500">Engine</div><div>{{ task.provider }}</div></div>
          <div><div class="text-gray-500">Mode</div><div>{{ task.mode }}</div></div>
          <div><div class="text-gray-500">Status</div><div>{{ task.status }}</div></div>
          <div><div class="text-gray-500">Characters</div><div>{{ task.char_count }}</div></div>
        </div>

        <div v-if="task.error_message" class="mb-4 p-3 rounded bg-red-50 text-red-700 text-sm">
          {{ task.error_message }}
        </div>

        <div class="grid grid-cols-1 md:grid-cols-2 gap-4">
          <div>
            <h2 class="text-sm font-medium text-gray-700 mb-2">Original</h2>
            <pre class="whitespace-pre-wrap font-mono text-sm bg-gray-50 border border-gray-200 rounded p-3 max-h-96 overflow-auto">{{ task.original_text }}</pre>
          </div>
          <div>
            <h2 class="text-sm font-medium text-gray-700 mb-2">Rewritten</h2>
            <pre class="whitespace-pre-wrap font-mono text-sm bg-gray-50 border border-gray-200 rounded p-3 max-h-96 overflow-auto">{{ task.rewritten_text || '(empty)' }}</pre>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import { useRoute } from 'vue-router'
import api from '../api'

const route = useRoute()
const task = ref(null)
const loading = ref(true)

onMounted(async () => {
  try {
    const { data } = await api.get(`/api/rewrite/tasks/${route.params.id}`)
    task.value = data
  } finally {
    loading.value = false
  }
})
</script>
