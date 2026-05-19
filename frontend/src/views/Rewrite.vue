<template>
  <div class="max-w-4xl mx-auto p-6">
    <div class="card">
      <h1 class="text-xl font-semibold mb-4">New Rewrite Task</h1>

      <div class="grid grid-cols-1 md:grid-cols-2 gap-4 mb-4">
        <div>
          <label class="block text-sm text-gray-700 mb-1">Engine</label>
          <select v-model="provider" class="input">
            <option v-for="p in providers" :key="p.name" :value="p.name">{{ p.display_name }}</option>
          </select>
          <p v-if="providers.length === 0" class="text-xs text-red-500 mt-1">No engines configured yet.</p>
        </div>
        <div>
          <label class="block text-sm text-gray-700 mb-1">Mode</label>
          <select v-model="mode" class="input">
            <option value="mild">Mild — polish only</option>
            <option value="standard">Standard — paraphrase</option>
            <option value="aggressive">Aggressive — restructure</option>
          </select>
        </div>
      </div>

      <label class="block text-sm text-gray-700 mb-1">Text to rewrite</label>
      <textarea
        v-model="text"
        rows="10"
        class="input font-mono"
        placeholder="Paste the text you want to rewrite here..."
      />
      <div class="flex items-center justify-between text-sm text-gray-500 mt-2">
        <span>{{ text.length }} characters</span>
        <span>Quota: {{ auth.user?.quota?.toLocaleString() || 0 }}</span>
      </div>

      <p v-if="error" class="text-sm text-red-600 mt-3">{{ error }}</p>

      <div class="mt-4 flex gap-3">
        <button @click="submit" :disabled="loading || !text.trim() || providers.length === 0" class="btn-primary">
          {{ loading ? 'Rewriting...' : 'Submit' }}
        </button>
        <button @click="reset" type="button" class="btn-secondary">Clear</button>
      </div>

      <div v-if="result" class="mt-6">
        <h2 class="text-lg font-medium mb-2">Result</h2>
        <pre class="whitespace-pre-wrap font-mono text-sm bg-gray-50 border border-gray-200 rounded p-3">{{ result }}</pre>
      </div>
    </div>
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import api from '../api'
import { useAuthStore } from '../store/auth'

const auth = useAuthStore()
const providers = ref([])
const provider = ref('')
const mode = ref('standard')
const text = ref('')
const loading = ref(false)
const result = ref('')
const error = ref('')

onMounted(async () => {
  try {
    const { data } = await api.get('/api/rewrite/providers')
    providers.value = data.providers || []
    if (providers.value.length) provider.value = providers.value[0].name
  } catch {}
  try { await auth.refreshMe() } catch {}
})

async function submit() {
  error.value = ''
  result.value = ''
  loading.value = true
  try {
    const { data } = await api.post('/api/rewrite/submit', {
      text: text.value,
      provider: provider.value,
      mode: mode.value,
    })
    if (data.task?.status === 'done') {
      result.value = data.task.rewritten_text
    } else {
      error.value = data.task?.error_message || 'Task failed.'
    }
    if (data.user) {
      auth.user = data.user
      localStorage.setItem('user', JSON.stringify(data.user))
    }
  } catch (err) {
    error.value = err.response?.data?.message || 'Submit failed.'
  } finally {
    loading.value = false
  }
}

function reset() {
  text.value = ''
  result.value = ''
  error.value = ''
}
</script>
