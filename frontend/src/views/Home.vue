<template>
  <div class="max-w-5xl mx-auto p-6">
    <div class="card">
      <h1 class="text-2xl font-semibold mb-2">Welcome, {{ auth.user?.username }}</h1>
      <p class="text-gray-500">Start a new rewrite, browse your history, or top up your quota.</p>

      <div class="grid grid-cols-1 md:grid-cols-3 gap-4 mt-6">
        <router-link to="/rewrite" class="block p-5 rounded-lg border border-gray-200 hover:border-blue-400 hover:shadow-sm transition">
          <div class="text-lg font-medium mb-1">New Rewrite</div>
          <div class="text-sm text-gray-500">Paste your text and pick an engine.</div>
        </router-link>
        <router-link to="/history" class="block p-5 rounded-lg border border-gray-200 hover:border-blue-400 hover:shadow-sm transition">
          <div class="text-lg font-medium mb-1">History</div>
          <div class="text-sm text-gray-500">Review your previous tasks.</div>
        </router-link>
        <router-link to="/profile" class="block p-5 rounded-lg border border-gray-200 hover:border-blue-400 hover:shadow-sm transition">
          <div class="text-lg font-medium mb-1">Profile</div>
          <div class="text-sm text-gray-500">Manage account and quota.</div>
        </router-link>
      </div>

      <div class="mt-8 p-4 rounded-md bg-blue-50 text-sm text-blue-900">
        <span class="font-medium">Remaining quota:</span> {{ auth.user?.quota?.toLocaleString() || 0 }} characters
      </div>
    </div>
  </div>
</template>

<script setup>
import { onMounted } from 'vue'
import { useAuthStore } from '../store/auth'

const auth = useAuthStore()

onMounted(async () => {
  try { await auth.refreshMe() } catch {}
})
</script>
