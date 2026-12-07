import { withMermaid } from 'vitepress-plugin-mermaid'

export default withMermaid({
  base: '/ai-agent-guidebook/',
  lang: 'ko-KR',
  title: 'AI 에이전트 실무 가이드북',
  description: '비개발 실무자를 위한 Track A(ChatGPT·Gemini·Claude) · Track B(Qoder 로컬) 레퍼런스 문서',
  lastUpdated: true,
  cleanUrls: false,

  head: [
    ['meta', { name: 'theme-color', content: '#0969da' }],
    ['link', { rel: 'stylesheet', href: 'https://cdn.jsdelivr.net/gh/orioncactus/pretendard/dist/web/static/pretendard-dynamic-subset.css' }]
  ],

  themeConfig: {
    siteTitle: 'AI 에이전트 실무 Docs',

    nav: [
      { text: '홈', link: '/' },
      { text: '공통 (0~2)', link: '/guide/00-시작-전-PC-초기-세팅-가이드' },
      { text: 'Track A (3~6)', link: '/guide/03-웹AI-초기-세팅과-플랜-보안' },
      { text: 'Track B (7~11)', link: '/guide/07-Qoder-초기-세팅과-로컬-파일-실무' },
      {
        text: 'API 실습',
        items: [
          { text: '🔑 L0 · API 인증 & 키 발급 (공통)', link: '/guide/L0-API-인증-및-키-발급-가이드' },
          { text: '🧪 Track A 실습 (Sheets + 웹 AI · A1~A5)', link: '/guide/A1-실습-Sheets웹AI-구글트렌드-RSS' },
          { text: '🛠️ Track B 실습 (로컬 Qoder · B1~B5)', link: '/guide/B1-실습-Qoder-구글트렌드-RSS' }
        ]
      },
      {
        text: '부록',
        items: [
          { text: '📋 12장 · 복붙 템플릿 & 프롬프트', link: '/guide/12-트랙별-복붙-템플릿과-프롬프트-모음' },
          { text: '🔗 13장 · 공식 링크 & 참고 자료', link: '/guide/13-공식-링크-및-참고-자료-모음' },
          { text: '📥 최신 통합 PDF 다운로드', link: 'https://github.com/Jeongmingz/ai-agent-guidebook/raw/main/dist/AI-%EC%97%90%EC%9D%B4%EC%A0%84%ED%8A%B8-%EC%8B%A4%EB%AC%B4-%EA%B0%80%EC%9D%B4%EB%93%9C%EB%B6%81.pdf' },
          { text: '📂 표준 템플릿 원본', link: 'https://github.com/Jeongmingz/ai-agent-guidebook/tree/main/templates' },
          { text: '🧪 실습 가상 샘플', link: 'https://github.com/Jeongmingz/ai-agent-guidebook/tree/main/samples' },
          { text: '📖 GitHub Wiki 보기', link: 'https://github.com/Jeongmingz/ai-agent-guidebook/wiki' }
        ]
      }
    ],

    sidebar: [
      {
        text: '🧭 공통 필수 (00~02장)',
        collapsed: false,
        items: [
          { text: '00. 시작 전 PC 초기 세팅 (Mac·Win·웹)', link: '/guide/00-시작-전-PC-초기-세팅-가이드' },
          { text: '01. 웹 AI vs 로컬 Qoder 트랙 선택', link: '/guide/01-트랙-선택-웹AI-vs-로컬Qoder' },
          { text: '02. 안전한 AI 활용과 보안 수칙', link: '/guide/02-안전한-AI-활용과-보안-수칙' }
        ]
      },
      {
        text: '🌐 Track A · 웹 AI (03~06장)',
        collapsed: false,
        items: [
          { text: '03. 웹 AI 3종 초기 세팅과 플랜·보안', link: '/guide/03-웹AI-초기-세팅과-플랜-보안' },
          { text: '04. 웹 AI 맞춤화 (Projects·Gems·GPTs)', link: '/guide/04-웹AI-맞춤화-지침-Projects-Gems-GPTs' },
          { text: '05. 웹 AI 4대 실무 (문서·메일·엑셀·리서치)', link: '/guide/05-웹AI-4대-실무-문서-메일-엑셀-리서치' },
          { text: '06. 웹 AI 심화 (연결·병렬·HTML 대시보드)', link: '/guide/06-웹AI-심화-연결-병렬-리서치와-HTML-대시보드' }
        ]
      },
      {
        text: '🧪 Track A 실습 · Sheets+웹 AI (L0 · A1~A5)',
        collapsed: false,
        items: [
          { text: '🔑 L0. API 인증·키 발급 가이드', link: '/guide/L0-API-인증-및-키-발급-가이드' },
          { text: 'A1. [기초] 구글 트렌드 RSS', link: '/guide/A1-실습-Sheets웹AI-구글트렌드-RSS' },
          { text: 'A2. [초중급] 네이버 검색 API', link: '/guide/A2-실습-Sheets웹AI-네이버-검색-API' },
          { text: 'A3. [초중급] 네이버 데이터랩', link: '/guide/A3-실습-Sheets웹AI-네이버-데이터랩' },
          { text: 'A4. [심화] 구글 서치콘솔 SEO', link: '/guide/A4-실습-Sheets웹AI-구글-서치콘솔' },
          { text: 'A5. [심화] 네이버 검색광고', link: '/guide/A5-실습-Sheets웹AI-네이버-검색광고' }
        ]
      },
      {
        text: '🖥️ Track B · 로컬 Qoder (07~11장)',
        collapsed: false,
        items: [
          { text: '07. Qoder 초기 세팅과 로컬 파일 실무', link: '/guide/07-Qoder-초기-세팅과-로컬-파일-실무' },
          { text: '08. Qoder 설정 파일 (AGENTS·Rules·SKILL)', link: '/guide/08-Qoder-설정-파일-최적화-AGENTS-RULES-SKILL' },
          { text: '09. 스킬 설계·보안감사·파이프라인', link: '/guide/09-Qoder-스킬-설계-보안감사와-파이프라인' },
          { text: '10. Git 팀 공유 & 사내망 PC 자동화', link: '/guide/10-Qoder-스킬-Git-팀공유와-사내망-PC-자동화' },
          { text: '11. 로컬 CSV HTML 대시보드 자동 빌드', link: '/guide/11-Qoder-로컬-CSV-연동-HTML-대시보드-자동-빌드' }
        ]
      },
      {
        text: '🛠️ Track B 실습 · 로컬 Qoder (L0 · B1~B5)',
        collapsed: false,
        items: [
          { text: '🔑 L0. API 인증·키 발급 가이드', link: '/guide/L0-API-인증-및-키-발급-가이드' },
          { text: 'B1. [기초] 구글 트렌드 RSS 스킬', link: '/guide/B1-실습-Qoder-구글트렌드-RSS' },
          { text: 'B2. [초중급] 네이버 검색 API 스킬', link: '/guide/B2-실습-Qoder-네이버-검색-API' },
          { text: 'B3. [초중급] 네이버 데이터랩 스킬', link: '/guide/B3-실습-Qoder-네이버-데이터랩' },
          { text: 'B4. [심화] 구글 서치콘솔 SEO 스킬', link: '/guide/B4-실습-Qoder-구글-서치콘솔' },
          { text: 'B5. [심화] 네이버 검색광고 스킬', link: '/guide/B5-실습-Qoder-네이버-검색광고' }
        ]
      },
      {
        text: '📦 부록 · 자료실 (12~13장)',
        collapsed: false,
        items: [
          { text: '12. 트랙별 복붙 템플릿과 프롬프트 모음', link: '/guide/12-트랙별-복붙-템플릿과-프롬프트-모음' },
          { text: '13. 공식 링크 및 참고 자료 모음', link: '/guide/13-공식-링크-및-참고-자료-모음' }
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
      message: '사내 비개발 직군을 위한 AI 에이전트 실무 가이드북 · Track A(웹 AI 3종) · Track B(로컬 Qoder)',
      copyright: 'GitHub Docs (Primer) Style · main 푸시 시 Docs 사이트 + 통합 PDF + Wiki 자동 동기화'
    }
  },

  mermaid: {
    theme: 'neutral',
    securityLevel: 'loose'
  }
})
