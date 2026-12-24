/* ABN 홈페이지 덧붙임 — 손으로 고치는 곳 (원래 화면 코드는 assets/ 안의 완성본이다)
   1) 상단 메뉴: 「클래스」 다음에 「원데이클래스」를 넣는다.
   2) /abn-cardnews/classes/ : 「우리 가게 메뉴 한 장」 카드 바로 아래에 원데이클래스 추천 카드를 넣는다.
   화면이 그려진 뒤에 붙이고, 다시 그려지면 또 붙인다. */
(function () {
  var MENU = { href: "/abn-cardnews/oneday/", label: "원데이클래스" };
  var CARD = "<section class=\"abn-oneday-feature\" aria-labelledby=\"abn-oneday-feature-title\">\n  <div class=\"abn-oneday-feature__body\">\n    <p class=\"abn-oneday-feature__eyebrow\">원데이클래스 · 2027.01.09(토) 모집 중</p>\n    <h2 id=\"abn-oneday-feature-title\">1/9 내 브랜드 웹사이트 만들기</h2>\n    <p class=\"abn-oneday-feature__desc\">\n      구독 중인 AI로 무신사급 브랜드 웹페이지를 디자인하고, 구글·네이버·챗GPT 노출(SEO·AEO·GEO)까지 2시간 만에 띄웁니다.\n    </p>\n    <p class=\"abn-oneday-feature__meta\">\n      1월 9일(토) 11:00–13:00 · 강남 리네트워크 · 선착순 15명 · 백홍규 직강 · <strong>50,000원 (VAT 포함)</strong>\n    </p>\n    <div class=\"abn-oneday-feature__actions\">\n      <a class=\"abn-oneday-feature__btn abn-oneday-feature__btn--red\" href=\"https://docs.google.com/forms/d/e/1FAIpQLSebFfFDEHMDMLAbzmNW-PLW52kWGZmPqjP1axweNATM9bCTaw/viewform\" target=\"_blank\" rel=\"noopener noreferrer\">\n        신청하기 (구글폼) <span aria-hidden=\"true\">↗</span>\n      </a>\n      <a class=\"abn-oneday-feature__btn abn-oneday-feature__btn--line\" href=\"/abn-cardnews/oneday/website/\">\n        커리큘럼 · 예시 사이트 보기 <span aria-hidden=\"true\">→</span>\n      </a>\n    </div>\n  </div>\n  <a class=\"abn-oneday-feature__media\" href=\"/abn-cardnews/oneday/website/\" aria-label=\"1/9 내 브랜드 웹사이트 만들기 상세 페이지 보기\">\n    <img src=\"/abn-cardnews/oneday/assets/archive09-hero.jpg\" alt=\"가상 의류 브랜드 ARCHIVE 09 쇼케이스 화보\" width=\"1200\" height=\"675\" loading=\"lazy\">\n  </a>\n</section>\n<style>\n  .abn-oneday-feature{display:grid;grid-template-columns:1fr 38%;min-height:240px;margin:0 auto 32px;width:min(1200px,calc(100% - 96px));background:#131313;border:1px solid #2E2E2E;color:#FFFFFF;font-family:inherit;word-break:keep-all;transition:border-color .2s}\n  .abn-oneday-feature:hover{border-color:rgba(255,255,255,.48)}\n  .abn-oneday-feature__body{display:flex;flex-direction:column;justify-content:center;padding:clamp(22px,3vw,42px)}\n  .abn-oneday-feature__eyebrow{margin:0;font-size:13px;font-weight:700;letter-spacing:.04em;color:#D9D9D9}\n  .abn-oneday-feature__body h2{margin:10px 0 10px;font-size:clamp(26px,3vw,40px);font-weight:800;line-height:1.15;letter-spacing:-.045em;color:#FFFFFF}\n  .abn-oneday-feature__desc{margin:0;font-size:15px;line-height:1.62;color:#D9D9D9;max-width:46ch}\n  .abn-oneday-feature__meta{margin:12px 0 0;font-size:13.5px;line-height:1.5;color:#8C8C8C}\n  .abn-oneday-feature__meta strong{color:#FFFFFF;font-weight:700}\n  .abn-oneday-feature__actions{margin-top:22px;display:flex;flex-wrap:wrap;gap:10px}\n  .abn-oneday-feature__btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;min-height:46px;padding:0 20px;font-size:14.5px;font-weight:700;color:#FFFFFF;text-decoration:none;transition:background-color .2s,border-color .2s}\n  .abn-oneday-feature__btn--red{background:#E70101;border:1px solid #E70101}\n  .abn-oneday-feature__btn--red:hover{background:#7E0D12;border-color:#7E0D12}\n  .abn-oneday-feature__btn--line{background:transparent;border:1px solid #2E2E2E}\n  .abn-oneday-feature__btn--line:hover{border-color:#FFFFFF}\n  .abn-oneday-feature__media{display:block;overflow:hidden;background:#000000;border-left:1px solid #2E2E2E}\n  .abn-oneday-feature__media img{display:block;width:100%;height:100%;object-fit:cover;object-position:center 22%;transition:transform .35s}\n  .abn-oneday-feature:hover .abn-oneday-feature__media img{transform:scale(1.03)}\n  @media(max-width:1100px){.abn-oneday-feature{width:calc(100% - 64px)}}\n  @media(max-width:760px){.abn-oneday-feature{width:calc(100% - 40px);grid-template-columns:1fr;margin-bottom:24px}.abn-oneday-feature__media{grid-row:1;border-left:0;border-bottom:1px solid #2E2E2E;aspect-ratio:16/9}.abn-oneday-feature__body{padding:22px 20px 24px}.abn-oneday-feature__btn{flex:1 1 100%}}\n</style>";
  function addMenu() {
    document.querySelectorAll('nav').forEach(function (nav) {
      if (nav.querySelector('a[href$="/abn-cardnews/oneday/"]')) return;
      var cls = Array.prototype.find.call(nav.querySelectorAll('a'), function (a) { return /\/classes\/$/.test(a.getAttribute('href') || ''); });
      if (!cls) return;
      var a = cls.cloneNode(true);
      a.setAttribute('href', MENU.href); a.removeAttribute('aria-current');
      for (var i = 0; i < a.childNodes.length; i++) { var n = a.childNodes[i]; if (n.nodeType === 3 && n.nodeValue.trim()) { n.nodeValue = MENU.label; break; } }
      cls.insertAdjacentElement('afterend', a);
    });
  }
  function addCard() {
    if (!/\/classes\/$/.test(location.pathname) || location.search) return;
    if (document.querySelector('.abn-oneday-feature')) return;
    var food = document.querySelector('.food-feature');
    if (food) food.insertAdjacentHTML('afterend', CARD);
  }
  function run() { addMenu(); addCard(); }
  new MutationObserver(run).observe(document.documentElement, { childList: true, subtree: true });
  document.addEventListener('DOMContentLoaded', run); run();
})();
