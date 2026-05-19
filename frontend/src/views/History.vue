<template>
  <div class="max-w-5xl mx-auto p-6">
    <div class="card">
      <h1 class="text-xl font-semibold mb-4">History</h1>

      <div v-if="loading" class="text-gray-500">Loading...</div>
      <div v-else-if="items.length === 0" class="text-gray-500">No tasks yet. <router-link to="/rewrite" class="text-blue-600 hover:underline">Submit one</router-link>.</div>

      <table v-else class="w-full text-sm">
        <thead class="text-left text-gray-500 border-b border-gray-200">
          <tr>
            <th class="py-2">ID</th>
            <th>Engine</th>
            <th>Mode</th>
            <th>Chars</th>
            <th>Status</th>
            <th>Created</th>
            <th></th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="t in items" :key="t.id" class="border-b border-gray-100">
            <td class="py-2 text-gray-700">#{{ t.id }}</td>
            <td>{{ t.provider }}</td>
            <td>{{ t.mode }}</td>
            <td>{{ t.char_count }}</td>
            <td>
              <span :class="statusClass(t.status)">{{ t.status }}</span>
            </td>
            <td class="text-gray-500">{{ formatDate(t.created_at) }}</td>
            <td class="text-right">
              <router-link :to="`/history/${t.id}`" class="text-blue-600 hover:underline">View</router-link>
            </td>
          </tr>
        </tbody>
      </table>

      <div v-if="pages > 1" class="mt-4 flex items-center justify-center gap-2 text-sm">
        <button :disabled="page <= 1" @click="load(page - 1)" class="btn-secondary">Prev</button>
        <span class="text-gray-500">Page {{ page }} / {{ pages }}</span>
        <button :disabled="page >= pages" @click="load(page + 1)" class="btn-secondary">Next</button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import api from '../api'

const items = ref([])
const page = ref(1)
const pages = ref(1)
const loading = ref(true)

async function load(p = 1) {
  loading.value = true
  try {
    const { data } = await api.get('/api/rewrite/tasks', { params: { page: p, per_page: 20 } })
    items.value = data.items || []
    page.value = data.page
    pages.value = data.pages
  } finally {
    loading.value = false
  }
}

function statusClass(s) {
  if (s === 'done') return 'text-green-600'
  if (s === 'failed') return 'text-red-600'
  if (s === 'running') return 'text-blue-600'
  return 'text-gray-500'
}

function formatDate(s) {
  if (!s) return ''
  return new Date(s).toLocaleString()
}

onMounted(() => load(1))
</script>
