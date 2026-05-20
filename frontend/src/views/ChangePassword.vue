<template>
  <div class="max-w-md mx-auto p-6">
    <div class="card">
      <h1 class="text-xl font-semibold mb-4">Change Password</h1>
      <form @submit.prevent="submit" class="space-y-4">
        <div>
          <label class="block text-sm text-gray-700 mb-1">Current password</label>
          <input v-model="oldPwd" type="password" required class="input" />
        </div>
        <div>
          <label class="block text-sm text-gray-700 mb-1">New password</label>
          <input v-model="newPwd" type="password" required class="input" />
        </div>
        <p v-if="msg" :class="msgClass" class="text-sm">{{ msg }}</p>
        <button type="submit" :disabled="busy" class="btn-primary w-full">
          {{ busy ? 'Updating...' : 'Update' }}
        </button>
      </form>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import api from '../api'

const oldPwd = ref('')
const newPwd = ref('')
const msg = ref('')
const msgClass = ref('text-gray-600')
const busy = ref(false)

async function submit() {
  msg.value = ''
  busy.value = true
  try {
    const { data } = await api.post('/api/user/change-password', {
      old_password: oldPwd.value,
      new_password: newPwd.value,
    })
    msgClass.value = 'text-green-600'
    msg.value = data.message
    oldPwd.value = ''
    newPwd.value = ''
  } catch (err) {
    msgClass.value = 'text-red-600'
    msg.value = err.response?.data?.message || 'Update failed.'
  } finally {
    busy.value = false
  }
}
</script>
