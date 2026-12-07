/**
 * [Lab A2 스타터] NCP NAVER API HUB 네이버 검색 API (뉴스/블로그/웹문서) -> Google Sheets 수집
 * - 주의: 쇼핑 검색 API는 2026-07-31 종료 및 NAVER API HUB 이관 제외됨.
 * - 사전 준비: 프로젝트 설정 > 스크립트 속성에 NCP_API_KEY_ID, NCP_API_KEY 등록 (코드에 키 직접 입력 금지!)
 * - 검증 범위: 정적 JS 문법 검사 통과 / 실제 API 호출은 본인 NCP 키 등록 후 Apps Script에서 확인
 */

function fetchNaverSearchRank() {
  const props = PropertiesService.getScriptProperties();
  const keyId = props.getProperty('NCP_API_KEY_ID');
  const keySecret = props.getProperty('NCP_API_KEY');
  if (!keyId || !keySecret) {
    throw new Error('스크립트 속성에 NCP_API_KEY_ID, NCP_API_KEY를 먼저 등록하세요.');
  }

  // TODO 1: 모니터링할 키워드, 검색 영역(news / blog / webkr), 우리 브랜드명을 수정하세요.
  const KEYWORD = 'AI 에이전트';
  const CATEGORY = 'news'; // news | blog | webkr (쇼핑 검색은 2026-07-31 종료)
  const MY_BRAND = '우리회사명';

  // TODO 2: NCP NAVER API HUB 콘솔 가이드의 실제 검색 API 엔드포인트를 확인해 맞추세요.
  const endpoint = 'https://naverapihub.apigw.ntruss.com/search/v1/' + CATEGORY + '.json'
    + '?query=' + encodeURIComponent(KEYWORD) + '&display=20&sort=sim';

  const res = UrlFetchApp.fetch(endpoint, {
    method: 'get',
    headers: {
      'X-NCP-APIGW-API-KEY-ID': keyId,
      'X-NCP-APIGW-API-KEY': keySecret
    },
    muteHttpExceptions: true
  });

  if (res.getResponseCode() === 429) {
    throw new Error('HTTP 429: API 호출 한도 초과 — 호출 간격(Utilities.sleep)을 늘려주세요.');
  }
  if (res.getResponseCode() !== 200) {
    throw new Error('API 오류 HTTP ' + res.getResponseCode() + ': ' + res.getContentText());
  }

  const data = JSON.parse(res.getContentText());
  const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('네이버검색순위')
    || SpreadsheetApp.getActiveSpreadsheet().insertSheet('네이버검색순위');

  const rows = [['순위', '제목', '자사브랜드포함', '링크', '발행/출처']];
  (data.items || []).forEach(function (item, idx) {
    const cleanTitle = (item.title || '').replace(/<[^>]+>/g, '');
    const hit = cleanTitle.indexOf(MY_BRAND) >= 0 ? 'YES' : '';
    rows.push([idx + 1, cleanTitle, hit, item.link || '', item.pubDate || item.mallName || '']);
  });

  sheet.clearContents();
  sheet.getRange(1, 1, rows.length, rows[0].length).setValues(rows);
}
