/**
 * [Lab A4 스타터 · 심화] Google Search Console API -> Google Sheets SEO 순위 수집
 * - 사전 준비: 자사 도메인 소유권 + Apps Script에 Google Cloud 프로젝트 연결 및 OAuth 범위
 *   ('https://www.googleapis.com/auth/webmasters.readonly') 설정 필요.
 * - 노코드 대안: Search Console 웹 화면 우측 상단 [내보내기 -> Google Sheets]로 바로 내보내도 됩니다.
 * - 검증 범위: 정적 JS 문법 검사 통과 / 실제 실행은 자사 도메인 계정으로 Google Sheets에서 확인
 */

function fetchGscTopKeywords() {
  // TODO 1: Search Console에 등록된 자사 속성 주소를 입력하세요 (예: 'sc-domain:example.com' 또는 'https://example.com/')
  const SITE_URL = 'sc-domain:example.com';
  const START_DATE = '2026-11-07';
  const END_DATE = '2026-12-06';

  const apiUrl = 'https://www.googleapis.com/webmasters/v3/sites/'
    + encodeURIComponent(SITE_URL) + '/searchAnalytics/query';

  const payload = {
    startDate: START_DATE,
    endDate: END_DATE,
    dimensions: ['query'],
    rowLimit: 50
  };

  const res = UrlFetchApp.fetch(apiUrl, {
    method: 'post',
    contentType: 'application/json',
    headers: {
      Authorization: 'Bearer ' + ScriptApp.getOAuthToken()
    },
    payload: JSON.stringify(payload),
    muteHttpExceptions: true
  });

  if (res.getResponseCode() !== 200) {
    throw new Error('GSC API 오류 HTTP ' + res.getResponseCode() + ' — 도메인 권한 및 OAuth 스코프를 확인하세요.');
  }

  const data = JSON.parse(res.getContentText());
  const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('GSC_SEO순위')
    || SpreadsheetApp.getActiveSpreadsheet().insertSheet('GSC_SEO순위');

  const rows = [['키워드', '클릭수', '노출수', 'CTR(%)', '평균순위']];
  (data.rows || []).forEach(function (r) {
    rows.push([
      r.keys[0],
      r.clicks,
      r.impressions,
      Math.round(r.ctr * 10000) / 100,
      Math.round(r.position * 10) / 10
    ]);
  });

  sheet.clearContents();
  sheet.getRange(1, 1, rows.length, rows[0].length).setValues(rows);
}
