<script setup>
import { computed, nextTick, onMounted, watch } from 'vue'
import DefaultTheme from 'vitepress/theme'
import { useRoute, useRouter, withBase } from 'vitepress'
import TrackSwitcher from './TrackSwitcher.vue'
import SetupSurvey from './SetupSurvey.vue'
import {
  selectedTrack,
  setupProfile,
  setTrack,
  initTrackFromSession,
  applyTrackDomTags,
  applyChapter00SectionFilter,
  getPageTrack,
  getCounterpartGuidePath,
  isChapter00Path,
  isApiLabOrCorpRelevantPath
} from './trackState'

const { Layout } = DefaultTheme
const route = useRoute()
const router = useRouter()

const isCh00 = computed(() => isChapter00Path(route.path))
const currentPageTrack = computed(() => getPageTrack(route.path))

const isTrackMismatch = computed(() => {
  return (
    selectedTrack.value !== 'all' &&
    currentPageTrack.value !== 'common' &&
    currentPageTrack.value !== selectedTrack.value
  )
})

const showWindowsHint = computed(() => {
  return (
    !isCh00.value &&
    setupProfile.completed &&
    setupProfile.os === 'windows' &&
    currentPageTrack.value === 'track-b'
  )
})

const showCorpHint = computed(() => {
  return (
    !isCh00.value &&
    setupProfile.completed &&
    setupProfile.corp === 'restricted' &&
    isApiLabOrCorpRelevantPath(route.path)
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

function goToChapter00(hash = '') {
  router.go(withBase(`/guide/00-시작-전-PC-초기-세팅-가이드.html${hash}`))
}

function syncDom() {
  nextTick(() => {
    applyTrackDomTags()
    applyChapter00SectionFilter()
  })
}

onMounted(() => {
  initTrackFromSession()
  syncDom()
  setTimeout(() => {
    applyTrackDomTags()
    applyChapter00SectionFilter()
  }, 150)
})

watch(() => route.path, () => {
  syncDom()
  setTimeout(() => {
    applyTrackDomTags()
    applyChapter00SectionFilter()
  }, 120)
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
      <SetupSurvey v-if="isCh00" />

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

      <div v-if="showWindowsHint" class="env-hint-bar" role="note">
        <span>
          <strong>🪟 Windows 환경 힌트</strong>: 본문의 <code>python3</code> 명령은 PowerShell에서 <code>python</code> 또는 <code>py</code>로 실행하고, 경로는 <code>\</code> 기준(예: <code>C:\ai-workspace</code>)으로 사용하세요.
        </span>
        <button type="button" class="env-hint-link" @click="goToChapter00()">환경 변경</button>
      </div>

      <div v-if="showCorpHint" class="env-hint-bar env-hint-bar--warn" role="note">
        <span>
          <strong>🏢 사내망·권한 제한 힌트</strong>: 외부 API 호출이나 설치가 차단되면 00장 IT 요청 양식을 활용하시고, Track B 실습은 <code>--mock</code> 모드로 먼저 체험할 수 있습니다.
        </span>
        <button type="button" class="env-hint-link" @click="goToChapter00('#corp-pc')">IT 요청 양식 →</button>
      </div>
    </template>
  </Layout>
</template>
