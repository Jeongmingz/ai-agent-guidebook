/**
 * [Lab A3 스타터] NCP NAVER API HUB 데이터랩 검색어 트렌드 -> Google Sheets 수집
 * - 사전 준비: 스크립트 속성에 NCP_API_KEY_ID, NCP_API_KEY 등록 (코드에 키 직접 입력 금지!)
 * - 검증 범위: 정적 JS 문법 검사 통과 / 실제 API 호출은 본인 NCP 키 등록 후 Apps Script에서 확인
 */

function fetchNaverDataLabTrend() {
  const props = PropertiesService.getScriptProperties();
  const keyId = props.getProperty('NCP_API_KEY_ID');
  const keySecret = props.getProperty('NCP_API_KEY');
  if (!keyId || !keySecret) {
    throw new Error('스크립트 속성에 NCP_API_KEY_ID, NCP_API_KEY를 먼저 등록하세요.');
  }

  // TODO 1: 기간과 비교할 자사·경쟁사 키워드 그룹(최대 5개)을 수정하세요.
  const payload = {
    startDate: '2026-06-01',
    endDate: '2026-12-01',
    timeUnit: 'month', // date | week | month
    keywordGroups: [
      { groupName: '자사브랜드', keywords: ['자사브랜드', '자사제품'] },
      { groupName: '경쟁사A', keywords: ['경쟁사A'] }
    ]
  };

  const url = 'https://naverapihub.apigw.ntruss.com/search-trend/v1/search';
  const res = UrlFetchApp.fetch(url, {
    method: 'post',
    contentType: 'application/json',
    headers: {
      'X-NCP-APIGW-API-KEY-ID': keyId,
      'X-NCP-APIGW-API-KEY': keySecret
    },
    payload: JSON.stringify(payload),
    muteHttpExceptions: true
  });

  if (res.getResponseCode() !== 200) {
    throw new Error('API 오류 HTTP ' + res.getResponseCode() + ': ' + res.getContentText());
  }

  const json = JSON.parse(res.getContentText());
  const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('데이터랩트렌드')
    || SpreadsheetApp.getActiveSpreadsheet().insertSheet('데이터랩트렌드');

  const rows = [['그룹명', '기간', '상대검색지수(0~100)']];
  (json.results || []).forEach(function (group) {
    (group.data || []).forEach(function (pt) {
      rows.push([group.title, pt.period, pt.ratio]);
    });
  });

  sheet.clearContents();
  sheet.getRange(1, 1, rows.length, rows[0].length).setValues(rows);
}
