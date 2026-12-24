# AI 커머스·쇼핑·결제(에이전틱 커머스) — 2026년 9월 1일 ~ 10월 18일

## Q1. 뉴스레터 후보 주제 3–5개 (각각 '무엇이 바뀌고 있나'에 대한 주장 + 사장님에게 의미)

### Takeaway
9~10월의 핵심 변화는 **"AI가 대신 사러 오기 시작했고, 플랫폼마다 그 AI 손님에게 문을 열지 닫을지 갈렸다"**는 것이다. 해외(Shopify·Google·Meta)는 AI 결제를 기본값으로 켜는 반면, 국내(네이버·쿠팡·카카오)와 아마존은 외부 AI를 막고 자기 AI 안에서 결제를 붙이는 중이다(네이버 연내 시범, 카카오 12월 이후 비공개 테스트). 연말 대목(K-세일페스타 10/29~11/15, 빼빼로데이, 블랙프라이데이 11/27)은 "AI가 비교해 주는 첫 시즌"이 될 가능성이 높지만, 한국 수치는 아직 얇다.

**검증 방식 주의:** 이 환경에서는 기사 원문 페이지 접속이 이그레스 프록시에 막혀(connect_rejected) WebFetch가 전부 실패했다. 아래 사실은 모두 WebSearch 결과(검색 요약·발췌) 기준이며, 서로 다른 매체 2곳 이상에서 확인되면 '교차확인', 1곳뿐이면 **[단일 출처]**로 표시했다. 9월 1일 이전 자료는 **[배경]**으로 표시했다.

**이전 호와 관련된 중요한 정정 포인트:** 이전 호(1)에 "카카오톡 대화 안 주문·결제와 ChatGPT 쇼핑이 시작됐다"는 한 줄이 있었다면, 이번 조사 기준으로는 **정확하지 않다.** (a) 카카오톡-쿠팡이츠 AI 주문은 8월 6일 발표만 됐고 출시일 미정, 10월 13일 공개된 '카나나 스페이스'는 사전신청 후 12월 이후 비공개 베타(CBT)이며 주문·결제 기능은 이번 공개에 포함되지 않았다는 보도도 있다. (b) ChatGPT는 2026년 3월 24일 대화 안 결제(Instant Checkout)를 축소하고 "상품 탐색 + 판매자 자체 결제"로 방향을 바꿨다. 10월 1일 출시된 것은 '가상 착용(입어보기)·즐겨찾기'이지 결제가 아니다. 후보 B를 정정 겸 심화 꼭지로 쓸 수 있다.

### Cited Findings

#### 후보 A. AI 손님 '출입문 전쟁' — 해외는 열고, 국내·아마존은 닫는다
- **한 줄 논지(KR):** "AI가 손님 대신 사러 오는데, 아마존·네이버·쿠팡은 문을 닫고 쇼피파이·구글은 문을 열었다 — 어디서 파느냐가 AI 손님을 받을 수 있느냐를 가른다."
- 아마존은 2026년 9월 20일부터 메타의 AI 에이전트 '뮤즈(Muse)'의 Amazon.com 쇼핑을 차단했다. 근거: 메타가 사전 통보하지 않았고, 뮤즈가 자신이 AI 에이전트임을 밝히지 않으며, 고객 로그인 정보를 저장하는 것으로 보인다는 것. 메타는 뮤즈가 비밀번호·결제수단을 보지 않고 Stripe Link의 일회용 카드로 결제한다고 반박하며 철수 요구를 거부 — [TechRepublic](https://www.techrepublic.com/article/news-amazon-blocks-meta-muse/); [Forbes, 2026-09-21](https://www.forbes.com/sites/jonmarkman/2026/09/21/amazon-blocks-metas-new-muse-ai-agent-from-shopping-on-amazoncom/); [Techmeme(GeekWire 인용), 2026-09-21](https://www.techmeme.com/260921/p9)
- 아마존은 구글·오픈AI의 쇼핑 에이전트도 막을 계획이라는 보도 — [TechSpot](https://www.techspot.com/news/113981-amazon-blocked-meta-muse-agentic-ai-shopping-service.html) **[단일 출처]**
- 네이버는 "외부 AI 에이전트의 네이버 내 상품 검색과 데이터 접근을 허용하지 않고 있다. 현재로서는 이러한 정책을 변경할 계획이 없다"고 9월 30일 밝힘(뮤즈는 아직 국내 미출시) — [뉴시스, 2026-09-29/30](https://www.newsis.com/view/NISX20260929_0003807589); [다음 전재](https://v.daum.net/v/20260930060229799)
- 한국경제TV는 네이버가 플러스스토어 상품뿐 아니라 블로그·카페 콘텐츠 접근까지 막고 있으며, 배경은 국내 쇼핑 데이터 외부 유출 우려라고 보도 — [한국경제TV 단독(다음)](https://v.daum.net/v/by9qHVIkFP)
- 카카오는 카카오톡 선물하기 연동을 제한, 쿠팡은 외부 AI의 앱 내 결제를 차단 — [아이보스](https://www.i-boss.co.kr/ab-2877-18171); 서울신문은 "쿠팡과 네이버는 외부 AI 에이전트의 접근을 허용하지 않는다"고 보도 — [서울신문, 2026-10-14](https://www.seoul.co.kr/news/economy/distribution/2026/10/14/20261014032003). 반면 더스쿠프는 쿠팡이 특정 외부 AI를 공개적으로 지목해 차단하지는 않았다고 씀 — [더스쿠프](https://www.thescoop.co.kr/news/articleView.html?idxno=311847) (쿠팡 공식 발표 원문은 못 찾음)
- G마켓은 "선별적 개방", SSG닷컴은 관망 [배경, 8월 25일] — [네이트(이데일리 전재)](https://news.nate.com/view/20260825n24985)
- 반대편: Shopify는 9월 28일 브라우저에서 돌아가는 AI 에이전트가 판매자 사이트 결제를 끝낼 수 있게 열었다(get_checkout·update_checkout·complete_checkout 도구, 구매자 승인 후 주문) — [TechCrunch, 2026-09-28](https://techcrunch.com/2026/09/28/shopify-opens-checkout-to-browser-based-ai-agents/); [The AI Insider, 2026-09-30](https://theaiinsider.tech/2026/09/30/shopify-opens-checkout-to-browser-based-ai-agents-as-rivals-block-agentic-shopping/) (한 블로그는 9월 29일로 표기 — 날짜 1일 차이)
- 구글은 9월 18일부터 미국 적격 Shopify 판매자의 상품을 AI 모드·제미나이 안에서 바로 살 수 있게 **기본값 '켜짐'**으로 적용했고 9월 22일 안내 메일 발송, 끄려면 판매자가 직접 Sales channels > Agentic에서 해제 — [ppc.land](https://ppc.land/google-switched-on-ai-mode-checkout-for-shopify-stores-without-asking/); [Search Engine Land](https://searchengineland.com/google-opens-native-ai-checkout-to-eligible-shopify-merchants-490407); [Shopify 도움말](https://help.shopify.com/en/manual/online-sales-channels/agentic-storefronts/google)
- 국내 자사몰 쪽 신호: 카페24 고객사 쇼핑몰의 생성형 AI 경유 방문이 2026년 2분기 약 85만 건(전년 대비 +72%), 그중 ChatGPT 약 62만 건(73%), 제미나이 7.8배, AI 경유 구매전환율 0.50%→0.85%, 주문 +195%, AI 유입의 57.4%가 메인이 아닌 상품 상세페이지로 직접 진입 [배경, 7월 28일] — [이데일리](https://edaily.co.kr/News/Read?mediaCodeNo=257&newsId=03831046645519112); [디지털데일리](https://www.ddaily.co.kr/page/view/2026072809065567332); [전자신문](https://www.etnews.com/20260728000148)
- 카페24는 2월 국내 이커머스 플랫폼 최초로 'ChatGPT 앱'을 내고, 카페24 사업자 상품정보를 추가 신청·비용 없이 자동 연동한다고 밝힘 [배경] — [서울경제](https://www.sedaily.com/article/20011537); [네이트](https://news.nate.com/view/20260223n25940)
- **[판단] 사장님에게 의미:** 같은 상품이라도 "어디에 올려 두었나"에 따라 AI 손님이 닿는 경로가 다르다. 네이버·쿠팡 입점 셀러는 당분간 **플랫폼 내부 AI**(네이버 쇼핑 에이전트, 쿠팡 AI 비교·리뷰 요약)에만 노출되고, ChatGPT·제미나이 같은 외부 AI 유입은 주로 **자사몰(카페24·아임웹·Shopify 등)과 공개 웹페이지**로 들어온다. 스마트스토어만 운영하는 사장님이라면 자사몰·브랜드 페이지를 "AI가 읽을 수 있는 두 번째 진열대"로 검토할 시점.
- **[판단] 시의성:** 10/23 발행 **5점**, 10/30 발행 **4점** (9/20~10/14 연속 보도, 논쟁 진행 중).
- **[판단] 중복 메모:** 이전 호 (1)은 "AI가 가게를 추천한다"였고, 이 후보는 "플랫폼이 AI 손님을 막거나 연다"는 다른 각도 — **중복 낮음.**

#### 후보 B. 국내 'AI 대화 속 결제' 시간표 — 네이버 연내 시범, 카톡 12월 이후, 다음 내년 초
- **한 줄 논지(KR):** "'AI야, 이거 사 줘'가 국내에서도 결제 단계로 들어간다 — 다만 아직은 시범이고, 연말~내년 설이 첫 시험대다."
- 머니투데이 단독: 네이버는 올해 안에 일부 상품군에서 AI 쇼핑 에이전트 안 결제를 시범 도입("결제는 아직 에이전트 안에서 이뤄지지 않는다"), 업스테이지가 운영하는 다음은 "내년 초 베타 오픈 예정". 네이버 에이전트의 일평균 대화 세션은 6월 대비 9월 17일까지 +60%, 거래액 +82% — [머니투데이, 2026-09-21](https://www.mt.co.kr/tech/2026/09/21/2026092109174890300); [네이트 전재](https://m.news.nate.com/view/20260921n14503)
- 파이낸셜뉴스/연합: 출시 초기인 3월 대비 8월 MAU·일평균 대화 수 각 약 5배, 에이전트 경유 일평균 거래액 약 4배. 기존엔 추천 상품을 누르면 스마트스토어 상품 페이지로 넘어가야 했던 불편을 '에이전트 내 결제'로 해소. 4분기에 FAQ형 선제 안내 추가, 연내 PC 확대, 실제 구매 후기로 추천 근거 강화, 주소지 기준 '원하는 날짜 도착' 추천 이미 탑재 — [파이낸셜뉴스, 2026-09-27](https://www.fnnews.com/news/202609270633124595); [네이트, 2026-09-27](https://news.nate.com/view/20260927n09100)
  - 두 기사의 수치는 기준 시점(3월 vs 6월)이 달라 모순은 아니다.
- 카카오는 10월 13~14일 if(kakao)26에서 카카오톡 안 AI 비서 '카나나 스페이스'와 PC용 에이전트 제작 도구 '칸바스'를 공개. 사전신청을 받고 12월 이후 일부 이용자 대상 CBT. 주문·선물·예약·송금으로 확장 계획, 결제 같은 중요한 작업은 사용자가 최종 승인하도록 설계 — [FETV](https://www.fetv.co.kr/news/articleView.html?idxno=311672); [아이티데일리](https://www.itdaily.kr/news/articleView.html?idxno=242144); [한국일보, 2026-10-13](https://www.hankookilbo.com/news/article/A2026101314230005824); [뉴스핌, 2026-10-13](https://www.newspim.com/news/view/20261013000547)
  - **상충:** 한국일보 등은 "생수 주문해줘 → 상품 선택·쿠폰 적용·결제" 시연을 소개했지만, 다른 보도는 주문·결제 기능이 이번 공개에 포함되지 않았다고 전함(검색 요약 기준). 즉 '시연'과 '출시'를 구분해야 함.
- 카카오-쿠팡이츠 AI 배달 주문은 8월 6일 2분기 실적 발표에서 공개됐으나 "구체적인 출시 시기는 아직 정해지지 않았다"(쿠팡이츠), 연말까지 카카오 AI MAU 1000만 명·2027년 수익화 목표 [배경] — [아시아경제, 2026-08-06](https://www.asiae.co.kr/article/2026080610594278384); [한국경제, 2026-08-06](https://www.hankyung.com/article/2026080692471); [브릿지경제](https://www.viva100.com/article/20260806500850)
- 카카오페이는 9월 15일 AI 에이전트가 한도·정책이 설정된 지갑으로 스테이블코인 결제를 하는 '에이전틱 결제'를 구매·판매 양쪽에서 실증(x402 프로토콜 기반), 국내 핀테크 유일 x402 재단 참여, 카나나와의 결제 연동 준비 중. 상용화 시점 미정 — [뉴스핌, 2026-09-15](https://www.newspim.com/news/view/20260915000308); [KMJ](https://www.kmjournal.net/news/articleView.html?idxno=13638); [네이트](https://m.news.nate.com/view/20260915n21803)
- 배달·예약 쪽: 배민은 10월 1일부터 가게배달 주문의 배달 예상시간을 AI가 산출(점주는 조리시간만 입력, 최근 2주 가게별 배달 현황·지역 혼잡도 등 58가지 데이터 사용) — [한국NGO신문](https://www.ngonews.kr/news/articleView.html?idxno=239263); [CWN](https://www.cwn.kr/news/articleView.html?idxno=57459). 네이버는 배민 지분 인수 대신 쇼핑 에이전트에 집중 — [뉴스핌, 2026-09-22](https://www.newspim.com/news/view/20260922000891). 미국 도어대시는 앱 없이 문자로 주문·결제하는 AI 에이전트 대기자 접수 — [글로벌이코노믹, 2026-09-30](https://www.g-enews.com/article/Global-Biz/2026/09/2026093022153780489a1f309431_1) **[단일 출처]**
- **[판단] 사장님에게 의미:** 결제가 AI 대화창 안으로 들어오면 손님은 상세페이지를 끝까지 보지 않고 산다. 그러면 **옵션·재고·배송 도착일·교환/반품 조건**이 틀리면 바로 클레임이 된다. 네이버 셀러는 '시범 상품군' 공지를, 배달 가게는 카톡-쿠팡이츠 연동 출시를 지켜보되, 지금 당장 할 일은 "AI가 읽어도 오해 없는 정보"로 정리하는 것.
- **[판단] 시의성:** 10/23 **4점**, 10/30 **4점** (네이버 시범이 그 사이 시작되면 5점).
- **[판단] 중복 메모:** **중복 중~높음.** 이전 호 (1)의 "카톡·ChatGPT 주문·결제 시작" 한 줄, 10/17 뉴스 덱(카카오 전략·쿠팡이츠·1000만 MAU)과 겹친다. 차별점은 ① 국내 3사 시간표를 한 장에 정리, ② "아직 시작 안 했다"는 **정정**, ③ 네이버 실적 수치(5배·4배, +60%·+82%). 정정이 필요하다면 이 꼭지가 적합.

#### 후보 C. AI가 지갑을 들고 온다 — 결제사들이 "누가 승인했나, 잘못 사면 누가 책임지나" 규칙을 만드는 중
- **한 줄 논지(KR):** "AI 대리 결제의 관건은 기술이 아니라 '승인과 책임' — 카드·결제사가 AI 손님 인증 규칙을 깔고 있다."
- 아메리칸익스프레스: 10월 6일 가맹점용 'Amex Business Playbook for Agentic Commerce' 공개, AI 구매가 잘못됐을 때 보상하는 'Agent Purchase Protection'을 계획(ACE 키트로 등록된 에이전트 + 카드회원 구매 의도 인증 시에만, 조건 미확정). 10월 13일 'Intent Intelligence Framework' 공개 — 고객의 구매 지시·제약(가맹점, 최대 예산 등)을 담은 Intent ID와 Proof of Intent Token 생성 — [BusinessWire, 2026-10-13](https://www.businesswire.com/news/home/20261013636634/en/American-Express-Publishes-Intent-Intelligence-Framework-for-Trusted-Agentic-Commerce); [Amex 뉴스룸](https://www.americanexpress.com/en-us/newsroom/articles/innovation/intent-intelligence-framework-agentic-commerce.html); [Yahoo Finance(플레이북)](https://finance.yahoo.com/technology/ai/articles/american-express-telling-merchants-prepare-134818873.html); [Digital Transactions](https://www.digitaltransactions.net/amexs-next-step-for-agentic-commerce-is-a-framework-forters-agentic-verification-move/)
- Stripe: 9월 8일 메타 뮤즈가 Link로 결제 가능하다고 발표 — Link 가능 사업자 100만 곳 이상, 그 밖의 가맹점엔 일회용 가상카드 — [AICV 브리프, 2026-09-10](https://aicoachellavalley.com/briefs/2026-09-10-stripe-link-agent-wallet-single-use-cards/); 뮤즈 쇼핑은 9월 23일 발표, 메타가 거래당 소액 수수료, 사용자 승인 카드 확인 후 결제 — [TechCrunch, 2026-09-23](https://techcrunch.com/2026/09/23/everything-new-coming-to-metas-ai-agent-muse/); [TradersUnion](https://tradersunion.com/news/financial-news/show/3643356-meta-muse-shopping-checkout-partnerships/)
- PayPal: 10월 15일 AI 쇼핑앱 Glance와 제휴, 미국 이용자가 앱 안에서 상품 탐색·장바구니·PayPal 결제(Glance는 전 세계 6천만 대 이상 모바일·CTV 기기에 탑재) — [BusinessWire, 2026-10-15](https://businesswire.com/news/home/20261015403540/en/Glance-and-PayPal-Bring-AI-Powered-Shopping-and-Checkout-to-Tens-of-Millions-of-U.S.-Consumers); [Benzinga](https://www.benzinga.com/markets/tech/26/10/62417892/paypal-teams-up-with-glance-to-turn-ai-shopping-discovery-into-instant-purchases)
- 국내: 카카오페이 x402 실증(9/15, 후보 B 참조). 금융당국은 AI 에이전트가 추천·가입·결제까지 맡는 데 대비해 책임·권한 규율체계를 검토하고 하반기 TF를 꾸린다고 밝힘 — [이데일리](https://edaily.co.kr/News/Read?mediaCodeNo=257&newsId=04683846645483032); 금융권이 "지갑을 넘겨도 통제권은" 새 원칙 모색 — [이투데이, 2026-10-11](https://www.etoday.co.kr/news/view/2634345). 10월 기준 확정된 AI 에이전트 결제 전용 규정은 확인 못 함.
- 현실 점검: Checkout.com 2026 보고서 — 가맹점 89%가 준비 중이지만 거래의 3%만 AI 에이전트 관여(2차 인용) — [Matt Britton](https://www.mattbritton.com/blog-posts/agentic-commerce-reality-check-enterprise-adoption-gap); [Primer](https://www.primer.io/blog/agentic-commerce-for-merchants). Accertify는 완전 자율 결제는 1% 미만(베이시스포인트 수준)이라고 반박 — [Accertify](https://www.accertify.com/resource/agentic-ai-fraud-and-commerce-dont-panic-but-do-prepare/)
- **[판단] 사장님에게 의미:** 당장 바꿀 시스템은 거의 없다(PG사가 처리). 다만 "AI가 잘못 산 주문"의 환불 요청이 오면 기준이 필요하다 → **취소·반품·교환 정책을 짧고 명확하게 문장으로** 적어 두는 것이 분쟁 예방책. 결제대행사(토스페이먼츠·네이버페이·카카오페이) 공지를 챙길 것.
- **[판단] 시의성:** 10/23 **3점**, 10/30 **3점** (해외 발표는 신선하나 국내 사장님에게는 추상적).
- **[판단] 중복 메모:** 이전 호에 결제 인프라 각도는 없었음 — **중복 낮음.** 단독 꼭지보다 후보 B의 한 장(슬라이드)으로 흡수하는 편이 나을 수 있음.

#### 후보 D. AI 손님은 '사는 단계'에서 데이터를 본다 — 재고·옵션·배송일·반품 정책이 빠지면 목록에서 빠진다
- **한 줄 논지(KR):** "AI 비서가 대신 사게 되면, 상세페이지의 '감성'보다 재고·옵션·도착일·반품 조건 같은 '정확한 데이터'가 판매를 가른다."
- Shopify 커뮤니티(9월 14일 스레드): 정책 페이지 누락이나 빈약한 상품 데이터 때문에 관리자 경고 없이 AI 카탈로그에서 빠질 수 있다는 문제 제기 — [Shopify Community](https://community.shopify.com/t/has-anyone-actually-seen-ai-referred-orders-chatgpt-shopping-in-their-shopify-analytics-yet/681884) **[단일 출처, 커뮤니티 글, 검색 요약 기준]**
- AI 직접 결제(구글·Shopify 에이전틱 스토어프런트)에서는 구글 애널리틱스·맞춤 픽셀이 다 작동하지 않고 서버 간 이벤트만 잡힌다는 지적 — [xgentech 가이드](https://xgentech.net/blogs/resources/shopify-agentic-storefronts-settings-guide) **[단일 출처, 블로그]**
- 네이버 쇼핑 에이전트는 스마트스토어 리뷰 평점·후기를 근거로 추천하고 최근 구매 리뷰가 많은 상품에 '판매 많은', '가성비 좋은' 태그를 붙임, 블로그·카페 UGC로 트렌드 파악 [배경, 3월] — [네이트(3/24)](https://m.news.nate.com/view/20260324n30735); [네이트(3/15)](https://m.news.nate.com/view/20260315n06229). 4분기 FAQ형 안내 추가·실제 후기로 추천 근거 강화·도착일 기준 추천 — [파이낸셜뉴스, 2026-09-27](https://www.fnnews.com/news/202609270633124595)
- 네이버 스마트스토어 '스토어 콘텐츠' 도입(판매자가 직접 소개·홍보 콘텐츠 제작, 스토어 여러 지면 노출) — [전자신문, 2026-10-13](https://www.etnews.com/20261013000155); [서울경제TV, 2026-10-15](https://www.sentv.co.kr/article/view/sentv202610150151)
- 11번가 'AI 검색'은 가격 경쟁력·배송비·배송 속도·구매 후기를 종합해 5개 안팎 상품을 추리며, 구매전환율이 기존 통합검색 대비 2배 이상(회사 발표) [배경, 8월 18일] — [브릿지경제](https://www.viva100.com/article/20260818500196); [ZDNet Korea, 2026-08-19](https://zdnet.co.kr/view/?no=20260819171442)
- 카페24: AI 유입의 57.4%가 상품 상세페이지로 직접 진입, 전환율 0.85% [배경] — [디지털데일리](https://www.ddaily.co.kr/page/view/2026072809065567332)
- NIQ는 9월 2일 'AI 쇼핑 측정' 공동 지표(소비자 의도·에이전틱 진열 노출·상품 콘텐츠 준비도·AI 유입·AI 전환)를 발표, 첫 버전은 2026년 4분기 일부 카테고리·시장부터 — [eWeek](https://www.eweek.com/news/agentic-commerce-product-data/)
- ChatGPT 입어보기(10/1): 셀카·전신 사진으로 착용 모습, 핏·사이즈는 보장하지 않음 — [Android Authority, 2026-10-01](https://www.androidauthority.com/chatgpt-virtual-try-on-shopping-feature-3718219/); 대부분 매체가 '전 세계 출시'로 보도했으나 공식 국가 목록은 없음 — [The Keyword](https://www.thekeyword.co/news/chatgpt-virtual-try-on-shopping); [Zeebiz](https://www.zeebiz.com/technology/news-chatgpt-introduces-virtual-try-on-feature-globally-here-is-how-the-new-shopping-tool-works-403265)
- **[판단] 사장님에게 의미(체크리스트 후보):** ① 옵션명·재고·가격을 플랫폼마다 일치 ② "몇 시까지 주문하면 언제 도착" 문장 명시(네이버는 도착일 기준 추천) ③ 교환·반품·A/S 조건을 이미지가 아닌 **텍스트**로 ④ 자주 묻는 질문 5개를 상세페이지에(네이버 4분기 FAQ 기능 대비) ⑤ 리뷰 답글로 사이즈·용도 정보 보강 ⑥ 의류는 착용 사진·실측 표기(입어보기 대비) ⑦ 자사몰은 AI 경유 유입을 따로 확인.
- **[판단] 시의성:** 10/23 **5점**(대목 직전 점검표), 10/30 **4점**.
- **[판단] 중복 메모:** **중복 중~높음.** 10/18 도메인 덱의 결론이 "AI가 고르는 가게는 정보가 정리된 가게 — 상세페이지를 사이즈·소재·용도 글로"였다. 반드시 각도를 바꿔야 함: '추천받는 단계'가 아니라 **'AI가 결제하는 단계'에서 필요한 데이터(재고·옵션·도착일·정책 일치)** 와 **측정(AI 유입 확인)** 으로 심화. 단독보다 후보 E의 실행 파트로 합치는 것을 권장.

#### 후보 E. 올해 연말 대목은 'AI가 비교해 주는 첫 시즌' — K-세일페스타·빼빼로데이·블프 준비법이 바뀐다
- **한 줄 논지(KR):** "올해 연말 대목은 손님이 AI에게 '제일 싼 거, 제때 오는 거'를 물어보는 첫 시즌 — 할인 폭만큼 'AI가 읽을 수 있는 할인 정보'가 중요하다."
- Adobe(9월 28일): 미국 온라인 연말 매출(11/1~12/31) 2,751억 달러(+6.7%), 사이버먼데이 151억 달러 최대, **AI 경유 트래픽 전년 대비 +130%** 전망. 8월 AI 트래픽 +127%, AI 경유 방문자의 방문당 매출이 비AI 대비 43% 높음, AI 쇼핑 경험자 77% "구매 확신 증가", 69% "반품 가능성 감소" — [Bloomberg, 2026-09-28](https://www.bloomberg.com/news/articles/2026-09-28/ai-assisted-shopping-to-rise-130-during-holidays-adobe-says); [Digital Commerce 360, 2026-09-29](https://www.digitalcommerce360.com/2026/09/29/adobe-projection-2026-online-holiday-sales-275-billion/); [Adobe](https://business.adobe.com/resources/holiday-shopping-report.html)
  - 주의: 130%는 증가율이지 점유율이 아님, AI 트래픽 절대량은 아직 작음 — [Search Engine Watch](https://searchenginewatch.com/adobe-expects-ai-shopping-referrals-to-more-than-double-this-holiday-season/). 추수감사절 증가율은 Adobe 141% vs DC360 159%로 **상충**.
- Salesforce 2026 연말 전망: 연말 이커머스 트래픽의 20%가 AI 에이전트발(소비자 봇·백엔드 에이전트·가격 비교 스크래퍼 포함), 쇼핑객 절반이 구매 여정 중 AI 비서 사용(전년 대비 +67%), 사이버 위크까지 이커머스 사이트 3곳 중 1곳이 자체 쇼핑 에이전트 탑재 — [Salesforce](https://www.salesforce.com/blog/holiday-retail-predictions-2026/)
- Infobip: 블프·사이버먼데이 기간 소비자 63%가 쇼핑에 AI 사용 경험, 용도는 제품 비교 73.4%·맞춤 할인 찾기 67.8% — [Agile Brand Guide](https://agilebrandguide.com/infobip-predicts-7-3-billion-black-friday-and-cyber-monday-interactions-as-ai-reshapes-the-2026-shopping-season/) **[단일 출처]**
- K-세일페스타(코리아세일페스타에서 개명, 코리아그랜드페스티벌의 쇼핑 부문): 10월 29일~11월 15일 18일간, 참여기업 모집 9월 4일~10월 25일 무료. 참여 명단은 미발표("2,600여 개사"는 2024년 수치이므로 인용 금지) — [Businesskorea](https://www.businesskorea.co.kr/news/articleView.html?idxno=276144); [교수신문](https://www.kyosu.net/news/articleView.html?idxno=209853); [더퍼블릭](https://www.thepublic.kr/news/articleView.html?idxno=317560)
- 블랙프라이데이 11월 27일, 사이버먼데이 11월 30일 — [뱅크샐러드](https://www.banksalad.com/articles/%EB%B8%94%EB%9E%99%ED%94%84%EB%9D%BC%EC%9D%B4%EB%8D%B0%EC%9D%B4-%EC%84%B8%EC%9D%BC%EA%B8%B0%EA%B0%84%EA%B3%BC-%ED%95%B4%EC%99%B8%EC%A7%81%EA%B5%AC-%EA%BF%80%ED%8C%81)
- 국내 신호: 네이버 에이전트 거래액 6월→9월 +82%, 연내 결제 시범 — [머니투데이, 2026-09-21](https://www.mt.co.kr/tech/2026/09/21/2026092109174890300). 단, 한국 소비자는 신중: AI 쇼핑 어시스턴트를 주요 쇼핑 수단으로 쓰는 비율 한국 7% vs 글로벌 14%, 탐색 시작점은 마켓플레이스 59%·검색엔진 20% [배경] — [매드타임스(크리테오)](https://www.madtimes.co.kr/news/articleView.html?idxno=27972); 생성형 AI 이용자의 49.9%가 AI 추천으로 구매 경험, 71.1%는 AI 추천을 별도 검색으로 재확인 [배경, 8월 18일] — [다음(프레인글로벌·한국PR학회)](https://v.daum.net/v/20260818160145992)
- **[판단] 사장님에게 의미:** ① 행사가·쿠폰·기간을 이미지 배너가 아니라 **상품명/상세 텍스트**에도 적기(AI는 배너 이미지를 잘 못 읽음 — 일반 원칙, 출처 없음) ② 빼빼로데이(11/11)·연말 선물은 "언제까지 주문하면 도착"을 명시(네이버 도착일 추천) ③ 플랫폼마다 행사가 일치(한국 손님 71%가 AI 답을 다시 검색해 확인) ④ 리뷰 답글·FAQ로 선물용·용량·포장 정보 보강 ⑤ 자사몰은 AI 경유 유입을 별도 확인. 다만 한국은 AI 쇼핑 비중이 아직 낮아 "대목 매출이 AI로 뒤집힌다"고 과장하면 안 됨.
- **[판단] 시의성:** 10/23 **5점**(K-세일페스타 개막 1주 전), 10/30 **4점**(개막 직후, 빼빼로데이·블프 전).
- **[판단] 중복 메모:** 이전 호에 연말 시즌 각도 없음 — **중복 낮음.** 후보 D(데이터 체크리스트)를 실행 파트로 결합하면 이전 호 (1)과의 중복을 '시즌 실행'으로 넘어설 수 있음.

### Inferences
- **추천 조합:** 10/23 호 → **E(+D 체크리스트)** "연말 대목, AI가 비교하는 첫 시즌"이 시의성·실용성 최상. 10/30 호 → **A** "AI 손님 출입문 전쟁"(가장 새로운 각도, 국내 플랫폼 실명 사례 풍부). **B**는 네이버 결제 시범이 실제로 시작되는 주에 맞추거나, 이전 호 한 줄 정정이 필요하면 짧게 넣는 것이 좋다. **C**는 B 안의 한 장으로 흡수 권장.
- 국내는 "닫힌 정원(자체 AI + 자체 결제)" 모델로, 해외는 "개방형 프로토콜(UCP·ACP) + 기본값 켜짐" 모델로 갈라지고 있다. 소상공인에게는 채널 분산(플랫폼 + 자사몰)의 근거가 된다.
- 구글이 인도에서 Flipkart 상품의 제미나이·AI 모드 구매를 시험 중(9/26)인 것은 미국 밖 아시아 시장으로의 확장 신호지만, 한국 적용 일정은 확인되지 않았다 — [TechCrunch, 2026-09-26](https://techcrunch.com/2026/09/26/google-tests-buying-from-walmart-owned-flipkart-through-gemini-and-ai-mode-in-india/)

### Gaps
- 원문 기사 접속 불가(프록시 차단)로 모든 수치는 검색 요약 기준. 특히 네이버 수치(5배·4배, +60%·+82%), Checkout.com 89%/3%, Adobe 추수감사절 수치는 발행 전 원문 확인 권장.
- 이전 호에 실제로 어떤 문장이 실렸는지 이 노트 작성 중 확인하지 않음(로컬 덱 파일 10/17·10/18만 확인). 10/18 도메인 덱 캡션의 "대화 안에서 산다… 챗GPT·메타가 이번 달 시작"은 메타 메신저 결제가 **미국·캐나다·멕시코 테스트**라는 점을 빠뜨렸고, ChatGPT는 결제가 아닌 '입어보기'임 — 후속 호에서 표현 주의.

## Q2. 9~10월 각 플랫폼이 무엇을 출시·테스트했나 (날짜·시장·숫자)

### Takeaway
해외는 Shopify(9/28 브라우저 에이전트 결제 개방), 구글(9/18~22 AI 모드 결제 기본값 켜짐, 미국), 메타(9/23 뮤즈 쇼핑, 10/6 메신저 결제 테스트), ChatGPT(10/1 입어보기·즐겨찾기)가 움직였고, 아마존은 9/20 뮤즈를 차단했다. 국내는 네이버(연내 에이전트 내 결제 시범 예고), 카카오(10/13 카나나 스페이스 공개, 12월 이후 CBT), 쿠팡(외부 AI 결제 차단, 자체 AI 비교·요약 강화), 배민(10/1 AI 배달시간 예측)이 핵심이고 토스는 커머스 AI 출시가 확인되지 않았다.

### Cited Findings
**OpenAI / ChatGPT**
- 10월 1일 ChatGPT 쇼핑 결과의 의류·잡화에 'Try On(입어보기)' 버튼, 셀카·전신 사진 업로드, 핏·사이즈 보장 안 함 — [Android Authority, 2026-10-01](https://www.androidauthority.com/chatgpt-virtual-try-on-shopping-feature-3718219/); 즐겨찾기(Favorites)로 앱 보관함에 상품 저장 — [TechBriefly, 2026-10-02](https://techbriefly.com/2026/10/02/openai-chatgpt-virtual-try-on-favorites-shopping/); [Adgully, 2026-10-01](https://www.adgully.com/post/21646/openai-launches-ai-virtual-try-on-and-favorites-library-in-chatgpt-shopping-push)
- [배경] 3월 24일 Instant Checkout에서 후퇴, "판매자가 자체 결제를 쓰게 하고 우리는 상품 탐색에 집중". 판매자 온보딩·정확한 상품 데이터·다품목 장바구니·멤버십 연결의 어려움이 이유로 보도 — [CNBC, 2026-03-24](https://www.cnbc.com/2026/03/24/openai-revamps-shopping-experience-in-chatgpt-after-instant-checkout.html); [Search Engine Land](https://searchengineland.com/chatgpt-instant-checkout-plan-change-471033)
- 9~10월 ChatGPT 결제 관련 신규 발표는 찾지 못함.

**Google**
- 9월 18일부터 미국 적격 Shopify 판매자 대상 AI 모드·제미나이 내 직접 결제 기본값 켜짐, 9월 22일 안내 메일, 판매자가 수동 해제 — [ppc.land](https://ppc.land/google-switched-on-ai-mode-checkout-for-shopify-stores-without-asking/); [Search Engine Land](https://searchengineland.com/google-opens-native-ai-checkout-to-eligible-shopify-merchants-490407)
- 9월 26일 인도에서 Flipkart 일부 상품을 제미나이·AI 모드로 구매하는 테스트 — [TechCrunch](https://techcrunch.com/2026/09/26/google-tests-buying-from-walmart-owned-flipkart-through-gemini-and-ai-mode-in-india/)
- [배경] 1월 11일 NRF에서 UCP(Universal Commerce Protocol) 발표, Shopify·Etsy·Wayfair·Target·Walmart 공동 개발, 판매자가 '판매 주체(Merchant of Record)'로 고객 데이터 보유 — [Search Engine Land](https://searchengineland.com/google-universal-commerce-protocol-467290); [Google 개발자 문서](https://developers.google.com/merchant/ucp); 브랜드 AI 상담 'Business Agent' — [Search Engine Journal](https://www.searchenginejournal.com/google-announces-ai-mode-checkout-protocol-business-agent/564764/)

**Meta**
- 9월 23일(Connect) 뮤즈 쇼핑 기능 발표, 거래당 소액 수수료, 파트너 Best Buy·Gap·Sephora·Walmart·Wayfair·Expedia(Instacart 예정) — [TechCrunch, 2026-09-23](https://techcrunch.com/2026/09/23/everything-new-coming-to-metas-ai-agent-muse/); [Gate](https://www.gate.com/news/detail/META/meta-muse-ai-agent-launches-shopping-feature-with-direct-checkout-24726701). 일부 커넥터는 아직 비활성 — [TradersUnion](https://tradersunion.com/news/financial-news/show/3643356-meta-muse-shopping-checkout-partnerships/)
  - **날짜 상충:** 아마존 차단(9/20)이 "출시 12일 후"라는 보도와 Stripe의 9/8 발표를 보면 뮤즈 자체는 9월 초 출시, 9/23은 쇼핑 기능 확대 발표로 보임.
- 10월 6일 애드버타이징 위크 뉴욕: Meta Business Agent를 통한 메신저 안 결제 테스트(Shopify 상품), Shopify 결제는 미국·캐나다·멕시코에서만 노출, Meta AI 결제는 Adyen·PayPal·Shopify·Stripe와 올가을 테스트, 상품 이미지→영상 생성 도구 — [Social Media Today, 2026-10-06](https://www.socialmediatoday.com/news/meta-introduces-new-ai-powered-tools-at-ad-week-2026/832288/); [MediaPost, 2026-10-08](https://www.mediapost.com/publications/article/418580/meta-unveils-enhanced-ai-business-assistant-autom.html); [Relevant Audience](https://www.relevantaudience.com/meta/meta-advertising-week-new-york-2026-ad-tools/)
- Shopify는 9월 8일 메타를 AI 채널로 추가(상품 공유 기본값 켜짐) — [xgentech](https://xgentech.net/blogs/resources/shopify-agentic-storefronts-settings-guide) **[단일 출처, 블로그]**

**Amazon**
- 9월 20일 뮤즈 차단(상세는 Q1 후보 A) — [TechRepublic](https://www.techrepublic.com/article/news-amazon-blocks-meta-muse/); [Forbes, 2026-09-21](https://www.forbes.com/sites/jonmarkman/2026/09/21/amazon-blocks-metas-new-muse-ai-agent-from-shopping-on-amazoncom/)
- [배경] 5월 13일 Rufus를 'Alexa for Shopping'으로 개편(검색창 내장, 무료), 'Buy for Me'는 타 쇼핑몰 상품도 대신 구매, 'Auto Buy'는 목표가 도달 시 자동 구매 — [CNBC, 2026-05-13](https://www.cnbc.com/2026/05/13/amazon-ditches-rufus-ai-chatbot-in-favor-of-alexa-shopping-agent.html); [Axios, 2026-05-13](https://www.axios.com/2026/05/13/amazon-alexa-ai-shopping-assistant)
- 9~10월 아마존 자체 쇼핑 AI 신규 출시는 찾지 못함.

**Shopify**
- 9월 28일 브라우저 기반 AI 에이전트에 결제 개방(WebMCP, Shop Pay 포함) — [TechCrunch](https://techcrunch.com/2026/09/28/shopify-opens-checkout-to-browser-based-ai-agents/); [The AI Insider](https://theaiinsider.tech/2026/09/30/shopify-opens-checkout-to-browser-based-ai-agents-as-rivals-block-agentic-shopping/)
- ChatGPT·구글 AI 모드/제미나이·코파일럿·메타 에이전틱 스토어프런트 판매 수수료 없음(블로그 인용) — [xgentech](https://xgentech.net/blogs/resources/shopify-agentic-storefronts-settings-guide) **[단일 출처]**

**네이버**
- 연내 일부 상품군 에이전트 내 결제 시범, 4분기 FAQ 기능, PC 확대, 지표(Q1 후보 B) — [머니투데이, 2026-09-21](https://www.mt.co.kr/tech/2026/09/21/2026092109174890300); [파이낸셜뉴스, 2026-09-27](https://www.fnnews.com/news/202609270633124595)
- 외부 AI 에이전트 차단 유지 — [뉴시스](https://www.newsis.com/view/NISX20260929_0003807589)
- 스마트스토어 '스토어 콘텐츠' 도입 — [전자신문, 2026-10-13](https://www.etnews.com/20261013000155); [서울경제TV, 2026-10-15](https://www.sentv.co.kr/article/view/sentv202610150151)
- 지도 장소 추천→예약 연결 먼저 적용, 카카오·SKT·KT 추격 — [더퍼블릭](https://www.thepublic.kr/news/articleView.html?idxno=320515); [CEO스코어데일리, 2026-09-22](https://m.ceoscoredaily.com/page/view/2026092216123613875)
- [배경] 2월 26일 베타, 약 4개월 후 정식 출시(7월 초 보도) — [바이라인네트워크](https://byline.network/2026/03/15_19298383/); [다음(7/1)](https://v.daum.net/v/20260701063609483). 네이버플러스 스토어 MAU 908만(6월, +161% YoY) vs 쿠팡 3,509만 — [아시아경제, 2026-07-20](https://view.asiae.co.kr/article/2026072016251065967)

**카카오**
- 10월 13~14일 if(kakao)26: 카나나 스페이스·칸바스 공개, 사전신청, 12월 이후 CBT, 결제는 사용자 최종 승인 — [FETV](https://www.fetv.co.kr/news/articleView.html?idxno=311672); [아이티데일리](https://www.itdaily.kr/news/articleView.html?idxno=242144); [워크투데이](http://www.worktoday.co.kr/news/articleView.html?idxno=90374); [비즈한국, 2026-10-14](https://bizhankook.com/articles/kakaotalk-ai-assistant-features.html); 외부 쇼핑·배달·예약 업체에는 개발비·매출 배분이 과제 — [뉴스핌, 2026-10-13](https://www.newspim.com/news/view/20261013000547)
- 카카오는 현재 AI 기능이 카카오 생태계 중심이라 외부 서비스를 자유롭게 넘나드는 수준은 아니라는 평가 — [더퍼블릭](https://www.thepublic.kr/news/articleView.html?idxno=320515)

**쿠팡 / 쿠팡이츠**
- 외부 AI의 앱 내 결제 차단 보도, 자체적으로 'AI 상품 한눈에 보기', 'AI 리뷰 요약', 'AI 상품 비교' 확대, 개인 비서형 에이전트는 신중 — [아이보스](https://www.i-boss.co.kr/ab-2877-18171); [서울신문, 2026-10-14](https://www.seoul.co.kr/news/economy/distribution/2026/10/14/20261014032003); [브릿지경제, 2026-10-08](https://www.viva100.com/article/20261008500813) (자체 AI 기능 목록은 검색 요약 기준, 출처 귀속 불명확)
- 쿠팡이츠-카카오톡 연동 출시일 미정 — [아시아경제](https://www.asiae.co.kr/article/2026080610594278384)

**배민 / 요기요**
- 배민 10월 1일 가게배달 AI 배달시간 산출(58개 데이터) — [한국NGO신문](https://www.ngonews.kr/news/articleView.html?idxno=239263); [CWN](https://www.cwn.kr/news/articleView.html?idxno=57459). AI 채팅 상담 시범·해커톤 '우아톤 2026' 1위가 음성 CS 콜봇(내부 결과물) — [이데일리](https://edaily.co.kr/News/Read?mediaCodeNo=257&newsId=02368166645484344). 우아한테크콘퍼런스 10월 28일 — [한국금융신문](https://www.fntimes.com/html/view.php?ud=202609221525018906b5b890e35c_18)
- 요기요: 9~10월 AI 주문·에이전트 관련 소식 찾지 못함.

**토스**
- 토스뱅크 10월 7일 전 고객 대상 'AI 채팅 에이전트'(카드 배송·결제 거절 사유·분실신고, 상담 5분→약 30초, 회사 발표) — [아주경제](https://www.ajunews.com/view/20261007094040806); [뉴스1](https://www.news1.kr/finance/bank/6312415); [아시아경제](https://view.asiae.co.kr/article/2026100710141015190). 커머스 결제 기능은 아님.
- 토스페이먼츠: AI 코딩 에이전트용 결제 연동 MCP 서버(2025년 6월), LLM Quick Reference(2026년 5월) [배경] — [토스페이먼츠 릴리즈 노트](https://docs.tosspayments.com/resources/release-note). AI 에이전트가 직접 결제하는 상품 출시는 확인 못 함.

### Inferences
- 9~10월 해외 발표는 대부분 **미국(또는 미·캐·멕) 한정 테스트/기본값 적용**이라, 한국 사장님에게 "지금 바로 쓸 수 있는 기능"은 ChatGPT 입어보기(전 세계 보도)와 네이버 쇼핑 에이전트 정도다.
- 국내 3강(네이버·카카오·쿠팡) 모두 외부 AI는 막고 자체 AI를 키우는 전략이 공통적이다.

### Gaps
- 네이버 결제 시범 대상 상품군·정확한 시작일, 카카오 CBT 정확한 날짜, 쿠팡의 공식 입장문 미확인.
- 요기요, 토스쇼핑, 쿠팡의 9~10월 커머스 AI 신규 출시 자료 없음.
- 메타 메신저 결제·뮤즈의 한국 출시 계획 미확인(뉴시스는 뮤즈 국내 미출시라고만 전함).

## Q3. 결제 네트워크(Visa·Mastercard·PayPal·Stripe·토스페이먼츠·네이버페이·카카오페이)는 AI 대리 결제에 어떻게 대비하나

### Takeaway
9~10월에 가장 구체적이었던 움직임은 Amex(10/6 가맹점 플레이북, 10/13 구매 의도 증명 프레임워크), Stripe(9/8 메타 뮤즈 결제 지갑), PayPal(10/15 Glance 앱 내 결제)이다. Visa·Mastercard는 이 기간 신규 발표를 찾지 못했고 상반기 발표가 배경이다. 국내는 카카오페이 x402 실증(9/15)과 네이버 에이전트 내 결제 시범 예고가 핵심이며, 금융당국은 책임·권한 규율을 검토 중이다. 업계 공통 쟁점은 기술보다 **'책임(누가 승인했나, 잘못 사면 누가 물어주나)'**이다.

### Cited Findings
- Amex 플레이북(10/6)·Agent Purchase Protection 계획·Intent Intelligence Framework(10/13), Amex는 EMVCo 에이전틱 커머스 워킹그룹 의장, ACE의 에이전트 등록·장바구니 맥락 규격은 아직 개발 중 — [BusinessWire](https://www.businesswire.com/news/home/20261013636634/en/American-Express-Publishes-Intent-Intelligence-Framework-for-Trusted-Agentic-Commerce); [Amex 뉴스룸](https://www.americanexpress.com/en-us/newsroom/articles/innovation/intent-intelligence-framework-agentic-commerce.html); [Digital Transactions](https://www.digitaltransactions.net/amexs-next-step-for-agentic-commerce-is-a-framework-forters-agentic-verification-move/); [Amex ACE](https://www.americanexpress.com/en-us/company/agentic-commerce/)
- Stripe: 9/8 뮤즈용 Link(100만+ 사업자, 일회용 가상카드) — [AICV](https://aicoachellavalley.com/briefs/2026-09-10-stripe-link-agent-wallet-single-use-cards/); 존 콜리슨 사장이 "지난달부터 에이전틱 커머스가 크게 늘었다"고 언급 — [Payments Dive](https://www.paymentsdive.com/news/stripe-agentic-commerce-revs-up/833109/) **[단일 출처, 원문 미확인, 정확한 날짜 미확인]**; [배경] 4/29 Sessions에서 Link 지갑을 AI 에이전트에 개방(사용자가 건별 승인, 에이전트는 카드번호 미접촉) — [Unite.AI](https://www.unite.ai/stripe-hands-ai-agents-a-wallet-ushering-in-agentic-purchasing/)
- PayPal: 10/15 Glance 제휴(미국) — [BusinessWire](https://businesswire.com/news/home/20261015403540/en/Glance-and-PayPal-Bring-AI-Powered-Shopping-and-Checkout-to-Tens-of-Millions-of-U.S.-Consumers); 9월 메타 뮤즈 연동 언급 — [Benzinga](https://www.benzinga.com/markets/tech/26/10/62417892/paypal-teams-up-with-glance-to-turn-ai-shopping-discovery-into-instant-purchases) (PayPal의 뮤즈 결제가 실제 가능한지는 매체마다 상충 — [Tikr](https://www.tikr.com/blog/meta-stock-muse-ai-agent-shopping-features-retail-partners)); [배경] 2025년 10월 28일 에이전틱 커머스 서비스 출시 — [PayPal 뉴스룸](https://newsroom.paypal-corp.com/2025-10-28-PayPal-Launches-Agentic-Commerce-Services-to-Power-AI-Driven-Shopping)
- Mastercard [배경]: 6/10 'Agent Pay for Machines' 발표, Adyen·Checkout.com·Cloudflare·Coinbase·Stripe 등 30곳+ — [Mastercard](https://www.mastercard.com/us/en/news-and-trends/press/2026/june/mastercard-launches-agent-pay-for-machines.html). 신한카드-마스터카드 국내 카드사 최초 'AI 에이전트 페이' 실거래(3/30, 모빌리티 예약·결제, 단 한 번 승인) — [머니투데이](https://www.mt.co.kr/finance/2026/03/30/2026033010114110694); [이코노미스트](https://economist.co.kr/article/view/ecn202603300045)
- Visa [배경]: 2025년 10월 14일 Cloudflare와 Trusted Agent Protocol(정상 AI 에이전트와 악성 봇을 암호 서명으로 구분) — [Digital Transactions](https://www.digitaltransactions.net/visa-launches-trusted-agent-an-agentic-commerce-protocol/); [Visa Intelligent Commerce](https://www.visa.com/en-us/solutions/intelligent-commerce)
- 국내 카드사: AI가 결제수단까지 고르는 '에이전트 페이' 선점 경쟁, 신한·하나카드는 정부 '모두의 AI' 사업 참여 — [뉴스핌, 2026-09-11](https://www.newspim.com/news/view/20260911000956) (검색 요약 기준)
- 카카오페이 x402 실증(9/15) — [뉴스핌](https://www.newspim.com/news/view/20260915000308); [KMJ](https://www.kmjournal.net/news/articleView.html?idxno=13638). 원화 스테이블코인 입법 지연으로 달러 기반 표준 잠식 우려 [배경, 4월] — [네이트](https://m.news.nate.com/view/20260406n32816)
- 네이버페이: 에이전트 내 결제 시범(연내) — [파이낸셜뉴스](https://www.fnnews.com/news/202609270633124595). 네이버페이 자체의 에이전트 결제 인프라 발표는 찾지 못함.
- 금융당국: 6월 18일 '금융분야 AI 가이드라인' 개정안, AI 에이전트 책임·권한 규율 검토, 하반기 TF — [뉴스핌, 2026-06-18](https://www.newspim.com/news/view/20260618001016); [이데일리](https://edaily.co.kr/News/Read?mediaCodeNo=257&newsId=04683846645483032); 10월 금융권 통제권 원칙 모색 — [이투데이, 2026-10-11](https://www.etoday.co.kr/news/view/2634345)
- 업계 현실: 가맹점 89% 준비·거래 3% 관여(Checkout.com, 2차 인용) — [Matt Britton](https://www.mattbritton.com/blog-posts/agentic-commerce-reality-check-enterprise-adoption-gap); 완전 자율 결제 1% 미만 — [Accertify](https://www.accertify.com/resource/agentic-ai-fraud-and-commerce-dont-panic-but-do-prepare/); 소비자 24%는 "절대 AI에 구매 위임 안 함" [배경, 6월] — [Checkout.com](https://www.checkout.com/newsroom/consumer-demand-for-ai-shopping-is-forming-fast-but-trust-for-agentic-commerce-is-still-catching-up); "기술이 아니라 책임 문제 때문에 에이전트 구매가 적다", 연준 월러 이사 "초기 단계" — [FinTech Weekly](https://www.fintechweekly.com/magazine/articles/agentic-commerce-launch-month-liability-risk-2026) **[단일 출처, 원문 미확인]**

### Inferences
- 결제사들의 공통 설계는 ① AI 에이전트 신원 확인(등록·서명) ② 사용자 구매 의도 증명(한도·건별 승인) ③ 일회용/토큰화 카드 ④ 사고 시 보상 규칙이다. 사장님 입장에서는 결제 연동보다 **분쟁·환불 기준 문서화**가 실질적 준비다.
- 한국은 카드사·간편결제사가 실증 단계이고 규율은 TF 논의 중이라, 2026년 연말 시즌에 "외부 AI가 국내 쇼핑몰에서 대신 결제"가 대중화될 가능성은 낮다(판단).

### Gaps
- Visa·Mastercard의 9/1~10/18 신규 발표, 토스페이먼츠·네이버페이·카카오페이의 상용 에이전트 결제 일정은 찾지 못함.
- Amex가 "에이전트 커머스로 인한 분쟁 증가를 아직 관측하지 못했다"고 했다는 내용은 한국어 검색 요약에서만 확인 — 출처 귀속 불명확, 인용 보류.

## Q4. 작은 판매자는 AI 쇼핑 에이전트가 찾고·비교하고·살 수 있도록 무엇을 바꿔야 하나

### Takeaway
공식 '셀러 가이드라인'은 네이버·쿠팡 모두 공개된 것이 없다. 확인되는 단서는 ① AI는 리뷰·평점·가격·배송비·배송 속도를 종합해 소수 상품만 추린다(네이버·11번가), ② AI 유입 손님은 상세페이지로 바로 들어온다(카페24 57.4%), ③ 정책 페이지·상품 데이터가 빈약하면 AI 카탈로그에서 빠질 수 있다(Shopify 커뮤니티), ④ AI 결제에서는 기존 분석 도구가 다 안 잡힌다는 것이다.

### Cited Findings
- 네이버 에이전트: 리뷰 평점·후기 기반 추천, '판매 많은'·'가성비 좋은' 태그, UGC로 트렌드 파악 [배경] — [네이트(3/24)](https://m.news.nate.com/view/20260324n30735); 실제 구매 후기로 추천 근거 강화·4분기 FAQ·도착일 추천 — [파이낸셜뉴스, 2026-09-27](https://www.fnnews.com/news/202609270633124595)
- 11번가 AI 검색: 가격·배송비·배송 속도·후기 종합, 5개 안팎 추천 [배경] — [브릿지경제](https://www.viva100.com/article/20260818500196)
- 카페24: AI 유입 57.4% 상세페이지 직행, 전환율 0.85% [배경] — [전자신문](https://www.etnews.com/20260728000148)
- Shopify: 정책 페이지 누락·빈약한 데이터로 AI 카탈로그 제외 가능 — [Shopify Community](https://community.shopify.com/t/has-anyone-actually-seen-ai-referred-orders-chatgpt-shopping-in-their-shopify-analytics-yet/681884) **[단일 출처]**; AI 직접 결제 시 GA·픽셀 미작동 — [xgentech](https://xgentech.net/blogs/resources/shopify-agentic-storefronts-settings-guide) **[단일 출처]**
- 반품·보증·배송·연령/지역 제한을 법률 문구가 아닌 구조화 데이터로 표현하라는 권고 — [Digital Applied](https://www.digitalapplied.com/blog/product-data-ai-shopping-merchant-prep-guide) **[단일 출처, 업체 블로그 의견]**
- 마케팅 업계 권고: 상품명·상세 설명·리뷰·FAQ를 짧고 명확한 문장으로 연결, 소재·용도·사이즈·혜택·배송 정보 구체화, AI 답변 속 내 상품 등장률·AI 안내 가격과 실제 가격 일치 점검 — [AVCD 블로그](https://avcd.kr/blog/aeo-geo/ai-shopping) **[단일 출처, 업체 블로그]**
- NIQ 4분기부터 '상품 콘텐츠 준비도'를 측정 지표로 — [eWeek](https://www.eweek.com/news/agentic-commerce-product-data/)
- G마켓은 66만 셀러용 판매관리에 AI 에이전트 도입·소비자용 AI 검색·구매 강화 계획 — [소비자가만드는신문](https://www.consumernews.co.kr/news/articleView.html?idxno=765961)
- 구글 UCP에서 판매자는 판매 주체로 고객 데이터·사후 관계 유지 [배경] — [Google 개발자 문서](https://developers.google.com/merchant/ucp)

### Inferences
- 사장님 실행 목록(판단): ① 플랫폼 간 가격·옵션·재고 일치 ② 도착 예정일 문장 ③ 반품·교환 텍스트화 ④ FAQ 5개 ⑤ 리뷰 답글로 정보 보강 ⑥ 의류 실측·착용 사진 ⑦ 자사몰 정책 페이지(배송·반품·개인정보) 완비 ⑧ AI 경유 유입 확인.
- 이전 호(10/18 도메인 덱)의 "사이즈·소재·용도를 글로"는 '추천' 단계용이고, 이번에 추가할 것은 '결제' 단계용(재고·옵션·도착일·정책 일치)과 '측정'이다.

### Gaps
- 네이버 쇼핑 에이전트 노출 기준 공식 문서, 쿠팡 AI 비교의 데이터 기준은 찾지 못함.
- "AI는 이미지 속 글씨를 잘 못 읽는다"는 일반 원칙은 이번 조사에서 출처를 찾지 못함 — 슬라이드에 단정적으로 쓰지 말 것.

## Q5. AI가 한국 연말 쇼핑 시즌(K-세일페스타·빼빼로데이·블랙프라이데이·11.11)을 어떻게 바꿀 것으로 보이나

### Takeaway
미국은 Adobe(AI 트래픽 +130%)·Salesforce(트래픽 20% AI발) 전망으로 "AI 비교 시즌"이 숫자로 뒷받침되지만, 한국 연말 시즌에 대한 AI 전망·통계는 찾지 못했다. 국내는 네이버 에이전트 성장(+82%)과 결제 시범 예고가 있지만, 한국 소비자의 AI 쇼핑 의존도는 아직 낮다(크리테오 7%). K-세일페스타 일정만 공식 확인된다.

### Cited Findings
- K-세일페스타 10/29~11/15(18일), 개명, 모집 9/4~10/25, 명단 미발표 — [Businesskorea](https://www.businesskorea.co.kr/news/articleView.html?idxno=276144); [핸드메이커](https://www.handmk.com/news/articleView.html?idxno=42798); [더퍼블릭](https://www.thepublic.kr/news/articleView.html?idxno=317560)
- 블프 11/27, 사이버먼데이 11/30 — [뱅크샐러드](https://www.banksalad.com/articles/%EB%B8%94%EB%9E%99%ED%94%84%EB%9D%BC%EC%9D%B4%EB%8D%B0%EC%9D%B4-%EC%84%B8%EC%9D%BC%EA%B8%B0%EA%B0%84%EA%B3%BC-%ED%95%B4%EC%99%B8%EC%A7%81%EA%B5%AC-%EA%BF%80%ED%8C%81)
- Adobe 미국 연말 전망(9/28) — [Bloomberg](https://www.bloomberg.com/news/articles/2026-09-28/ai-assisted-shopping-to-rise-130-during-holidays-adobe-says); [Digital Commerce 360](https://www.digitalcommerce360.com/2026/09/29/adobe-projection-2026-online-holiday-sales-275-billion/); [Relevant Audience](https://www.relevantaudience.com/ecommerce-marketing/adobe-2026-holiday-forecast-275-billion-ai-traffic-130-percent/)
- Salesforce 2026 연말 예측 — [Salesforce](https://www.salesforce.com/blog/holiday-retail-predictions-2026/); [배경] 2025년 연말 AI가 글로벌 온라인 매출의 20%(2,620억 달러)에 영향 — 같은 출처 계열 검색 요약(원문 미확인)
- Infobip 63% — [Agile Brand Guide](https://agilebrandguide.com/infobip-predicts-7-3-billion-black-friday-and-cyber-monday-interactions-as-ai-reshapes-the-2026-shopping-season/) **[단일 출처]**
- 네이버 에이전트 거래액 +82%, 결제 시범 연내, 다음 내년 초 베타("내년 설 쇼핑은 AI 대전") — [머니투데이, 2026-09-21](https://www.mt.co.kr/tech/2026/09/21/2026092109174890300)
- 한국 소비자 신중: 크리테오 7% vs 14% — [매드타임스](https://www.madtimes.co.kr/news/articleView.html?idxno=27972); AI 추천 재확인 71.1% — [다음](https://v.daum.net/v/20260818160145992); 글로벌 VML 82% 사용 경험·58% 재확인 — [매드타임스](https://www.madtimes.co.kr/news/articleView.html?idxno=29154)

### Inferences
- 한국 연말 시즌에서 AI의 영향은 "AI가 대신 결제"보다 **"AI가 비교·요약해 후보를 좁힌다"**(네이버 에이전트, 11번가 AI 검색, 쿠팡 AI 비교)에 가깝다고 보는 것이 정직한 프레이밍이다.
- 머니투데이가 "내년 설"을 AI 쇼핑결제 경쟁의 시점으로 짚은 만큼, 올해 연말은 '준비 시즌', 내년 설은 '첫 결제 시즌'으로 구분하는 서사가 가능하다(판단).
- 빼빼로데이·연말 선물은 '도착일' 민감도가 높아 네이버의 도착일 기반 추천과 맞물린다(판단).

### Gaps
- 빼빼로데이·11.11(십일절 등)·국내 블프 행사의 AI 관련 발표나 전망 수치 없음. K-세일페스타 공식 AI 연계 여부 없음.
- 한국판 Adobe/Salesforce 같은 AI 유입 연말 전망 통계 없음. 국내 수치로 "AI 유입 2배"라고 쓰면 안 됨(미국 수치임을 명시해야 함).
- 쿠팡 코세페 전용관·최대 70% 할인 등은 신뢰도 낮은 블로그 출처뿐 — 인용 금지.

## Q6. X·Threads에서 눈에 띄는 논의

### Takeaway
가장 큰 논쟁은 9월 20일 아마존의 뮤즈 차단이었다. X에서는 차마스 팔리하피티야가 "곧 모두가 모두를 차단할 것"이라고 했고, 일론 머스크는 Grok 사용자가 쇼핑을 막힌 뒤 'X Shop' 같은 아마존 대항마를 띄웠다. Threads에서는 "뮤즈가 몇 주 만에 아마존 밖 가게에서 10년치보다 많이 샀다"는 게시물이 회자됐다는 2차 인용이 있다(원문 미확인). 한국어 X·Threads에서 눈에 띄는 논의는 찾지 못했다.

### Cited Findings
- Techmeme가 GeekWire 기사(아마존, ToS 위반·보안 위험·판매자 동의 부재 이유로 뮤즈 차단)를 9월 21일 톱으로 묶음 — [Techmeme](https://www.techmeme.com/260921/p9)
- 차마스 팔리하피티야(X): "곧 모두가 모두를 차단할 것", 판매자가 MCP로 재고를 AI에 공개하고 에이전트 결제를 받으면 된다는 주장 — 2차 인용(검색 요약) [Benzinga](https://benzinga.com/markets/tech/26/10/62404236/elon-musk-floats-amazon-rival-after-grok-ai-bots-hit-shopping-roadblocks-x-shop-or-grokazon) **[원 게시물 미확인]**
- 일론 머스크(X): Grok 봇 쇼핑이 막힌 뒤 아마존 경쟁 서비스('X Shop' 또는 'Grokazon') 언급 — [Benzinga, 2026-10](https://benzinga.com/markets/tech/26/10/62404236/elon-musk-floats-amazon-rival-after-grok-ai-bots-hit-shopping-roadblocks-x-shop-or-grokazon); [Yahoo Finance](https://finance.yahoo.com/small-business/articles/elon-musk-wants-start-amazon-220000094.html)
- Threads @amyleecodes: "아마존의 뮤즈 차단은 생각보다 아마존에 손해, 뮤즈가 몇 주 만에 아마존 외 가게에서 10년치보다 많이 주문" — 블로그 인용 [Livain](https://www.livain.com/blog/amazon-should-let-muse-in/) **[단일 출처, 원 게시물 미확인, 판매 블로그]**
- a16z 뉴스레터 'This Week in Charts: Agents Denied' — 아마존 차단 vs Shopify 개방 대비 — [a16z](https://a16z.news/p/this-week-in-charts-agents-denied); 같은 주말 Shopify-메타 에이전틱 결제 제휴 — [ALM Corp](https://almcorp.com/news/meta-muse-shopify-checkout-access-amazon-blocks-ai-agent/)

### Inferences
- "막자 vs 열자" 논쟁은 한국 언론에서도 같은 프레임으로 다뤄졌다("사람 대신 AI가 쇼핑… '막자' vs '열자'") — [네이트, 2026-10-11](https://news.nate.com/view/20261011n11882). 후보 A의 도입부로 쓸 수 있다.

### Gaps
- X·Threads 원 게시물 직접 확인 불가(검색 도구가 SNS 본문을 반환하지 않음). 한국어 SNS 논의, 국내 셀러 커뮤니티(아이보스·셀러오션 등) 반응은 이번 조사 범위에서 찾지 못함.
