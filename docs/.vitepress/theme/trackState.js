import { reactive, ref } from 'vue'

export const TRACK_STORAGE_KEY = 'ai-guidebook-track'
export const SETUP_STORAGE_KEY = 'ai-guidebook-setup'
export const VALID_TRACKS = ['all', 'track-a', 'track-b']
export const VALID_OS = ['macos', 'windows']
export const VALID_CORP = ['free', 'restricted']

export const TRACK_OPTIONS = [
  { value: 'all', label: '전체 트랙 보기', shortLabel: '전체 트랙' },
  { value: 'track-a', label: '🌐 Track A · 웹 AI', shortLabel: 'Track A · 웹 AI' },
  { value: 'track-b', label: '🖥️ Track B · 로컬 Qoder', shortLabel: 'Track B · 로컬 Qoder' }
]

export const selectedTrack = ref('all')

export const setupProfile = reactive({
  completed: false,
  viewAll: false,
  track: '',
  os: '',
  corp: '',
  checkedSteps: []
})

const COMMON_PATTERNS = [
  '/guide/00-',
  '/guide/01-',
  '/guide/02-',
  '/guide/L0-',
  '/guide/12-',
  '/guide/13-'
]

const TRACK_A_PATTERNS = [
  '/guide/03-',
  '/guide/04-',
  '/guide/05-',
  '/guide/06-',
  '/guide/A1-',
  '/guide/A2-',
  '/guide/A3-',
  '/guide/A4-',
  '/guide/A5-'
]

const TRACK_B_PATTERNS = [
  '/guide/07-',
  '/guide/08-',
  '/guide/09-',
  '/guide/10-',
  '/guide/11-',
  '/guide/B1-',
  '/guide/B2-',
  '/guide/B3-',
  '/guide/B4-',
  '/guide/B5-'
]

const LAB_COUNTERPARTS = {
  'A1-실습-Sheets웹AI-구글트렌드-RSS': 'B1-실습-Qoder-구글트렌드-RSS',
  'A2-실습-Sheets웹AI-네이버-검색-API': 'B2-실습-Qoder-네이버-검색-API',
  'A3-실습-Sheets웹AI-네이버-데이터랩': 'B3-실습-Qoder-네이버-데이터랩',
  'A4-실습-Sheets웹AI-구글-서치콘솔': 'B4-실습-Qoder-구글-서치콘솔',
  'A5-실습-Sheets웹AI-네이버-검색광고': 'B5-실습-Qoder-네이버-검색광고',
  'B1-실습-Qoder-구글트렌드-RSS': 'A1-실습-Sheets웹AI-구글트렌드-RSS',
  'B2-실습-Qoder-네이버-검색-API': 'A2-실습-Sheets웹AI-네이버-검색-API',
  'B3-실습-Qoder-네이버-데이터랩': 'A3-실습-Sheets웹AI-네이버-데이터랩',
  'B4-실습-Qoder-구글-서치콘솔': 'A4-실습-Sheets웹AI-구글-서치콘솔',
  'B5-실습-Qoder-네이버-검색광고': 'A5-실습-Sheets웹AI-네이버-검색광고'
}

export function safeDecode(str) {
  try {
    return decodeURIComponent(str || '')
  } catch {
    return str || ''
  }
}

export function isChapter00Path(path) {
  return safeDecode(path).includes('/guide/00-')
}

export function isApiLabOrCorpRelevantPath(path) {
  const d = safeDecode(path)
  return (
    d.includes('/guide/L0-') ||
    d.includes('/guide/10-') ||
    /\/guide\/[AB][1-5]-/.test(d)
  )
}

export function getPageTrack(path) {
  const decoded = safeDecode(path)
  if (TRACK_A_PATTERNS.some((p) => decoded.includes(p))) return 'track-a'
  if (TRACK_B_PATTERNS.some((p) => decoded.includes(p))) return 'track-b'
  return 'common'
}

export function getCounterpartGuidePath(path, targetTrack) {
  const decoded = safeDecode(path)
  for (const [src, dst] of Object.entries(LAB_COUNTERPARTS)) {
    if (decoded.includes(src)) {
      return `/guide/${dst}.html`
    }
  }
  if (targetTrack === 'track-a') {
    return '/guide/03-웹AI-초기-세팅과-플랜-보안.html'
  }
  if (targetTrack === 'track-b') {
    return '/guide/07-Qoder-초기-세팅과-로컬-파일-실무.html'
  }
  return null
}

function persistSetupProfile() {
  if (typeof window === 'undefined') return
  try {
    window.sessionStorage.setItem(
      SETUP_STORAGE_KEY,
      JSON.stringify({
        completed: setupProfile.completed,
        viewAll: setupProfile.viewAll,
        track: setupProfile.track,
        os: setupProfile.os,
        corp: setupProfile.corp,
        checkedSteps: [...setupProfile.checkedSteps]
      })
    )
  } catch {
    // sessionStorage blocked
  }
  syncHtmlDataset()
}

export function syncHtmlDataset() {
  if (typeof document === 'undefined') return
  const root = document.documentElement
  root.dataset.track = selectedTrack.value
  root.dataset.os = setupProfile.os || ''
  root.dataset.corp = setupProfile.corp || ''
  if (setupProfile.viewAll) {
    root.dataset.setupState = 'all'
  } else if (setupProfile.completed) {
    root.dataset.setupState = 'filtered'
  } else {
    root.dataset.setupState = 'pending'
  }
}

export function setTrack(value, { syncProfile = true } = {}) {
  const next = VALID_TRACKS.includes(value) ? value : 'all'
  selectedTrack.value = next
  if (syncProfile && setupProfile.completed) {
    setupProfile.track = next
  }
  if (typeof window !== 'undefined') {
    try {
      window.sessionStorage.setItem(TRACK_STORAGE_KEY, next)
    } catch {
      // sessionStorage blocked
    }
    if (syncProfile && setupProfile.completed) {
      persistSetupProfile()
    } else {
      syncHtmlDataset()
    }
  }
}

export function saveSetupProfile({ track, os, corp }) {
  setupProfile.track = VALID_TRACKS.includes(track) ? track : 'all'
  setupProfile.os = VALID_OS.includes(os) ? os : 'macos'
  setupProfile.corp = VALID_CORP.includes(corp) ? corp : 'free'
  setupProfile.completed = true
  setupProfile.viewAll = false
  setTrack(setupProfile.track, { syncProfile: false })
  persistSetupProfile()
}

export function setSetupViewAll(flag) {
  setupProfile.viewAll = Boolean(flag)
  persistSetupProfile()
}

export function resetSetupSurvey() {
  setupProfile.completed = false
  setupProfile.viewAll = false
  persistSetupProfile()
}

export function toggleChecklistStep(stepId) {
  const idx = setupProfile.checkedSteps.indexOf(stepId)
  if (idx >= 0) {
    setupProfile.checkedSteps.splice(idx, 1)
  } else {
    setupProfile.checkedSteps.push(stepId)
  }
  persistSetupProfile()
}

export function detectClientOs() {
  if (typeof navigator === 'undefined') return ''
  const ua = (navigator.userAgent || '').toLowerCase()
  const platform = (navigator.platform || '').toLowerCase()
  if (ua.includes('mac') || platform.includes('mac')) return 'macos'
  if (ua.includes('win') || platform.includes('win')) return 'windows'
  return ''
}

export function initTrackFromSession() {
  if (typeof window === 'undefined') return

  // 1. Restore setup profile first
  try {
    const raw = window.sessionStorage.getItem(SETUP_STORAGE_KEY)
    if (raw) {
      const parsed = JSON.parse(raw)
      setupProfile.completed = Boolean(parsed.completed)
      setupProfile.viewAll = Boolean(parsed.viewAll)
      setupProfile.track = VALID_TRACKS.includes(parsed.track) ? parsed.track : ''
      setupProfile.os = VALID_OS.includes(parsed.os) ? parsed.os : ''
      setupProfile.corp = VALID_CORP.includes(parsed.corp) ? parsed.corp : ''
      setupProfile.checkedSteps = Array.isArray(parsed.checkedSteps)
        ? parsed.checkedSteps.filter((x) => typeof x === 'string')
        : []
    }
  } catch {
    // ignore malformed session data
  }

  // 2. Track priority: URL query > sessionStorage track > setupProfile.track > 'all'
  const params = new URLSearchParams(window.location.search)
  const q = params.get('track')
  if (q === 'a' || q === 'track-a') {
    setTrack('track-a')
    return
  }
  if (q === 'b' || q === 'track-b') {
    setTrack('track-b')
    return
  }
  if (q === 'all') {
    setTrack('all')
    return
  }

  try {
    const saved = window.sessionStorage.getItem(TRACK_STORAGE_KEY)
    if (VALID_TRACKS.includes(saved)) {
      setTrack(saved, { syncProfile: false })
      syncHtmlDataset()
      return
    }
  } catch {
    // ignore
  }

  if (VALID_TRACKS.includes(setupProfile.track)) {
    setTrack(setupProfile.track, { syncProfile: false })
  } else {
    setTrack('all', { syncProfile: false })
  }
  syncHtmlDataset()
}

function detectTrackFromTextOrHref(text, href) {
  const t = text || ''
  const h = safeDecode(href || '')
  if (COMMON_PATTERNS.some((p) => h.includes(p))) return null
  const byHref = getPageTrack(h)
  if (byHref !== 'common') return byHref
  if (/Track\s*A|웹\s*AI\s*\(0?3~0?6\)|Sheets\+웹\s*AI|A1~A5/i.test(t)) return 'track-a'
  if (/Track\s*B|로컬\s*(에이전트|Qoder)|B1~B5/i.test(t)) return 'track-b'
  return null
}

export function applyTrackDomTags() {
  if (typeof document === 'undefined') return

  // 1. Left Sidebar Groups
  document.querySelectorAll('.VPSidebar .group').forEach((group) => {
    const titleEl = group.querySelector('.VPSidebarItem.level-0 > .item .text')
    const track = detectTrackFromTextOrHref(titleEl?.textContent, '')
    if (track) group.setAttribute('data-track-only', track)
    else group.removeAttribute('data-track-only')
  })

  // 2. Top Navbar links & dropdown menu links
  document.querySelectorAll('.VPNavBarMenu > a, .VPNavBarMenu .VPMenuLink').forEach((el) => {
    const link = el.tagName === 'A' ? el : el.querySelector('a')
    const track = detectTrackFromTextOrHref(el.textContent, link?.getAttribute('href'))
    if (track) el.setAttribute('data-track-only', track)
    else el.removeAttribute('data-track-only')
  })

  // 3. Mobile NavScreen links & groups
  document.querySelectorAll('.VPNavScreenMenu > a, .VPNavScreenMenu .VPNavScreenMenuGroupLink').forEach((el) => {
    const link = el.tagName === 'A' ? el : el.querySelector('a')
    const track = detectTrackFromTextOrHref(el.textContent, link?.getAttribute('href'))
    if (track) el.setAttribute('data-track-only', track)
    else el.removeAttribute('data-track-only')
  })

  // 4. Home Hero actions & Feature cards (check title + href only, not details body)
  document.querySelectorAll('.VPHero .action, .VPFeatures .item').forEach((el) => {
    const link = el.querySelector('a')
    const titleEl = el.querySelector('.title')
    const labelText = titleEl ? titleEl.textContent : el.textContent
    const track = detectTrackFromTextOrHref(labelText, link?.getAttribute('href'))
    if (track) el.setAttribute('data-track-only', track)
    else el.removeAttribute('data-track-only')
  })

  // 5. Doc footer prev/next pager links (avoid crossing into hidden track)
  document.querySelectorAll('.VPDocFooter .pager').forEach((el) => {
    const link = el.querySelector('a')
    if (!link) return
    const track = getPageTrack(link.getAttribute('href'))
    if (track !== 'common') el.setAttribute('data-track-only', track)
    else el.removeAttribute('data-track-only')
  })
}

export function applyChapter00SectionFilter() {
  if (typeof document === 'undefined') return
  const docRoot = document.querySelector('.vp-doc > div')
  if (!docRoot) return

  const isCh00 = isChapter00Path(window.location.pathname)
  if (!isCh00) return

  // Determine which sections should be visible
  const showAll = setupProfile.viewAll
  const isFiltered = setupProfile.completed && !showAll
  const isPending = !setupProfile.completed && !showAll

  const visibleH2 = new Set()
  if (showAll) {
    ;['overview', 'macos', 'windows', 'web', 'check', 'corp', 'next'].forEach((k) => visibleH2.add(k))
  } else if (isFiltered) {
    visibleH2.add('next')
    const t = setupProfile.track || 'all'
    const os = setupProfile.os || 'macos'
    const corp = setupProfile.corp || 'free'

    if (t === 'track-a') {
      visibleH2.add('web')
      if (corp === 'restricted') visibleH2.add('corp')
    } else if (t === 'track-b') {
      visibleH2.add(os === 'windows' ? 'windows' : 'macos')
      visibleH2.add('check')
      if (corp === 'restricted') visibleH2.add('corp')
    } else {
      visibleH2.add('web')
      visibleH2.add(os === 'windows' ? 'windows' : 'macos')
      visibleH2.add('check')
      if (corp === 'restricted') visibleH2.add('corp')
    }
  }

  let currentSection = 'intro'
  let currentSubOs = ''

  Array.from(docRoot.children).forEach((el) => {
    if (el.tagName === 'H1') {
      el.style.display = ''
      currentSection = 'intro'
      currentSubOs = ''
      return
    }

    if (el.tagName === 'H2') {
      const id = el.id || ''
      const txt = el.textContent || ''
      currentSubOs = ''
      if (id === 'macos-setup' || txt.includes('macOS')) currentSection = 'macos'
      else if (id === 'windows-setup' || txt.includes('Windows')) currentSection = 'windows'
      else if (id === 'web-only' || txt.includes('웹 브라우저 전용')) currentSection = 'web'
      else if (id === 'corp-pc' || txt.includes('회사 PC')) currentSection = 'corp'
      else if (txt.includes('30초 최종 세팅 점검')) currentSection = 'check'
      else if (txt.includes('다음 단계')) currentSection = 'next'
      else currentSection = 'overview'
    } else if (currentSection === 'check' && el.tagName === 'H3') {
      const txt = el.textContent || ''
      if (txt.includes('macOS')) currentSubOs = 'macos'
      else if (txt.includes('Windows')) currentSubOs = 'windows'
      else currentSubOs = ''
    }

    if (currentSection === 'intro') {
      // Intro quote & last-verified line stay hidden while pending survey is open, visible when filtered/all
      if (isPending) {
        el.style.display = 'none'
      } else {
        el.style.display = ''
      }
      return
    }

    if (isPending) {
      el.style.display = 'none'
      return
    }

    if (!visibleH2.has(currentSection)) {
      el.style.display = 'none'
      return
    }

    // Inside #quick-check, show only matching OS command block when filtered
    if (isFiltered && currentSection === 'check' && currentSubOs) {
      el.style.display = currentSubOs === setupProfile.os ? '' : 'none'
      return
    }

    el.style.display = ''
  })

  // Sync right-hand outline TOC with currently visible headings on Chapter 00
  document.querySelectorAll('.VPDocAsideOutline a.outline-link').forEach((a) => {
    const href = a.getAttribute('href') || ''
    if (!href.startsWith('#')) return
    const targetId = safeDecode(href.slice(1))
    const targetEl = document.getElementById(targetId)
    const li = a.closest('li')
    if (li && targetEl) {
      li.style.display = targetEl.style.display === 'none' ? 'none' : ''
    }
  })
}
