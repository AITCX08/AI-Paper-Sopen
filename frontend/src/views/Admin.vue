<template>
  <div class="max-w-6xl mx-auto p-6 space-y-6">
    <div class="card">
      <h1 class="text-xl font-semibold mb-4">Admin Dashboard</h1>
      <div class="grid grid-cols-2 md:grid-cols-5 gap-4 text-sm">
        <Stat label="Users" :value="stats.user_count" />
        <Stat label="Tasks total" :value="stats.task_count" />
        <Stat label="Tasks done" :value="stats.task_done" />
        <Stat label="Tasks failed" :value="stats.task_failed" />
        <Stat label="Redeem codes" :value="stats.redeem_code_count" />
      </div>
    </div>

    <div class="card">
      <div class="flex items-center justify-between mb-3">
        <h2 class="text-lg font-semibold">Users</h2>
        <button @click="showCreateUser = !showCreateUser" class="btn-secondary text-sm">
          {{ showCreateUser ? 'Cancel' : '+ Create' }}
        </button>
      </div>
      <div v-if="showCreateUser" class="grid grid-cols-1 md:grid-cols-4 gap-2 mb-4">
        <input v-model="newUser.username" placeholder="username" class="input" />
        <input v-model="newUser.password" type="password" placeholder="password" class="input" />
        <input v-model.number="newUser.quota" type="number" placeholder="quota" class="input" />
        <button @click="createUser" class="btn-primary">Create</button>
      </div>

      <table class="w-full text-sm">
        <thead class="text-left text-gray-500 border-b border-gray-200">
          <tr>
            <th class="py-2">ID</th><th>Username</th><th>Role</th><th>Quota</th><th>Used</th><th>Created</th><th></th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="u in users" :key="u.id" class="border-b border-gray-100">
            <td class="py-2 text-gray-700">{{ u.id }}</td>
            <td>{{ u.username }}</td>
            <td>{{ u.is_admin ? 'Admin' : 'User' }}</td>
            <td>{{ u.quota?.toLocaleString() }}</td>
            <td>{{ u.total_used?.toLocaleString() }}</td>
            <td class="text-gray-500">{{ formatDate(u.created_at) }}</td>
            <td class="text-right space-x-2">
              <button @click="recharge(u)" class="text-blue-600 hover:underline">Recharge</button>
              <button v-if="!u.is_admin" @click="del(u)" class="text-red-600 hover:underline">Delete</button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <div class="card">
      <h2 class="text-lg font-semibold mb-3">Redeem codes</h2>
      <div class="grid grid-cols-1 md:grid-cols-4 gap-2 mb-4">
        <input v-model.number="genQuota" type="number" placeholder="quota per code" class="input" />
        <input v-model.number="genCount" type="number" placeholder="count" class="input" />
        <button @click="generate" class="btn-primary">Generate</button>
      </div>

      <table class="w-full text-sm">
        <thead class="text-left text-gray-500 border-b border-gray-200">
          <tr><th class="py-2">Code</th><th>Quota</th><th>Used by</th><th>Used at</th><th>Created</th></tr>
        </thead>
        <tbody>
          <tr v-for="c in codes" :key="c.id" class="border-b border-gray-100">
            <td class="py-2 font-mono">{{ c.code }}</td>
            <td>{{ c.quota }}</td>
            <td>{{ c.used_by || '-' }}</td>
            <td class="text-gray-500">{{ formatDate(c.used_at) || '-' }}</td>
            <td class="text-gray-500">{{ formatDate(c.created_at) }}</td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script setup>
import { h, onMounted, reactive, ref } from 'vue'
import api from '../api'

const Stat = (props) => h('div', { class: 'p-3 rounded bg-gray-50 border border-gray-200' }, [
  h('div', { class: 'text-gray-500 text-xs mb-1' }, props.label),
  h('div', { class: 'text-lg font-semibold' }, props.value ?? '-'),
])

const stats = reactive({})
const users = ref([])
const codes = ref([])
const showCreateUser = ref(false)
const newUser = reactive({ username: '', password: '', quota: 10000 })
const genQuota = ref(10000)
const genCount = ref(5)

async function loadAll() {
  const [s, u, c] = await Promise.all([
    api.get('/api/admin/stats'),
    api.get('/api/admin/users'),
    api.get('/api/admin/redeem-codes'),
  ])
  Object.assign(stats, s.data)
  users.value = u.data.items || []
  codes.value = c.data.items || []
}

async function createUser() {
  await api.post('/api/admin/users', newUser)
  newUser.username = ''
  newUser.password = ''
  newUser.quota = 10000
  showCreateUser.value = false
  loadAll()
}

async function recharge(u) {
  const amt = prompt(`Recharge for ${u.username} (characters):`, '10000')
  if (!amt) return
  await api.post(`/api/admin/users/${u.id}/recharge`, { amount: Number(amt) })
  loadAll()
}

async function del(u) {
  if (!confirm(`Delete user ${u.username}?`)) return
  await api.delete(`/api/admin/users/${u.id}`)
  loadAll()
}

async function generate() {
  await api.post('/api/admin/redeem-codes', { quota: genQuota.value, count: genCount.value })
  loadAll()
}

function formatDate(s) {
  if (!s) return ''
  return new Date(s).toLocaleString()
}

onMounted(loadAll)
</script>
