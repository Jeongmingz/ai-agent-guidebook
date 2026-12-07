<script setup>
import { nextTick, onMounted } from 'vue'
import { useRoute, useRouter, withBase } from 'vitepress'
import {
  TRACK_OPTIONS,
  selectedTrack,
  setTrack,
  getPageTrack,
  getCounterpartGuidePath,
  applyTrackDomTags
} from './trackState'

const props = defineProps({
  variant: {
    type: String,
    default: 'nav' // 'nav' | 'mobile' | 'inline'
  }
})

const route = useRoute()
const router = useRouter()

onMounted(() => {
  nextTick(() => applyTrackDomTags())
})

function onTrackChange(event) {
  const nextTrack = event.target.value
  setTrack(nextTrack)

  if (nextTrack === 'all') return

  const currentPageTrack = getPageTrack(route.path)
  if (currentPageTrack !== 'common' && currentPageTrack !== nextTrack) {
    const target = getCounterpartGuidePath(route.path, nextTrack)
    if (target) {
      router.go(withBase(target))
    }
  }
}
</script>

<template>
  <div :class="['track-switcher', `track-switcher--${props.variant}`]">
    <label
      v-if="props.variant !== 'nav'"
      class="track-switcher__label"
      :for="`track-select-${props.variant}`"
    >
      트랙 필터
    </label>
    <div class="track-switcher__select-wrap">
      <select
        :id="`track-select-${props.variant}`"
        class="track-switcher__select"
        :value="selectedTrack"
        aria-label="학습 트랙 선택 (세션 유지)"
        @change="onTrackChange"
      >
        <option
          v-for="opt in TRACK_OPTIONS"
          :key="opt.value"
          :value="opt.value"
        >
          {{ props.variant === 'nav' ? opt.shortLabel : opt.label }}
        </option>
      </select>
    </div>
    <span v-if="props.variant === 'inline'" class="track-switcher__hint">
      선택한 트랙은 현재 브라우저 세션 동안 유지되며, 해당 트랙의 가이드와 실습만 표시됩니다.
    </span>
  </div>
</template>
