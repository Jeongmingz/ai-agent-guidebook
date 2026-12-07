<script setup>
import { computed, nextTick, onMounted, watch } from 'vue'
import DefaultTheme from 'vitepress/theme'
import { useRoute, useRouter, withBase } from 'vitepress'
import TrackSwitcher from './TrackSwitcher.vue'
import {
  selectedTrack,
  setTrack,
  initTrackFromSession,
  applyTrackDomTags,
  getPageTrack,
  getCounterpartGuidePath
} from './trackState'

const { Layout } = DefaultTheme
const route = useRoute()
const router = useRouter()

const currentPageTrack = computed(() => getPageTrack(route.path))
const isTrackMismatch = computed(() => {
  return (
    selectedTrack.value !== 'all' &&
    currentPageTrack.value !== 'common' &&
    currentPageTrack.value !== selectedTrack.value
  )
})

const selectedTrackLabel = computed(() => {
  if (selectedTrack.value === 'track-a') return 'Track A · 웹 AI'
  if (selectedTrack.value === 'track-b') return 'Track B · 로컬 Qoder'
  return '전체 트랙'
})

function goToCounterpart() {
  const target = getCounterpartGuidePath(route.path, selectedTrack.value)
  if (target) router.go(withBase(target))
}

function showAllTracks() {
  setTrack('all')
}

function syncDom() {
  nextTick(() => {
    applyTrackDomTags()
  })
}

onMounted(() => {
  initTrackFromSession()
  syncDom()
  // Nav dropdown items may mount lazily on hover/click
  setTimeout(applyTrackDomTags, 150)
})

watch(() => route.path, () => {
  syncDom()
  setTimeout(applyTrackDomTags, 120)
})
</script>

<template>
  <Layout>
    <template #nav-bar-content-before>
      <TrackSwitcher variant="nav" />
    </template>

    <template #nav-screen-content-before>
      <TrackSwitcher variant="mobile" />
    </template>

    <template #doc-before>
      <div v-if="isTrackMismatch" class="track-mismatch-banner" role="status">
        <span>
          현재 세션 필터가 <strong>{{ selectedTrackLabel }}</strong>로 설정되어 있습니다.
        </span>
        <div class="track-mismatch-banner__actions">
          <button type="button" class="track-mismatch-btn track-mismatch-btn--primary" @click="goToCounterpart">
            {{ selectedTrackLabel }} 대응 문서로 이동
          </button>
          <button type="button" class="track-mismatch-btn" @click="showAllTracks">
            전체 트랙 보기
          </button>
        </div>
      </div>
    </template>
  </Layout>
</template>
