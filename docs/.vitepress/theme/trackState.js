import { ref } from 'vue'

export const TRACK_STORAGE_KEY = 'ai-guidebook-track'
export const VALID_TRACKS = ['all', 'track-a', 'track-b']

export const TRACK_OPTIONS = [
  { value: 'all', label: '전체 트랙 보기', shortLabel: '전체 트랙' },
  { value: 'track-a', label: '🌐 Track A · 웹 AI', shortLabel: 'Track A · 웹 AI' },
  { value: 'track-b', label: '🖥️ Track B · 로컬 Qoder', shortLabel: 'Track B · 로컬 Qoder' }
]

export const selectedTrack = ref('all')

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

function safeDecode(str) {
  try {
    return decodeURIComponent(str || '')
  } catch {
    return str || ''
  }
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

export function setTrack(value) {
  const next = VALID_TRACKS.includes(value) ? value : 'all'
  selectedTrack.value = next
  if (typeof window !== 'undefined') {
    try {
      window.sessionStorage.setItem(TRACK_STORAGE_KEY, next)
    } catch {
      // sessionStorage blocked
    }
    document.documentElement.dataset.track = next
  }
}

export function initTrackFromSession() {
  if (typeof window === 'undefined') return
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
    setTrack(VALID_TRACKS.includes(saved) ? saved : 'all')
  } catch {
    setTrack('all')
  }
}

const COMMON_PATTERNS = [
  '/guide/00-',
  '/guide/01-',
  '/guide/02-',
  '/guide/L0-',
  '/guide/12-',
  '/guide/13-'
]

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
