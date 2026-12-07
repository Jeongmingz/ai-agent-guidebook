<script setup>
import { computed, nextTick, onMounted, ref, watch } from 'vue'
import { useRouter, withBase } from 'vitepress'
import {
  selectedTrack,
  setupProfile,
  saveSetupProfile,
  setSetupViewAll,
  resetSetupSurvey,
  toggleChecklistStep,
  detectClientOs,
  applyChapter00SectionFilter,
  applyTrackDomTags
} from './trackState'

const router = useRouter()

const draftTrack = ref('')
const draftOs = ref('')
const draftCorp = ref('')
const detectedOs = ref('')

const TRACK_CHOICES = [
  {
    value: 'track-a',
    icon: '🌐',
    title: 'Track A · 웹 AI (+ Google Sheets)',
    desc: '설치 없이 브라우저에서 ChatGPT·Gemini·Claude로 바로 시작'
  },
  {
    value: 'track-b',
    icon: '🖥️',
    title: 'Track B · 로컬 Qoder',
    desc: '내 PC 폴더 파일 자동화, Python·Git·API 스킬 직접 실행'
  },
  {
    value: 'all',
    icon: '⚡',
    title: '둘 다 사용 (전체 트랙)',
    desc: '웹 AI로 리서치·초안 작성 후 로컬 Qoder 자동화까지 확장'
  }
]

const OS_CHOICES = [
  { value: 'macos', icon: '🍎', title: 'macOS', desc: '맥북 · 아이맥 (Apple Silicon / Intel)' },
  { value: 'windows', icon: '🪟', title: 'Windows', desc: '윈도우 10 · 11 (64-bit)' }
]

const CORP_CHOICES = [
  { value: 'free', icon: '🔓', title: '자유롭게 설치·접속 가능', desc: 'Python·Git·Qoder 설치 및 외부 API 호출 가능' },
  { value: 'restricted', icon: '🏢', title: '관리자 권한 · 사내망 제한 있음', desc: '프로그램 설치 승인 또는 방화벽 예외 요청 필요' }
]

const canSubmit = computed(() => Boolean(draftTrack.value && draftOs.value && draftCorp.value))

const trackBadge = computed(() => {
  if (setupProfile.track === 'track-a') return '🌐 Track A · 웹 AI'
  if (setupProfile.track === 'track-b') return '🖥️ Track B · 로컬 Qoder'
  return '⚡ 전체 트랙'
})

const osBadge = computed(() => (setupProfile.os === 'windows' ? '🪟 Windows' : '🍎 macOS'))
const corpBadge = computed(() => (setupProfile.corp === 'restricted' ? '🏢 사내망·권한 제한' : '🔓 자유 설치'))

const checklistItems = computed(() => {
  const t = setupProfile.track || 'all'
  const os = setupProfile.os || 'macos'
  const corp = setupProfile.corp || 'free'
  const items = []

  if (corp === 'restricted') {
    items.push({
      id: 'corp-it-request',
      label: '아래 6절 IT팀 요청 양식을 복사해 설치·도메인 허용 승인 요청하기',
      hint: '승인 대기 중에는 설치 없이 Track A(웹 AI)로 먼저 시작할 수 있습니다.'
    })
  }

  if (t === 'track-a' || t === 'all') {
    items.push(
      {
        id: 'web-browser',
        label: 'Chrome 또는 Edge 최신 브라우저 및 웹 AI(ChatGPT·Gemini·Claude) 로그인 확인',
        hint: '03장에서 학습 데이터 제외(Opt-out) 설정까지 이어집니다.'
      },
      {
        id: 'web-sheets',
        label: 'Google 계정 로그인 및 Apps Script 첫 권한 승인("고급 → 이동") 절차 확인',
        hint: 'Track A 실습(A1~A5) 실행에 필요합니다.'
      }
    )
  }

  if (t === 'track-b' || t === 'all') {
    if (os === 'macos') {
      items.push(
        {
          id: 'mac-hidden',
          label: 'Finder 숨김 파일 보기 단축키(Cmd + Shift + .) 및 터미널 열기 확인',
          hint: '.env와 .qoder 폴더를 확인하기 위해 필요합니다.'
        },
        {
          id: 'mac-python',
          label: 'Python 3 설치 후 Install Certificates.command 더블클릭 실행',
          hint: 'macOS API 호출 시 SSL 인증서 오류를 미리 방지합니다.'
        },
        {
          id: 'mac-git-qoder',
          label: 'Git 설치·이름/이메일 등록 + Qoder 설치 및 ~/ai-workspace 폴더 생성',
          hint: '전용 작업 폴더만 열어 안전하게 작업합니다.'
        },
        {
          id: 'mac-verify',
          label: '아래 5절 macOS 1줄 진단 명령어 통과 확인 (Python 3.10+ · Git · 한글 출력)',
          hint: 'OK 메시지가 나오면 모든 로컬 실습 준비 완료!'
        }
      )
    } else {
      items.push(
        {
          id: 'win-hidden',
          label: '탐색기 "보기 → 표시"에서 [파일 이름 확장명]과 [숨긴 항목] 2개 모두 체크',
          hint: '.env 파일이 .env.txt로 잘못 저장되는 실수를 방지합니다.'
        },
        {
          id: 'win-python',
          label: 'Python 3 설치 시 하단 [Add python.exe to PATH] 체크 후 PowerShell 재실행',
          hint: 'python 실행 시 스토어가 열리면 "앱 실행 별칭"을 꺼주세요.'
        },
        {
          id: 'win-git-qoder',
          label: 'Git for Windows 설치·이름/이메일 등록 + Qoder 설치 및 C:\\ai-workspace 생성',
          hint: '영문 경로를 사용하면 파이썬 스크립트 경로 오류를 피할 수 있습니다.'
        },
        {
          id: 'win-verify',
          label: '아래 5절 Windows PowerShell 1줄 진단 명령어 통과 확인',
          hint: 'OK 메시지가 나오면 모든 로컬 실습 준비 완료!'
        }
      )
    }
  }

  return items
})

const completedCount = computed(() =>
  checklistItems.value.filter((item) => setupProfile.checkedSteps.includes(item.id)).length
)

const progressPercent = computed(() => {
  if (!checklistItems.value.length) return 0
  return Math.round((completedCount.value / checklistItems.value.length) * 100)
})

const isAllChecked = computed(
  () => checklistItems.value.length > 0 && completedCount.value === checklistItems.value.length
)

function syncDrafts() {
  detectedOs.value = detectClientOs()
  draftTrack.value = setupProfile.track || (selectedTrack.value !== 'all' ? selectedTrack.value : '')
  draftOs.value = setupProfile.os || detectedOs.value || ''
  draftCorp.value = setupProfile.corp || ''
}

function submitSurvey() {
  if (!canSubmit.value) return
  saveSetupProfile({
    track: draftTrack.value,
    os: draftOs.value,
    corp: draftCorp.value
  })
  nextTick(() => {
    applyTrackDomTags()
    applyChapter00SectionFilter()
    if (typeof window !== 'undefined') {
      window.scrollTo({ top: 0, behavior: 'smooth' })
    }
  })
}

function openFullGuide() {
  setSetupViewAll(true)
  nextTick(() => applyChapter00SectionFilter())
}

function reopenSurvey() {
  syncDrafts()
  resetSetupSurvey()
  nextTick(() => applyChapter00SectionFilter())
}

function goNextStep() {
  if (setupProfile.track === 'track-a') {
    router.go(withBase('/guide/01-트랙-선택-웹AI-vs-로컬Qoder.html'))
  } else {
    router.go(withBase('/guide/01-트랙-선택-웹AI-vs-로컬Qoder.html'))
  }
}

onMounted(() => {
  syncDrafts()
  nextTick(() => applyChapter00SectionFilter())
})

watch(
  () => [setupProfile.completed, setupProfile.viewAll, setupProfile.track, setupProfile.os, setupProfile.corp],
  () => {
    nextTick(() => applyChapter00SectionFilter())
  }
)
</script>

<template>
  <!-- 1. 설문 응답 대기 모드 -->
  <section
    v-if="!setupProfile.completed && !setupProfile.viewAll"
    class="setup-survey-card"
    aria-label="내 환경 초기 세팅 설문"
  >
    <div class="setup-survey-card__header">
      <div class="setup-survey-card__eyebrow">10초 맞춤 환경 진단 · 세션 저장</div>
      <h2 class="setup-survey-card__title">내 PC와 트랙에 딱 맞는 초기 세팅만 골라볼까요?</h2>
      <p class="setup-survey-card__desc">
        아래 3가지를 선택하면 불필요한 OS·트랙 설명은 숨기고 <strong>내 환경에 필요한 세팅과 체크리스트</strong>만 바로 보여드립니다.
        선택한 트랙과 OS는 현재 브라우저 세션 동안 가이드북 전체에 유지됩니다.
      </p>
    </div>

    <div class="setup-survey-step">
      <div class="setup-survey-step__q">1. 어떤 트랙으로 시작하시나요?</div>
      <div class="setup-survey-grid setup-survey-grid--3">
        <button
          v-for="opt in TRACK_CHOICES"
          :key="opt.value"
          type="button"
          :class="['setup-choice', { 'is-selected': draftTrack === opt.value }]"
          :aria-pressed="draftTrack === opt.value"
          @click="draftTrack = opt.value"
        >
          <span class="setup-choice__icon">{{ opt.icon }}</span>
          <span class="setup-choice__title">{{ opt.title }}</span>
          <span class="setup-choice__desc">{{ opt.desc }}</span>
        </button>
      </div>
    </div>

    <div class="setup-survey-step">
      <div class="setup-survey-step__q">2. 주로 사용하시는 PC 운영체제(OS)는 무엇인가요?</div>
      <div class="setup-survey-grid setup-survey-grid--2">
        <button
          v-for="opt in OS_CHOICES"
          :key="opt.value"
          type="button"
          :class="['setup-choice', { 'is-selected': draftOs === opt.value }]"
          :aria-pressed="draftOs === opt.value"
          @click="draftOs = opt.value"
        >
          <span class="setup-choice__icon">{{ opt.icon }}</span>
          <span class="setup-choice__title">
            {{ opt.title }}
            <span v-if="detectedOs === opt.value" class="setup-choice__tag">현재 PC</span>
          </span>
          <span class="setup-choice__desc">{{ opt.desc }}</span>
        </button>
      </div>
    </div>

    <div class="setup-survey-step">
      <div class="setup-survey-step__q">3. 회사 PC의 프로그램 설치 · 사내망 환경은 어떤가요?</div>
      <div class="setup-survey-grid setup-survey-grid--2">
        <button
          v-for="opt in CORP_CHOICES"
          :key="opt.value"
          type="button"
          :class="['setup-choice', { 'is-selected': draftCorp === opt.value }]"
          :aria-pressed="draftCorp === opt.value"
          @click="draftCorp = opt.value"
        >
          <span class="setup-choice__icon">{{ opt.icon }}</span>
          <span class="setup-choice__title">{{ opt.title }}</span>
          <span class="setup-choice__desc">{{ opt.desc }}</span>
        </button>
      </div>
    </div>

    <div class="setup-survey-card__footer">
      <button
        type="button"
        class="setup-btn setup-btn--primary"
        :disabled="!canSubmit"
        @click="submitSurvey"
      >
        내 맞춤 세팅 가이드 보기 →
      </button>
      <button
        type="button"
        class="setup-btn setup-btn--ghost"
        @click="openFullGuide"
      >
        설문 없이 전체 가이드 보기
      </button>
    </div>
  </section>

  <!-- 2. 맞춤 필터링 완료 모드 -->
  <section
    v-else-if="setupProfile.completed && !setupProfile.viewAll"
    class="setup-summary-wrap"
    aria-label="내 맞춤 세팅 프로필 및 체크리스트"
  >
    <div class="setup-profile-bar">
      <div class="setup-profile-bar__badges">
        <span class="setup-badge setup-badge--brand">{{ trackBadge }}</span>
        <span class="setup-badge">{{ osBadge }}</span>
        <span class="setup-badge" :class="{ 'setup-badge--warn': setupProfile.corp === 'restricted' }">
          {{ corpBadge }}
        </span>
        <span class="setup-profile-bar__meta">세션 유지 중 · 상단 트랙 드롭다운 자동 연동</span>
      </div>
      <div class="setup-profile-bar__actions">
        <button type="button" class="setup-btn setup-btn--sm" @click="reopenSurvey">
          다시 선택
        </button>
        <button type="button" class="setup-btn setup-btn--sm" @click="openFullGuide">
          전체 보기
        </button>
      </div>
    </div>

    <div class="setup-checklist-card">
      <div class="setup-checklist-card__head">
        <div>
          <strong class="setup-checklist-card__title">✅ 내 환경 맞춤 세팅 체크리스트</strong>
          <span class="setup-checklist-card__count">
            {{ completedCount }} / {{ checklistItems.length }} 완료 ({{ progressPercent }}%)
          </span>
        </div>
        <div class="setup-progress" role="progressbar" :aria-valuenow="progressPercent" aria-valuemin="0" aria-valuemax="100">
          <div class="setup-progress__fill" :style="{ width: `${progressPercent}%` }" />
        </div>
      </div>

      <ul class="setup-checklist">
        <li
          v-for="item in checklistItems"
          :key="item.id"
          :class="['setup-checklist__item', { 'is-done': setupProfile.checkedSteps.includes(item.id) }]"
        >
          <label class="setup-checklist__label">
            <input
              type="checkbox"
              :checked="setupProfile.checkedSteps.includes(item.id)"
              @change="toggleChecklistStep(item.id)"
            />
            <span class="setup-checklist__body">
              <span class="setup-checklist__text">{{ item.label }}</span>
              <span class="setup-checklist__hint">{{ item.hint }}</span>
            </span>
          </label>
        </li>
      </ul>

      <div v-if="isAllChecked" class="setup-complete-banner">
        <span>🎉 초기 세팅 체크리스트를 모두 마쳤습니다! 이제 본격적으로 가이드북을 시작해 보세요.</span>
        <button type="button" class="setup-btn setup-btn--primary setup-btn--sm" @click="goNextStep">
          01장 · 트랙 선택으로 이동 →
        </button>
      </div>
    </div>
  </section>

  <!-- 3. 전체 보기 모드 -->
  <div v-else class="setup-viewall-bar">
    <span>전체 환경 가이드(macOS · Windows · 웹 전용 · 사내 PC)를 모두 표시하고 있습니다.</span>
    <button type="button" class="setup-btn setup-btn--sm setup-btn--primary" @click="reopenSurvey">
      내 환경 맞춤 진단하기
    </button>
  </div>
</template>
