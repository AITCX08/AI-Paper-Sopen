<template>
  <div class="max-w-3xl mx-auto p-6 space-y-6">
    <div class="card">
      <h1 class="text-xl font-semibold mb-4">Profile</h1>
      <div class="grid grid-cols-2 gap-4 text-sm">
        <div><div class="text-gray-500">Username</div><div>{{ auth.user?.username }}</div></div>
        <div><div class="text-gray-500">Role</div><div>{{ auth.user?.is_admin ? 'Admin' : 'User' }}</div></div>
        <div><div class="text-gray-500">Remaining quota</div><div>{{ auth.user?.quota?.toLocaleString() }}</div></div>
        <div><div class="text-gray-500">Total used</div><div>{{ auth.user?.total_used?.toLocaleString() }}</div></div>
      </div>
      <div class="mt-4">
        <router-link to="/change-password" class="text-blue-600 hover:underline text-sm">Change password →</router-link>
      </div>
    </div>

    <div class="card">
      <h2 class="text-lg font-semibold mb-3">Redeem a code</h2>
      <div class="flex gap-2">
        <input v-model="code" placeholder="Enter redemption code" class="input" />
        <button @click="redeem" :disabled="!code.trim() || redeeming" class="btn-primary">
          {{ redeeming ? '...' : 'Redeem' }}
        </button>
      </div>
      <p v-if="msg" :class="msgClass" class="text-sm mt-2">{{ msg }}</p>
    </div>
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import api from '../api'
import { useAuthStore } from '../store/auth'

const auth = useAuthStore()
const code = ref('')
const msg = ref('')
const msgClass = ref('text-gray-600')
const redeeming = ref(false)

onMounted(async () => { try { await auth.refreshMe() } catch {} })

async function redeem() {
  msg.value = ''
  redeeming.value = true
  try {
    const { data } = await api.post('/api/user/redeem', { code: code.value.trim() })
    msgClass.value = 'text-green-600'
    msg.value = data.message
    if (data.user) {
      auth.user = data.user
      localStorage.setItem('user', JSON.stringify(data.user))
    }
    code.value = ''
  } catch (err) {
    msgClass.value = 'text-red-600'
    msg.value = err.response?.data?.message || 'Redeem failed.'
  } finally {
    redeeming.value = false
  }
}
</script>
