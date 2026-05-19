import { createRouter, createWebHistory } from 'vue-router'

const routes = [
  { path: '/login', component: () => import('../views/Login.vue'), meta: { guest: true } },
  { path: '/', component: () => import('../views/Home.vue') },
  { path: '/rewrite', component: () => import('../views/Rewrite.vue') },
  { path: '/history', component: () => import('../views/History.vue') },
  { path: '/history/:id', component: () => import('../views/TaskDetail.vue') },
  { path: '/profile', component: () => import('../views/Profile.vue') },
  { path: '/change-password', component: () => import('../views/ChangePassword.vue') },
  { path: '/admin', component: () => import('../views/Admin.vue'), meta: { admin: true } },
]

const router = createRouter({ history: createWebHistory(), routes })

router.beforeEach((to, _from, next) => {
  const token = localStorage.getItem('token')
  let user = null
  try { user = JSON.parse(localStorage.getItem('user') || 'null') } catch {}

  if (to.meta.guest) {
    if (token) return next('/')
    return next()
  }
  if (!token) return next('/login')
  if (to.meta.admin && !user?.is_admin) return next('/')
  next()
})

export default router
