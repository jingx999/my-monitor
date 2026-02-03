import { createRouter, createWebHistory } from 'vue-router'
import AdminDivisionView from '@/views/AdminDivisionView.vue'
import MovieListView from '@/views/MovieListView.vue'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    { path: '/', component: AdminDivisionView },
    { path: '/movies', component: MovieListView },
  ],
})

export default router
