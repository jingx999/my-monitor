<template>
  <v-container fluid class="pa-6">
    <v-row>
      <v-col cols="12">
        <h2 class="text-h5 font-weight-bold mb-4">中国行政区划选择</h2>
      </v-col>
    </v-row>
  </v-container>

  <v-row>
    <!-- 省份 -->
    <v-col>
      <v-autocomplete
        label="省份"
        :items="provinces"
        item-title="name"
        item-value="id"
        v-model="selected.province"
        @update:model-value="onProvinceChange"
        clearable
        :loading="loading.province"
        variant="outlined"
        density="comfortable"
      ></v-autocomplete>
    </v-col>

    <!-- 市区 -->
    <v-col>
      <v-autocomplete
        label="城市"
        :items="cities"
        :disabled="!selected.province"
        v-model="selected.city"
        item-title="name"
        item-value="id"
        :loading="loading.city"
        @update:model-value="onCityChange"
        clearable
        variant="outlined"
        density="comfortable"
      ></v-autocomplete>
    </v-col>

    <!-- 区/县 -->
    <v-col>
      <v-autocomplete
        v-model="selected.county"
        label="区/县"
        :items="counties"
        item-title="name"
        item-value="id"
        :loading="loading.county"
        :disabled="!selected.city"
        clearable
        variant="outlined"
        density="comfortable"
        @update:model-value="onCountyChange"
      ></v-autocomplete>
    </v-col>

    <!-- 乡镇/街道 -->
    <v-col>
      <v-autocomplete
        v-model="selected.town"
        label="乡镇/街道"
        :items="towns"
        item-title="name"
        item-value="id"
        :loading="loading.town"
        clearable
        variant="outlined"
        density="comfortable"
        :disabled="!selected.city && selected.county"
        @update:model-value="onTownChange"
      ></v-autocomplete>
    </v-col>
  </v-row>

  <v-divider class="my-6"></v-divider>

  <!-- 显示当前选择路径 -->
  <v-row v-if="selected.county">
    <v-col>
      <v-alert type="info" variant="tonal"> 当前选择：{{ currentPath }} </v-alert>
    </v-col>
  </v-row>

  <!-- 村庄/社区 -->
  <v-row v-if="villages.length > 0" class="mt-4">
    <v-col cols="12">
      <h3 class="text-h6 mb-2">
        当前指定的乡镇/街道下辖的村庄/社区（共 {{ villages.length }} 条）
      </h3>
      <v-row>
        <v-col cols="6">
          <ul class="v-list bg-transparent">
            <li v-for="(village, index) in villages" :key="village.id" class="v-list-item pa-2">
              {{ village.name }}
            </li>
          </ul>
        </v-col>
      </v-row>

      <!-- 分页控件 -->
      <v-pagination v-if="villages.length > 1"></v-pagination>
    </v-col>
  </v-row>

  <v-row v-else-if="!loading.village && selected.town">
    <v-col class="text-center text-grey mt-8"> 该区域暂无村庄/街道数据 </v-col>
  </v-row>
</template>

<script setup>
import { ref, onMounted, computed } from 'vue'
import axios from 'axios'

// 选中状态
const selected = ref({
  province: null,
  city: null,
  county: null,
  town: null,
  village: null,
})

// 数据
const provinces = ref([])
const cities = ref([])
const counties = ref([])
const towns = ref([])
const villages = ref([])

// 加载状态
const loading = ref({
  province: false,
  city: false,
  county: false,
  town: false,
  village: false,
})

// 计算当前路径
const currentPath = computed(() => {
  const p = provinces.value.find((x) => x.id === selected.value.province)?.name || ''
  const c = cities.value.find((x) => x.id === selected.value.city)?.name || ''
  const co = counties.value.find((x) => x.id === selected.value.county)?.name || ''
  const t = towns.value.find((x) => x.id === selected.value.town)?.name || ''
  return [p, c, co, t].filter(Boolean).join(' > ')
})

// 获取省份
async function fetchProvinces() {
  loading.value.province = true
  try {
    const res = await axios.get('/api/provinces')
    provinces.value = res.data.map(([id, name]) => ({
      id,
      name,
    }))
  } catch (err) {
    console.error('获取省份失败', err)
  } finally {
    loading.value.province = false
  }
}

// 省变更
async function onProvinceChange(provinceId) {
  // 重置下级选择
  selected.value.city = null
  selected.value.county = null
  selected.value.town = null
  selected.value.village = null
  cities.value = []
  counties.value = []
  towns.value = []
  villages.value = []

  if (!provinceId) return

  loading.value.city = true
  try {
    const res = await axios.get(`/api/cities?parent_id=${provinceId}`)
    cities.value = res.data.map(([id, name]) => ({
      id,
      name,
    }))
  } catch {
    console.error('获取城市失败:', err)
  } finally {
    loading.value.city = false
  }
}

// 市变更
async function onCityChange(cityId) {
  selected.value.county = null
  selected.value.town = null
  selected.value.village = null
  counties.value = []
  towns.value = []
  villages.value = []
  if (!cityId) return
  loading.value.county = true

  try {
    const res = await axios.get(`/api/county?parent_id=${cityId}`)
    counties.value = res.data.map(([id, name]) => ({
      id,
      name,
    }))
  } catch (err) {
    console.error('获取区县失败', err)
  } finally {
    loading.value.county = false
  }
}

// 区/县变更
async function onCountyChange(countyId) {
  selected.value.town = null
  selected.value.village = null
  towns.value = []
  villages.value = []
  if (!countyId) return
  loading.value.county = true

  try {
    const res = await axios.get(`/api/town?parent_id=${countyId}`)
    towns.value = res.data.map(([id, name]) => ({
      id,
      name,
    }))
  } catch (err) {
    console.error('获取乡镇/街道失败: ', err)
  } finally {
    loading.value.town = false
  }
}

async function onTownChange(townId) {
  selected.value.village = null
  villages.value = []
  if (!townId) return
  loading.value.town = true
  try {
    const res = await axios.get('/api/village', {
      params: {
        parent_id: townId,
      },
    })
    villages.value = res.data.map(([id, name]) => ({
      id,
      name,
    }))
  } catch (err) {
    console.log('获取村庄/街道失败: ', err)
  } finally {
    loading.value.village = true
  }
}

onMounted(() => {
  fetchProvinces()
})
</script>
