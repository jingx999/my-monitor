<template>
  <v-container fluid class="pa-6">
    <v-row>
      <v-col cols="12" class="d-flex justify-space-between align-center">
        <h2 class="text-h5 font-weight-bold">电影库</h2>
        <v-text-field
          label="搜索电影"
          v-model="searchQuery"
          prepend-inner-icon="mdi-magnify"
          variant="outlined"
          density="compact"
          hide-details
          style="max-width: 300px"
        ></v-text-field>
      </v-col>
    </v-row>

    <!-- 加载中 -->
    <v-row v-if="loading">
      <v-col class="text-center">
        <v-progress-circular indeterminate color="primary"></v-progress-circular>
      </v-col>
    </v-row>

    <!-- 电影卡片 -->
    <v-row v-else>
      <v-col v-for="movie in filteredMovies" :key="movie.id" cols="12" sm="6" md="4" lg="3">
        <v-card variant="outlined" class="h-100">
          <v-card-title class="text-subtitle-1">{{ movie.title }}</v-card-title>
          <v-card-text>
            <v-chip size="small" label>{{ movie.category }}</v-chip>
            <!-- <div class="mt-2 text-caption">上映：{{ formatDate(movie.release_date) }}</div> -->
            <div class="mt-1">
              <v-rating
                :model-value="movie.rating / 2"
                readonly
                half-increments
                dense
                size="small"
              ></v-rating>
              <span class="text-caption ml-1">{{ movie.rating }}</span>
            </div>
          </v-card-text>
          <v-card-actions>
            <v-btn size="small" color="primary" variant="text" @click="viewDetail(movie.id)">
              查看详情
            </v-btn>
          </v-card-actions>
        </v-card>
      </v-col>
    </v-row>

    <!-- 分页 -->
    <v-row v-if="!loading && total > perPage">
      <v-col class="d-flex justify-center mt-6">
        <v-pagination
          v-model="currentPage"
          :length="totalPages"
          :total-visible="7"
          @update:model-value="handlePageChange"
        ></v-pagination>
      </v-col>
    </v-row>

    <v-row v-if="!loading && filteredMovies.length === 0">
      <v-col class="text-center text-grey"> 没有找到匹配的电影 😢 </v-col>
    </v-row>
  </v-container>
</template>

<script setup>
import { ref, computed, onMounted, watch } from 'vue'
import axios from 'axios'
import { useRouter } from 'vue-router'

const router = useRouter()

// 分页&搜索
const currentPage = ref(1)
const perPage = ref(20)
const total = ref(0)
const totalPages = ref(0)
const searchQuery = ref('')
const movies = ref([])
const loading = ref(false)

// 过滤后的电影（前端模糊搜索）
const filteredMovies = computed(() => {
  if (!searchQuery.value) return movies.value
  const q = searchQuery.value.toLowerCase()
  return movies.value.filter(
    (m) => m.title.toLowerCase().includes(q) || m.category.toLowerCase().includes(q),
  )
})

// 格式化日期
function formatDate(dateStr) {
  if (!dateStr) return '未知'
  return dateStr.split('T')[0]
}

// 获取电影列表
async function fetchMovies(page = currentPage.value) {
  loading.value = true
  try {
    const res = await axios.get('/api/movies', {
      params: { page, per_page: perPage.value },
    })
    // console.log(res.data.data.total)s
    const rawItems = res.data.data?.items || []
    const mappedMovies = rawItems.map((item) => {
      return {
        id: item[0],
        title: item[1] || '未知片名',
        category: item[2] ? item[2].split('|').join(' / ') : '未知类型',
        genres_raw: item[2],
        release_date: null,
        rating: 0,
      }
    })

    movies.value = mappedMovies
    total.value = res.data.data.total || 0
    totalPages.value = res.data.data.total_pages || 0
    // console.log(movies)
  } catch (err) {
    console.error('获取电影失败', err)
    movies.value = []
  } finally {
    loading.value = false
  }
}

// ====== 翻页处理 ======
function handlePageChange(newPage) {
  currentPage.value = newPage
  fetchMovies(newPage)
}

// 查看电影详情
function viewDetail(movieId) {
  // 后续跳转到/movies/123
  alert(`查看电影ID:  ${movieId}`)
}

// 监听页码变化
watch(currentPage, () => {
  fetchMovies()
})

// 初始加载
onMounted(() => {
  fetchMovies()
})
</script>
