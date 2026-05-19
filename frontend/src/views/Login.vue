<template>
  <div class="min-h-screen flex items-center justify-center px-4">
    <div class="card w-full max-w-md">
      <h1 class="text-2xl font-semibold mb-1">AI Paper Rewrite</h1>
      <p class="text-gray-500 text-sm mb-6">{{ mode === 'login' ? 'Sign in to your account' : 'Create a new account' }}</p>

      <form @submit.prevent="submit" class="space-y-4">
        <div>
          <label class="block text-sm text-gray-700 mb-1">Username</label>
          <input v-model="username" type="text" autocomplete="username" required class="input" />
        </div>
        <div>
          <label class="block text-sm text-gray-700 mb-1">Password</label>
          <input v-model="password" type="password" autocomplete="current-password" required class="input" />
        </div>
        <p v-if="error" class="text-sm text-red-600">{{ error }}</p>
        <button type="submit" :disabled="loading" class="btn-primary w-full">
          {{ loading ? 'Please wait...' : (mode === 'login' ? 'Sign in' : 'Create account') }}
        </button>
      </form>

      <p class="text-sm text-gray-500 mt-6 text-center">
        <template v-if="mode === 'login'">
          Don't have an account?
          <a href="#" @click.prevent="mode = 'register'" class="text-blue-600 hover:underline">Register</a>
        </template>
        <template v-else>
          Already registered?
          <a href="#" @click.prevent="mode = 'login'" class="text-blue-600 hover:underline">Sign in</a>
        </template>
      </p>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../store/auth'

const auth = useAuthStore()
const router = useRouter()

const mode = ref('login')
const username = ref('')
const password = ref('')
const error = ref('')
const loading = ref(false)

async function submit() {
  error.value = ''
  loading.value = true
  try {
    if (mode.value === 'login') {
      await auth.login(username.value.trim(), password.value)
    } else {
      await auth.register(username.value.trim(), password.value)
    }
    router.push('/')
  } catch (err) {
    error.value = err.response?.data?.message || 'Something went wrong.'
  } finally {
    loading.value = false
  }
}
</script>
