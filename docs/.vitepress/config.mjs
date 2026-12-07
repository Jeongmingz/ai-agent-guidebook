import { withMermaid } from 'vitepress-plugin-mermaid'

export default withMermaid({
  base: '/ai-agent-guidebook/',
  lang: 'ko-KR',
  title: 'AI 에이전트 실무 가이드북',
  description: '사내 비개발 직군을 위한 ChatGPT · Gemini · Claude · Qoder 통합 레퍼런스 문서',
  lastUpdated: true,
  cleanUrls: false,

  head: [
    ['meta', { name: 'theme-color', content: '#0969da' }],
    ['link', { rel: 'stylesheet', href: 'https://cdn.jsdelivr.net/gh/orioncactus/pretendard/dist/web/static/pretendard-dynamic-subset.css' }]
  ],

  themeConfig: {
    siteTitle: 'AI 에이전트 실무 Docs',
    logo: undefined,

    nav: [
      { text: '홈', link: '/' },
      { text: '입문편 (1~6장)', link: '/guide/01-AI-에이전트-개요-및-4대-도구-비교' },
      { text: '심화편 (7~11장)', link: '/guide/07-심화-스킬-설계와-커스터마이즈' },
      { text: '복붙 템플릿', link: '/guide/06-바로-복사해서-쓰는-템플릿-모음' },
      {
        text: '다운로드',
        items: [
          { text: '📥 최신 통합 PDF (49p)', link: 'https://github.com/Jeongmingz/ai-agent-guidebook/raw/main/dist/AI-%EC%97%90%EC%9D%B4%EC%A0%84%ED%8A%B8-%EC%8B%A4%EB%AC%B4-%EA%B0%80%EC%9D%B4%EB%93%9C%EB%B6%81.pdf' },
          { text: '📂 표준 템플릿 원본', link: 'https://github.com/Jeongmingz/ai-agent-guidebook/tree/main/templates' },
          { text: '🧪 실습 가상 샘플', link: 'https://github.com/Jeongmingz/ai-agent-guidebook/tree/main/samples' }
        ]
      }
    ],

    sidebar: [
      {
        text: 'Part 1. 입문편 — 누구나 시작하는 실무',
        collapsed: false,
        items: [
          { text: '01. 에이전트 개요 및 4대 도구 비교', link: '/guide/01-AI-에이전트-개요-및-4대-도구-비교' },
          { text: '02. 안전한 AI 활용과 보안 수칙', link: '/guide/02-안전한-AI-활용과-보안-수칙' },
          { text: '03. 4대 도구 초기 세팅 가이드', link: '/guide/03-4대-도구-초기-세팅-가이드' },
          { text: '04. 설정 파일 기초 (AGENTS·SKILL·DESIGN)', link: '/guide/04-설정-파일-기초-AGENTS-SKILL-DESIGN' },
          { text: '05. 실무 활용 (문서·메일·엑셀·리서치)', link: '/guide/05-실무-활용-문서-메일-엑셀-리서치' },
          { text: '06. 바로 복사해서 쓰는 템플릿 모음', link: '/guide/06-바로-복사해서-쓰는-템플릿-모음' }
        ]
      },
      {
        text: 'Part 2. 심화편 — 팀 운영과 확장',
        collapsed: false,
        items: [
          { text: '07. 스킬 설계와 커스터마이즈', link: '/guide/07-심화-스킬-설계와-커스터마이즈' },
          { text: '08. 스킬 연결과 병렬 실행', link: '/guide/08-심화-스킬-연결과-병렬-실행' },
          { text: '09. 스킬 Git 관리와 팀 공유', link: '/guide/09-심화-스킬-Git-관리와-팀-공유' },
          { text: '10. 사내망·VPN과 PC 켜두기 자동화', link: '/guide/10-심화-사내망-VPN-환경과-PC-켜두기-자동화' },
          { text: '11. HTML 대시보드 제작과 사내 배포', link: '/guide/11-심화-HTML-대시보드-제작과-사내-배포' }
        ]
      }
    ],

    outline: {
      level: [2, 3],
      label: '이 문서의 내용'
    },

    docFooter: {
      prev: '이전 문서',
      next: '다음 문서'
    },

    lastUpdated: {
      text: '마지막 수정'
    },

    returnToTopLabel: '맨 위로',
    sidebarMenuLabel: '목차',
    darkModeSwitchLabel: '테마',

    search: {
      provider: 'local',
      options: {
        translations: {
          button: {
            buttonText: '문서 검색',
            buttonAriaLabel: '문서 검색'
          },
          modal: {
            noResultsText: '검색 결과가 없습니다.',
            resetButtonTitle: '검색어 지우기',
            footer: {
              selectText: '이동',
              navigateText: '탐색',
              closeText: '닫기'
            }
          }
        }
      }
    },

    editLink: {
      pattern: ({ filePath }) => {
        const clean = filePath.replace(/^guide\//, '')
        return clean === 'index.md'
          ? 'https://github.com/Jeongmingz/ai-agent-guidebook/edit/main/docs/index.md'
          : `https://github.com/Jeongmingz/ai-agent-guidebook/edit/main/wiki/${clean}`
      },
      text: 'GitHub에서 이 문서 수정 제안하기'
    },

    socialLinks: [
      { icon: 'github', link: 'https://github.com/Jeongmingz/ai-agent-guidebook' }
    ],

    footer: {
      message: '사내 비개발 직군을 위한 AI 에이전트 실무 가이드북 · ChatGPT · Gemini · Claude · Qoder',
      copyright: 'GitHub Docs (Primer) Style · main 푸시 시 웹 문서 + PDF + Wiki 자동 동기화'
    }
  },

  mermaid: {
    theme: 'neutral',
    securityLevel: 'loose'
  }
})
