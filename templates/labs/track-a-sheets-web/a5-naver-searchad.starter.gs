/**
 * [Lab A5 스타터 · 심화] 네이버 검색광고 API (/keywordstool) -> Google Sheets 월간 검색량 수집
 * - 사전 준비: 스크립트 속성에 NAVER_SEARCHAD_CUSTOMER_ID, NAVER_SEARCHAD_API_KEY, NAVER_SEARCHAD_SECRET_KEY 등록
 * - 노코드 대안: searchad.naver.com > 도구 > 키워드 도구에서 엑셀 다운로드 후 웹 AI에 업로드 가능
 * - 검증 범위: 정적 JS 문법 검사 통과 / 실제 실행은 광고주 계정 키 등록 후 Apps Script에서 확인
 */

function buildNaverSearchAdSignature(timestamp, method, uri, secretKey) {
  const message = timestamp + '.' + method + '.' + uri;
  const rawSig = Utilities.computeHmacSha256Signature(message, secretKey, Utilities.Charset.UTF_8);
  return Utilities.base64Encode(rawSig);
}

function fetchNaverSearchAdKeywords() {
  const props = PropertiesService.getScriptProperties();
  const customerId = props.getProperty('NAVER_SEARCHAD_CUSTOMER_ID');
  const apiKey = props.getProperty('NAVER_SEARCHAD_API_KEY');
  const secretKey = props.getProperty('NAVER_SEARCHAD_SECRET_KEY');
  if (!customerId || !apiKey || !secretKey) {
    throw new Error('스크립트 속성에 검색광고 API 키 2개와 CUSTOMER_ID를 먼저 등록하세요.');
  }

  // TODO 1: 조사할 시드 키워드(쉼표로 최대 5개, 공백 없이)를 수정하세요.
  const HINT_KEYWORDS = '업무자동화,AI에이전트';
  const uri = '/keywordstool';
  const timestamp = String(Date.now());
  const signature = buildNaverSearchAdSignature(timestamp, 'GET', uri, secretKey);

  const url = 'https://api.searchad.naver.com' + uri
    + '?hintKeywords=' + encodeURIComponent(HINT_KEYWORDS) + '&showDetail=1';

  const res = UrlFetchApp.fetch(url, {
    method: 'get',
    headers: {
      'X-Timestamp': timestamp,
      'X-API-KEY': apiKey,
      'X-Customer': customerId,
      'X-Signature': signature
    },
    muteHttpExceptions: true
  });

  if (res.getResponseCode() !== 200) {
    throw new Error('검색광고 API 오류 HTTP ' + res.getResponseCode() + ': ' + res.getContentText());
  }

  const data = JSON.parse(res.getContentText());
  const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('검색광고키워드')
    || SpreadsheetApp.getActiveSpreadsheet().insertSheet('검색광고키워드');

  const rows = [['연관키워드', '월간PC검색수', '월간모바일검색수', '경쟁정도']];
  (data.keywordList || []).slice(0, 50).forEach(function (k) {
    rows.push([k.relKeyword, k.monthlyPcQcCnt, k.monthlyMobileQcCnt, k.compIdx]);
  });

  sheet.clearContents();
  sheet.getRange(1, 1, rows.length, rows[0].length).setValues(rows);
}
