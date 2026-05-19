<template>
  <div class="min-h-screen flex flex-col">
    <header v-if="auth.isLoggedIn" class="bg-white border-b border-gray-200">
      <div class="max-w-5xl mx-auto px-6 py-3 flex items-center justify-between">
        <router-link to="/" class="font-semibold text-lg text-gray-800">AI Paper Rewrite</router-link>
        <nav class="flex items-center gap-4 text-sm">
          <router-link to="/rewrite" class="text-gray-600 hover:text-blue-600">Rewrite</router-link>
          <router-link to="/history" class="text-gray-600 hover:text-blue-600">History</router-link>
          <router-link to="/profile" class="text-gray-600 hover:text-blue-600">Profile</router-link>
          <router-link v-if="auth.isAdmin" to="/admin" class="text-gray-600 hover:text-blue-600">Admin</router-link>
          <span class="text-gray-400">|</span>
          <span class="text-gray-500">{{ auth.user?.username }}</span>
          <button @click="logout" class="text-gray-500 hover:text-red-600">Logout</button>
        </nav>
      </div>
    </header>
    <main class="flex-1">
      <router-view />
    </main>
  </div>
</template>

<script setup>
import { useRouter } from 'vue-router'
import { useAuthStore } from './store/auth'

const auth = useAuthStore()
const router = useRouter()

function logout() {
  auth.logout()
  router.push('/login')
}
</script>
