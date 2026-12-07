/**
 * [Lab A1 스타터] 구글 트렌드 한국 급상승 검색어 RSS -> Google Sheets 자동 수집
 * - 검증 범위: 정적 JS 문법 검사(node --check) 통과 / 실제 실행은 Google Sheets > 확장 프로그램 > Apps Script에서 수행
 * - 주의: trends.google.com/trending/rss는 비공식 공개 RSS 피드이므로 예고 없이 형식이 변경될 수 있습니다.
 */

function fetchGoogleTrendsKR() {
  // TODO 1: 필요 시 국가 코드(geo)를 변경하세요 (한국: KR, 미국: US, 일본: JP)
  const GEO = 'KR';
  const RSS_URL = 'https://trends.google.com/trending/rss?geo=' + GEO;

  const sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName('구글트렌드')
    || SpreadsheetApp.getActiveSpreadsheet().insertSheet('구글트렌드');

  const response = UrlFetchApp.fetch(RSS_URL, { muteHttpExceptions: true });
  if (response.getResponseCode() !== 200) {
    throw new Error('RSS 호출 실패 (HTTP ' + response.getResponseCode() + ') — 사내망 차단 또는 주소 변경 확인 필요');
  }

  const xml = XmlService.parse(response.getContentText('UTF-8'));
  const root = xml.getRootElement();
  const channel = root.getChild('channel');
  const htNs = XmlService.getNamespace('ht', 'https://trends.google.com/trending/rss');
  const items = channel.getChildren('item');

  const rows = [['수집시각', '순위', '급상승 키워드', '추정 검색량', '관련 뉴스 제목', '뉴스 URL']];
  const now = Utilities.formatDate(new Date(), 'Asia/Seoul', 'yyyy-MM-dd HH:mm');

  // TODO 2: 가져올 최대 개수(기본 20개)를 조정해 보세요.
  const MAX_ITEMS = 20;
  for (let i = 0; i < Math.min(items.length, MAX_ITEMS); i++) {
    const item = items[i];
    const title = item.getChildText('title') || '';
    const traffic = item.getChildText('approx_traffic', htNs) || '';
    const newsItem = item.getChild('news_item', htNs);
    const newsTitle = newsItem ? (newsItem.getChildText('news_item_title', htNs) || '') : '';
    const newsUrl = newsItem ? (newsItem.getChildText('news_item_url', htNs) || '') : '';
    rows.push([now, i + 1, title, traffic, newsTitle, newsUrl]);
  }

  sheet.clearContents();
  sheet.getRange(1, 1, rows.length, rows[0].length).setValues(rows);
}
