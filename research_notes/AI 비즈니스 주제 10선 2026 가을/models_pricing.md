# AI 모델·가격·플랫폼 변화 (2026-09-01 ~ 2026-10-18), 한국 소상공인·마케터 관점

> 조사일 2026-10-18. **방법상 한계:** 이 환경의 egress 프록시가 언론사·벤더 페이지 직접 열람을 막아서(venturebeat.com, itworld.co.kr, daum.net, etnews.com 등 CONNECT 403) 모든 사실은 WebSearch 결과 요약과 로컬 덱 파일(issues/2026-10-16-news-s1.json, 2026-10-19-news-s1.json, 2026-10-22-news-s1.json, 2026-10-16-business.json)의 sources 항목으로 확인했다. 숫자는 서로 다른 출처 2곳 이상에서 맞는 것만 "확인"으로 적었다. 단일 출처나 2차 블로그에만 있는 것은 **[단일 출처]** 또는 **[2차 출처만]**으로 표시했다. 2026-09-01 이전 일은 **[배경]**으로 표시했다.
>
> **카드뉴스와 겹치는 부분:** Haiku 5.5 가격 인하(10/16 business), OpenAI 10/23 종료(10/19 S1), Ultrafast·Muse Wonder·Mistral(10/22 S1)은 이미 일일 카드뉴스 덱으로 나갔거나 예약돼 있다. 뉴스레터 후보는 소식 하나를 반복하지 말고 여러 소식을 묶은 "변화의 방향"으로 써야 한다.

## 뉴스레터 후보 주제 (3–5개): 논지·출처·사장님에게 주는 의미·시의성·중복도

### Takeaway
쓸 만한 후보는 다섯 개다. 이전 호 4개 테마와 가장 덜 겹치면서 10/23 발행과 가장 잘 맞는 것은 **(A) AI 모델 "유통기한" 일제 종료**다. 다음은 **(B) 요금 양극화: 일상용은 10분의 1, 속도·최고 성능은 6배**와 **(C) 무료 챗GPT가 GPT-6급이 됐고, 대가는 광고**다. (D) "단가표의 함정"은 이전 호 테마 2(40배 가격 차)와 겹치는 정도가 가장 크다. (E) 공개·국산 모델은 사장님에게 닿는 효과가 간접적이다.

### Cited Findings

#### 후보 A. AI 모델에도 유통기한: 10월 말 대규모 종료로 "잘 돌던 챗봇·자동화"가 멈출 수 있다
- **한 줄 논지:** "10월 23일, 2024~25년에 만든 AI 챗봇·자동화가 경고 없이 멈출 수 있다. AI 모델에도 유통기한이 있다."
- OpenAI는 2026-04-22 공지에서 2026-10-23 API 종료 대상을 밝혔다. gpt-3.5-turbo-0125, gpt-4-0613, gpt-4-1106-preview, gpt-4-turbo, gpt-4.1-nano, gpt-4o-2024-05-13, gpt-image-1, o1-2024-12-17, o1-pro-2025-03-19, o3-mini-2025-01-31, o4-mini-2025-04-16 등이다. — [OpenAI Developer Community, 공지 원문 2026-04-22](https://community.openai.com/t/deprecation-notice-upcoming-model-shutdowns-in-2026/1379553); [OpenAI Deprecations](https://developers.openai.com/api/docs/deprecations)
- 10/23 종료 대상은 모델 ID·스냅샷 기준 29개다. LangChain `ChatOpenAI()`를 model 지정 없이 호출하면 기본값 gpt-3.5-turbo가 나가고, LlamaIndex도 `Settings.llm`을 지정하지 않으면 OpenAI 기본값을 쓴다. gpt-3.5-turbo-instruct는 2026-09-28에 이미 종료됐다. — [Towards AI, 2026-10-07](https://pub.towardsai.net/langchain-and-llamaindex-still-default-to-gpt-3-5-turbo-openai-turns-it-off-in-16-days-e28456aa7892)
- 9/28 종료분에는 gpt-3.5-turbo-instruct 외에 babbage-002, davinci-002도 있다는 2차 정리가 있다. — [OpenAI Developer Community 공지](https://community.openai.com/t/deprecation-notice-upcoming-model-shutdowns-in-2026/1379553)(검색 요약 기준)
- 종료일에 모델 ID를 고정해 둔 호출은 유예 기간도 새 모델로의 자동 전환도 없이 실패한다는 마이그레이션 가이드가 있다. OpenAI가 밝힌 최소 사전 고지 기간은 GA 모델 6개월, 특수 변형 3개월이다. — 검색 요약상 3자 가이드(후보 [geeks.it.com](https://geeks.it.com/?p=976), [TrueFoundry](https://www.truefoundry.com/es/blog/model-deprecations-virtual-models-staged-cutovers)) **[2차 출처만, 귀속 불확실]**
- 대체 모델 안내가 출처마다 다르다. deprecations 페이지 요약은 o3-mini 등의 대체로 gpt-5.6-sol을 제시한다. 한 출처는 그 대체 모델이 4~7배 비싸고 멀티턴 동작이 다르다고 경고한다. — [OpenAI Deprecations](https://developers.openai.com/api/docs/deprecations); "4~7배" 경고는 검색 요약에 나온 3자 출처 한 곳의 주장인데, 어느 페이지인지 특정되지 않음. 후보는 [The New Stack](https://thenewstack.io/openai-gpt4o-api-shutdown), [ecorpit](https://ecorpit.com/openai-model-shutdowns-23-july-2026-migration-map/), [geeks.it.com](https://geeks.it.com/?p=976) **[단일 출처, 귀속 불확실. 인용 금지 권장]**
- 2026-10-14 OpenAI는 GPT-4o·GPT-4o mini·GPT-4.1·GPT-4.1 mini 스냅샷 5개를 2027-01-14에 API에서 내린다고 개발자들에게 통지했다. 같은 날 파인튜닝 버전도 중단된다. 권장 대체는 gpt-6-luna(100만 토큰당 입력 $0.10)다. — [Digital Applied, 2026-10-14](https://www.digitalapplied.com/blog/gpt-4o-gpt-4-1-api-shutdown-january-2027); [FourWeekMBA, 2026-10-14](https://fourweekmba.com/ai-openai-retires-gpt-4o-and-gpt-41-points-to-010-luna/)
- OpenAI Agent Builder는 2026-11-30 종료된다(ChatKit은 유지). 기존 Evals는 2026-10-31부터 읽기 전용이 되고 2026-11-30 대시보드·API가 닫힌다. 이전처로는 코드 워크플로에 Agents SDK, 자연어 용도에 ChatGPT Workspace Agents를 권한다. — [OpenAI Deprecations](https://developers.openai.com/api/docs/deprecations); [TheRouter.ai](https://therouter.ai/news/openai-evals-agent-builder-prompts-deprecation-november-2026/)
- Google Gemini 2.5 계열(gemini-2.5-pro/flash/flash-lite/flash-image): Vertex AI 종료일은 2026-10-20이다. Gemini Developer API는 과거 문서에 2026-10-16으로 올라 있었다. — [releases.sh](https://releases.sh/release/rel_7AB-2f7vDUz7kcHHVo6FW); [tokencost.app](https://tokencost.app/blog/gemini-2-5-shutdown-october-20-migration-cost)
  - **상충:** tokencost.app은 Gemini API 페이지가 8월에 날짜를 지웠다고 쓴다(8/4 캡처에 "No shutdown date announced"). 대신 2.5 접근을 과거 사용자로 제한했다는 것이다. Kingy.ai는 10/16 주장을 철회했다. Firebase AI Logic 문서는 "Gemini 2.5 models will shut down in October 2026"이라고 적고 있다. — [tokencost.app](https://tokencost.app/blog/gemini-2-5-shutdown-october-20-migration-cost); [Kingy.ai 정정](https://kingy.ai/ai-launch-tracker/gemini-2-5-pro-is-scheduled-to-shut-down-october-16/); [Firebase AI Logic](https://firebase.google.com/docs/ai-logic/data-governance); [Google Deprecations](https://ai.google.dev/gemini-api/docs/deprecations)
  - 개발자 포럼에는 새 프로젝트에서 2.5 모델 호출 시 404나 "no longer available to new users"가 났다는 글이 있다(사용자 제보, 미확인). — [Google AI Developers Forum](https://discuss.ai.google.dev/t/gemini-2-5-pro-returns-no-longer-available-to-new-users-contradicts-official-deprecation-date-oct-16-2026/176380)
- **사장님에게 주는 의미:**
  - *위험:* 2024~25년에 외주나 노코드로 만든 스마트스토어 문의 챗봇, 카톡 자동응답, 블로그 자동작성 도구가 구형 모델 ID를 박아 두었다면 10/23(OpenAI)·10/20(Vertex)에 오류를 낸다. 이용 중인 SaaS 업체에 "어떤 모델 쓰나요, 10/23 대비했나요"를 묻는 체크리스트가 핵심이다.
  - *돈:* 대체 모델이 오히려 싸질 수 있다. gpt-6-luna는 입력 $0.10이다. 반대로 o3-mini처럼 권장 대체가 더 비싼 경우도 있다. 나머지는 추론이며 Inferences 참고.
  - *시간:* 11/30 Agent Builder 종료 전에 노코드 에이전트를 옮겨야 한다.
- **시의성:** 10/23 발행 **5** (종료 당일). 10/30 발행 **3**: 사후 점검 각도로 쓸 수 있고, 10/31 Evals 읽기 전용·11/30 Agent Builder 종료·2027-01-14 GPT-4o 종료가 남아 있다.
- **이전 호 대비 중복:** 낮음. 4개 테마 어디에도 "종료·호환성 위험"은 없다. 다만 10/19 카드뉴스 덱이 OpenAI 부분을 다뤘으므로 Google·Agent Builder·체크리스트까지 넓혀야 한다.

#### 후보 B. AI 요금 양극화: 일상 업무용은 10분의 1로, 속도·최고 성능은 6배 프리미엄으로
- **한 줄 논지:** "AI 요금표가 두 갈래로 갈라졌다. 평범한 업무용은 두 달 만에 90% 싸졌고, '빠른 답'과 '최고 성능'에는 6배 웃돈이 붙었다."
- **아래쪽(싸지는 쪽):**
  - GPT-6 Luna는 2026-09-22 출시됐다. API 가격은 100만 토큰당 입력 $0.10, 출력 $0.50, 캐시 입력 $0.01이다. 전작 GPT-5.6 Luna는 $0.20/$1.20이었다. — [TechCrunch, 2026-09-22](https://techcrunch.com/2026/09/22/openai-launches-gpt-6-sol-and-luna/); [eesel AI](https://www.eesel.ai/blog/gpt-6-luna-pricing); [Apidog, 2026-09-22](https://apidog.com/kr/blog/what-is-gpt-6-luna)
  - GPT-5.6 Luna는 7월 말 $1/$6에서 $0.20/$1.20으로 내렸다 **[배경]**. 그래서 Luna 계열 입력 단가는 약 2개월 사이 $1에서 $0.10으로 90% 내렸다(계산값). — [Netlify changelog](https://www.netlify.com/changelog/gpt-5-6-luna-terra-price-reduction-ai-gateway/) **[이전 가격 $1/$6은 이 출처 하나]**
  - Claude Haiku 5.5는 2026-10-07 출시됐다. 10만 토큰 이하 프롬프트 기준 입력 $0.10, 출력 $0.50이다. Haiku 4.5는 $1/$5였다. Anthropic은 평균 작업 비용이 약 75% 낮다고 추정한다. — [VentureBeat, 2026-10-07](https://venturebeat.com/technology/anthropic-launches-claude-haiku-5-5-with-90-api-price-reduction-matching-gpt-6-luna); [Unite.AI, 2026-10-07](https://www.unite.ai/anthropic-releases-claude-haiku-5-5-cutting-small-model-api-prices/); [gori.me(일본)](https://gori.me/it/171039); [디지털투데이](https://www.digitaltoday.co.kr/cn/view/112034/anthropic-launches-fast-low-cost-ai-claude-haiku-55-cuts-costs-75-percent)
  - GPT-6.1 Sol은 2026-09-29 DevDay에서 공개됐다. $2/$10로 GPT-6 Astra($10/$50)의 약 5분의 1 가격이며, OpenAI는 에이전트 코딩·컴퓨터 사용·전문 업무에서 Astra에 근접한다고 주장한다. Artificial Analysis 지수로는 Astra와 1점 이내이고 작업당 비용은 4분의 1 미만이다. — [AI Weekly](https://aiweekly.co/alerts/openai-unveils-gpt-61-sol-at-one-fifth-astra-pricing-at-devday); [DeepLearning.AI The Batch](https://www.deeplearning.ai/the-batch/sol-nearly-eclipses-astra); [OpenAI](https://openai.com/index/introducing-gpt-6-1-sol/)
- **위쪽(프리미엄):**
  - GPT-6.1 Sol Ultrafast는 2026-10-08 API·Codex·ChatGPT Work에 배포가 시작됐다. API 가격은 입력 $12, 출력 $60으로 표준의 6배다. 속도는 최대 8배, 초당 약 300토큰이다. 272K 토큰을 넘는 프롬프트는 $24/$90이다. — [OpenAI Developer Community, 2026-10-08](https://community.openai.com/t/ultrafast-is-rolling-out-today-for-gpt-6-1-sol-in-the-api-codex-and-chatgpt-work/1404475); [@OpenAIDevs X, 2026-10-08](https://x.com/OpenAIDevs/status/2108262830348886150); [AlphaSignal](https://alphasignal.ai/news/openai-brings-8x-faster-ultrafast-inference-to-gpt-6-1-sol); [iA en un minuto, 2026-10-09](https://iaenunminuto.com/en/news/2026-10-09-openai-ultrafast-gpt-6-1-sol-rollout/); [ifeng/IT之家](https://tech.ifeng.com/c/8x4ilXRm8oT)
  - ChatGPT Pro 500(월 $500)은 2026-09-29 DevDay에서 신설됐다. Plus 대비 25배 사용량에 Ultrafast가 붙고, Ultrafast가 되는 Pro 요금제는 이것뿐이다. 기존 $200 Pro는 한도가 절반으로 줄었다. Codex·Work는 Plus 대비 20배에서 10배로, GPT-6 Pro 메시지는 주 200회에서 100회로 줄었다. 기존 구독자는 **2026-10-29까지** 옛 한도를 유지한다. — [ProPakistani, 2026-09-30](https://propakistani.pk/2026/09/30/chatgpt-gets-500-pro-plan-as-openai-halves-pro-200-limits/); [Business Today, 2026-09-30](https://www.businesstoday.in/technology/news/story/chatgpt-now-has-a-500-monthly-plan-with-8x-faster-computing-what-happens-to-the-200-pro-tier-558697-2026-09-30); [dsebastien, 2026-09-29](https://www.dsebastien.net/2026-09-29-chatgpt-pro-500-the-500-plan-that-came-with-a-pro-200-cut/); [Codersera](https://codersera.com/blog/chatgpt-pro-500-plan-explained-2026/)
    - **상충:** 기존 구독자에게 62,500 크레딧("$2,500 상당", 12/31 만료)을 준다는 보도가 있으나, 도움말 페이지에는 크레딧 언급이 없다. — [Codersera](https://codersera.com/blog/chatgpt-pro-500-plan-explained-2026/)
  - Gemini 4 Argon은 2026-10-13 GA됐다. 유료 티어 전용이고 무료 티어에는 없다. 도입가는 2026-11-30까지 $2/$10이며, 12/1부터 $4/$20으로 2배가 된다. 소비자 앱에서는 Google AI Pro·Ultra 구독자만 쓸 수 있다. — [Google AI for Developers](https://ai.google.dev/gemini-api/docs/generate-content/latest-model); [VentureBeat, 2026-10-13](https://venturebeat.com/technology/google-makes-gemini-4-argon-broadly-available-with-limited-time-low-api-pricing-of-2-10-per-1m-token); [Layer3 Labs, 2026-10-13](https://www.layer3labs.io/guides/is-gemini-4-argon-free); [Let's Data Science](https://letsdatascience.com/news/google-releases-gemini-4-argon-for-scientific-computing-644a49ff)
    - **상충:** 한 가이드는 Google 가격 페이지를 인용해 "Free 티어나 Google AI Pro 플랜에서 불가"라고 쓰고, 다른 출처들은 Pro·Ultra 구독자가 이용 가능하다고 쓴다. 9/30 공개 직후에는 'Fairwind' 사이버 방어 파트너만 접근할 수 있었다. — [Layer3 Labs](https://www.layer3labs.io/guides/is-gemini-4-argon-free); [wikidocs 오픈위키](https://wikidocs.net/blog/@openwiki/32282/)
  - Meta Muse Wonder는 2026-10-12 출시됐다. API는 $4/$20이다. 더 강한 Muse Wonder Full은 API로 풀지 않고 월 $50 이상 Muse Code 구독자에게만 준다. — [MarkTechPost, 2026-10-13](https://www.marktechpost.com/2026/10/13/meta-muse-wonder-muse-wonder-full-release/); [VentureBeat, 2026-10-12](https://venturebeat.com/technology/metas-new-muse-wonder-and-muse-wonder-full-models-achieve-frontier-performance-but-only-the-weaker-one-is-available-via-api); [eesel AI](https://www.eesel.ai/blog/meta-muse-wonder-pricing)
  - **[배경]** Anthropic Claude Fable 5(2026-06-09 출시, $10/$50)는 2026-07-20부터 Pro 구독 포함분에서 빠졌다. 일회성 $100 크레딧을 쓴 뒤로는 API 요금으로 과금된다. Max·Team Premium은 주간 한도의 약 50% 안에서 쓸 수 있다. ITWorld는 이를 "최신 AI 모델, 저가 구독엔 없다…앤트로픽도 합류"로 묶었다. — [TechCrunch, 2026-06-09](https://techcrunch.com/2026/06/09/anthropic-released-claude-fable-5-its-most-powerful-model-publicly-days-after-warning-ai-is-getting-too-dangerous/); [The Decoder](https://the-decoder.com/anthropic-slashes-claude-fable-5-limits-in-max-and-team-premium-and-pushes-pro-users-toward-api-pricing/); [Digital Applied](https://www.digitalapplied.com/blog/claude-fable-5-usage-credits-july-7-pricing-guide-2026); [ITWorld](https://www.itworld.co.kr/article/4199059/) (날짜 표기가 출처마다 엇갈림: 6/23, 7/7, 7/20)
- **격차(계산값):** 출력 100만 토큰당 Ultrafast $60 대 GPT-6 Luna·Haiku 5.5 $0.50은 **120배**다. 같은 OpenAI 안에서 Astra $50 대 Luna $0.50은 100배다. (위 출처들의 가격으로 직접 계산)
- **사장님에게 주는 의미:**
  - *돈:* 메뉴 설명, 리뷰 답글, 공지문 같은 일상 업무는 가장 싼 등급으로 충분하다. "빠름" 옵션은 기다리는 시간이 곧 돈인 실시간 응대 같은 경우에만 쓸 가치가 있다. 한국어 가이드도 초안·요약·일괄 작업에는 프리미엄이 정당화되지 않는다고 본다([wikidocs 오픈위키](https://wikidocs.net/blog/@openwiki/33018/), 해설).
  - *위험:* "도입가"는 끝난다. Argon은 12/1 2배, Pro 200은 10/29 한도 반토막이다. AI 예산은 고정비가 아니라 변동비로 봐야 한다.
- **시의성:** 10/23 발행 **4**. 10/30 발행 **4**: 10/29 Pro 200 한도 축소가 시행되고 11/30 Argon 도입가 종료가 다가온다.
- **이전 호 대비 중복:** 중간. 테마 2가 "상품설명 1,000개 작성 시 모델별 40배 가격 차"를 이미 썼다. 차별점은 ① 위쪽 프리미엄(속도세, 최고 모델의 구독 제외)과 ② 가격 변동성(도입가 종료, 한도 축소)이다. "싼 모델이 싸다"를 반복하지 말 것.

#### 후보 C. 무료 챗GPT가 GPT-6급으로 올라왔다. 대가는 광고다
- **한 줄 논지:** "공짜 AI의 수준이 올라갔다. 사장님 일상 업무엔 무료·Go로 충분해졌지만, 그 화면에는 이제 광고가 붙는다."
- 2026-09-22 발표: GPT-6 Sol·Luna가 출시됐고, Luna는 Free·Go 사용자에게도 데스크톱 앱부터 제공됐다. OpenAI 공식 X는 "Please welcome GPT-6 Sol and GPT-6 Luna"라고 올렸다. — [TechCrunch, 2026-09-22](https://techcrunch.com/2026/09/22/openai-launches-gpt-6-sol-and-luna/); [@OpenAI X](https://x.com/OpenAI/status/2102460975790137662)
- Chat 탭 배포는 10/7 시작됐다(유료는 Sol). Free·Go는 10/8부터 단계적으로 GPT-6 Luna로 전환됐다. — [9to5AI](https://9to5ai.tech/openai-gpt-6-astra-sol-luna-launch); [TechZoom](https://techzoom.org/gpt-6-free-chatgpt-users/) **[2차 블로그]**; 한국 디지털투데이도 "Sol은 Plus·Pro·Business·Enterprise, Luna는 Free·Go"로 보도했다 — [Digital Today](https://www.digitaltoday.co.kr/en/view/112142/openai-to-make-gpt-6-available-to-free-users-introduce-intelligent-ui)
  - **상충:** OpenAI 도움말은 아직 Free·Go를 GPT-5.6 Luna로 설명한다. 10월 배포 이전에 쓴 글일 수 있다. — [OpenAI Help](https://help.openai.com/en/articles/20001354-gpt-6-and-other-models-in-chatgpt)
- **[배경]** ChatGPT 광고는 한국에서 Free·Go 성인 사용자에게만 노출된다. Plus·Pro·Business·Enterprise·Edu에는 광고가 없다. 광고는 "sponsored"로 표시되고 답변과 분리되며, 미성년자(추정 포함)에게는 노출하지 않는다. — [Korea Times, 2026-06-19](https://www.koreatimes.co.kr/business/companies/20260619/openai-brings-chatgpt-ads-to-korea-keeps-paid-plans-ad-free); [아시아경제(영문), 2026-06-19](https://www.asiae.co.kr/en/article/2026061909462074956); [Korea JoongAng Daily](https://www.koreajoongangdaily.com/business/openai-starts-showing-ads-to-lowertier-chatgpt-users-in-korea/12731460)
  - **상충:** gHacks와 The Elec은 한국 확대 시점을 2026-08-11 OpenAI 업데이트로 본다. — [gHacks, 2026-08-13](https://www.ghacks.net/2026/08/13/openai-expands-chatgpt-ads-test-to-uk-mexico-brazil-japan-and-south-korea/); [The Elec](https://www.thelec.net/news/articleView.html?idxno=10277)
- 2026-10-05 OpenAI는 ChatGPT 이미지 생성 화면 안에 시각 광고(상품 캐러셀)를 넣는 테스트를 발표했다. 10월 하순 미국에서 소수 광고주와 시작하며, 타기팅·가격은 비공개다. — [Search Engine Journal, 2026-10-05](https://www.searchenginejournal.com/openai-chatgpt-image-generation-visual-ads-test/591981/); [The Decoder, 2026-10-05](https://the-decoder.com/chatgpts-new-ad-format-fills-the-image-generation-loading-screen-with-product-carousels/)
- **[배경]** 한국 Go 가격은 월 15,000원으로 출시됐다. 미국 $8보다 약 27% 비싸고, 한국은 ChatGPT 매출 2위 국가다. — [네이트뉴스, 2026-01-19](https://m.news.nate.com/view/20260119n34230); [AI타임스](https://www.aitimes.com/news/articleView.html?idxno=205772). 최근 13,000원으로 표기된 사례가 있다는 정리글도 있다 — [wikidocs 오픈위키(2026-09)](https://wikidocs.net/blog/@openwiki/31449/) **[단일 출처·블로그]**
- **[배경]** Gemini 앱은 5월에 연산량 기반 한도로 바뀌었다. 무료는 "Standard" 한도가 5시간마다 갱신되고 주간 상한이 있다. Plus는 2배, Pro는 4배다. 컨텍스트는 무료 32K, Plus 128K, Pro 1M이다. — [9to5Google, 2026-07-04](https://9to5google.com/2026/07/04/gemini-app-free-plus-pro-features/); [Google 도움말](https://support.google.com/gemini/answer/16275805)
- **사장님에게 주는 의미:**
  - *돈:* 리뷰 답글, 공지, 간단한 상담 문구 수준이면 Plus(월 $20)를 끊기 전에 무료·Go로 먼저 시험해 볼 만하다.
  - *고객:* 마케터에게는 한국 무료·Go 사용자 대상 ChatGPT 광고면이 새 매체로 열린다.
  - *위험:* 직원이 무료 계정으로 고객 정보를 넣는 관행은 별도로 점검해야 한다. 무료 티어 데이터 처리 조건은 이번 조사에서 확인하지 못했다(Gaps 참고).
- **시의성:** 10/23 발행 **3**, 10/30 발행 **3**. Luna 무료 전환(10/8)은 2~3주가 지났고 한국 광고는 6~8월 일이다. "이미지 생성 광고 미국 테스트 10월 하순 시작"이 새 소식이다.
- **이전 호 대비 중복:** 중간. 광고 부분은 테마 1(고객이 AI에 묻고 AI가 가게를 추천)과 인접하다. "무료 도구 수준 상승과 구독료 절약" 각도로 쓰면 겹침이 적다.

#### 후보 D. "90% 인하"의 함정: 토큰 단가보다 '일 한 건당 비용'을 봐야 한다
- **한 줄 논지:** "AI 단가표의 '90% 인하'를 그대로 믿지 마세요. 토크나이저, 구간 할증, 생각 토큰까지 따지면 실제 절감은 다릅니다."
- Haiku 5.5는 10만 토큰을 넘으면 입력 $0.50, 출력 $2.50으로 5배가 된다. 인하폭은 짧은 프롬프트 90%, 긴 프롬프트 50%이고, Anthropic이 내세운 평균 절감은 75%다(90%가 아니다). — [VentureBeat](https://venturebeat.com/technology/anthropic-launches-claude-haiku-5-5-with-90-api-price-reduction-matching-gpt-6-luna); [Artificial Analysis, 2026-10-07](https://artificialanalysis.ai/articles/claude-haiku-5-5); [Let's Data Science](https://letsdatascience.com/blog/claude-haiku-5-5-cut-prices-90-prompts-over-100k-pay-5x); [gori.me](https://gori.me/it/171039)
- 새 토크나이저는 같은 글을 Haiku 4.5보다 약 30% 많은 토큰으로 센다. 그래서 4.5에서 80K였던 문서가 5.5에서는 약 104K가 되어 비싼 구간으로 넘어갈 수 있다는 분석이 있다. — [wikidocs 오픈위키](https://wikidocs.net/blog/@openwiki/32942/); [braindetox](https://braindetox.kr/en/posts/claude_haiku_5_5_release_pricing_2026.html); [computingforgeeks](https://computingforgeeks.com/claude-haiku-5-5-released-features-benchmarks/) **[2차 출처만. Anthropic 공식 수치로는 미확인. 10/16 business 덱은 이 수치를 단일 출처로 보고 뺐음]**
- Artificial Analysis(검색 요약 인용): 최대 추론 설정에서 Haiku 5.5는 작업당 출력 토큰을 약 162,000개 쓰고, GPT-6 Luna는 약 50,000개를 쓴다. Haiku는 Intelligence Index 작업당 약 $0.21이고, Luna는 비슷한 성능을 약 3분의 1 비용에 낸다. — [Artificial Analysis](https://artificialanalysis.ai/articles/claude-haiku-5-5) **[원문을 열지 못해 검색 요약으로만 확인. 수치 재확인 필요]**
- GPT-6 Luna는 입력이 272,000토큰을 넘으면 요청 전체를 입력·캐시 2배, 출력 1.5배로 과금한다. — [eesel AI](https://www.eesel.ai/blog/gpt-6-luna-pricing) **[2차 출처]**. Ultrafast의 272K 초과 요금($24/$90)도 같은 구조다 — [iA en un minuto](https://iaenunminuto.com/en/news/2026-10-09-openai-ultrafast-gpt-6-1-sol-rollout/)
- **사장님에게 주는 의미:** 챗봇이나 자동화 SaaS가 "새 모델이라 싸졌다"고 하면 대화 한 건당 비용, 긴 문서(매뉴얼 PDF 통째 첨부)가 할증 구간에 걸리는지, 추론 모드를 켰을 때 비용을 물어야 한다.
- **시의성:** 10/23 **3**, 10/30 **2**.
- **이전 호 대비 중복:** **높음.** 테마 2의 "40배 가격 차"와 같은 비용 비교 영역이다. 후보 B의 사이드바(박스)로 넣는 편이 낫다.

#### 후보 E. 공개·국산 모델이 '대안 가격'을 만든다 (약한 후보)
- **한 줄 논지:** "빅테크 요금표만 있는 게 아니다. 공짜로 풀린 대형 모델이 국내 AI 서비스 가격을 끌어내린다."
- Mistral Large 4(1조 파라미터)는 10/6 API 프리뷰로 나왔고, 가중치는 10/27 공개 예정이다. 정가는 100만 토큰당 $1.36/$4.18이고 출시 프로모션은 그 절반이다. 라이선스 조건은 아직 공개되지 않았다. — [The Next Web, 2026-10-06](https://thenextweb.com/news/mistral-releases-large-4-a-1-trillion-parameter-open-weight-ai-model); [바이라인네트워크, 2026-10-07](https://byline.network/2026/10/7-507/); [OrcaRouter](https://www.orcarouter.ai/blog/mistral-large-4)
- **[배경]** LG AI연구원은 K-엑사원 2.0(750B)을 2026-07-31 허깅페이스에 Apache 2.0(상업적 이용 가능)으로 공개했다. — [전자신문, 2026-07-31](https://etnews.com/20260731000132); [아시아경제(영문)](https://view.asiae.co.kr/en/article/2026073108352297241)
- **[배경]** 정부 '모두의 AI' 컨소시엄 활용 모델 목록에는 A.X K2, Solar Open 2, Motif 3, K-EXAONE 2.0이 있고 하이퍼클로바X는 빠졌다. — [이포커스](https://www.e-focus.co.kr/news/articleView.html?idxno=3002822) **[단일 출처]**
- **사장님에게 주는 의미:** 간접적이다. 국내 SaaS·통신사가 싼 공개 모델로 한국어 특화 도구를 내놓을 여지가 커진다. 사장님이 직접 쓰는 일은 드물다.
- **시의성:** 10/23 **2**. 10/30 **3**: 10/27 가중치 공개가 실제로 이뤄졌는지 확인이 필요하다.
- **이전 호 대비 중복:** 낮음. 그러나 사장님 관련성도 낮다. ('모두의 AI'는 10/20 카드뉴스에서 다룸)

### Inferences
- 주제별 우선순위는 A(10/23) > B(10/30) > C > D(B의 박스로) > E 순이 적절하다. A와 B는 서로 다른 "돈·위험" 축을 다루므로 둘 다 쓸 수 있다.
- 후보 A의 "대체 모델이 더 쌀 수 있다"는 gpt-6-luna 가격($0.10/$0.50)에서 나온 추론이다. 원래 gpt-4o 계열 가격은 이번 조사에서 출처로 확인하지 못했으므로, 몇 배 싸진다는 수치는 쓰지 말 것.
- 9월 말~10월 중순의 흐름은 하나로 읽힌다. 각 사가 "싼 기본형 + 비싼 빠른형·최고형"으로 요금표를 두 층으로 나누고, 구형 모델은 빠르게 정리하고 있다. Luna 9/22, Pro 500 9/29, Haiku 5.5 10/7, Ultrafast 10/8, Muse Wonder 10/12, Argon 10/13이 그 사례다.
- 한국 사장님에게 직접 닿는 경로는 대부분 "내가 쓰는 SaaS·챗봇 업체가 어떤 모델을 쓰느냐"다. 그래서 뉴스레터의 행동 지침은 "업체에 물어볼 질문 3개"가 가장 실용적이다.

### Gaps
- 국내 업체(네이버 하이퍼클로바X, 카카오 카나나, SKT 에이닷, LG, 업스테이지)의 **2026-09~10월 요금·무료 티어 변경**은 찾지 못했다(Key Question 3 참고).
- 무료 ChatGPT·Gemini 티어의 데이터 학습 사용 조건이 9~10월에 바뀌었는지 확인하지 못했다.
- 일반 소상공인 업무(리뷰 답글, 상품 설명 등)에서 소형 모델과 대형 모델을 직접 비교한 독립 평가는 없었다. 벤치마크는 대부분 벤더 자체 발표다.

## 9–10월 모델 출시·가격 변화(인하·프리미엄)·종료: 정확한 날짜와 숫자

### Takeaway
9/3부터 10/13 사이에 OpenAI(GPT-6 Astra→Sol·Luna→6.1 Sol→Ultrafast·Pro 500), Anthropic(Haiku 5.5), Google(Gemini 4 Argon), Meta(Muse Wonder), Mistral(Large 4)이 한꺼번에 새 모델과 요금을 냈다. 종료는 9/28·10/20·10/23·11/30·2027-01-14로 이어진다.

### Cited Findings
- **2026-09-03** GPT-6 Astra 출시. — [TechCrunch, 2026-09-22](https://techcrunch.com/2026/09/22/openai-launches-gpt-6-sol-and-luna/)(검색 요약); Astra API는 $10/$50 — [eesel AI](https://www.eesel.ai/blog/gpt-6-luna-pricing); [AI Weekly](https://aiweekly.co/alerts/openai-unveils-gpt-61-sol-at-one-fifth-astra-pricing-at-devday)
- **2026-09-22** GPT-6 Sol·Luna 출시. Luna는 $0.10/$0.50(캐시 $0.01)이고 OpenAI 슬로건은 "Build with Sol. Scale with Luna"다. — [TechCrunch](https://techcrunch.com/2026/09/22/openai-launches-gpt-6-sol-and-luna/); [eesel AI](https://www.eesel.ai/blog/gpt-6-luna-pricing); [@OpenAI X](https://x.com/OpenAI/status/2102460975790137662)
- **2026-09-28** gpt-3.5-turbo-instruct 등 OpenAI API 종료. — [Towards AI](https://pub.towardsai.net/langchain-and-llamaindex-still-default-to-gpt-3-5-turbo-openai-turns-it-off-in-16-days-e28456aa7892)
- **2026-09-29** OpenAI DevDay: GPT-6.1 Sol($2/$10, 캐시 $0.10), ChatGPT Pro 500 신설, Pro 200 한도 절반. — [AI Weekly](https://aiweekly.co/alerts/openai-unveils-gpt-61-sol-at-one-fifth-astra-pricing-at-devday); [The Batch](https://www.deeplearning.ai/the-batch/sol-nearly-eclipses-astra); [ProPakistani](https://propakistani.pk/2026/09/30/chatgpt-gets-500-pro-plan-as-openai-halves-pro-200-limits/); [Business Today](https://www.businesstoday.in/technology/news/story/chatgpt-now-has-a-500-monthly-plan-with-8x-faster-computing-what-happens-to-the-200-pro-tier-558697-2026-09-30)
  - WSJ는 OpenAI가 10월로 계획했던 Astra 업그레이드 출시를 안전 문제로 취소했다고 보도했다(2차 인용). — [AI Weekly](https://aiweekly.co/alerts/openai-ships-gpt-61-sol-at-210-cancels-astra-release) **[2차 인용, WSJ 원문 미확인]**
- **2026-09-30** Gemini 4 Argon 공개(사이버 방어 파트너 한정). — [wikidocs 오픈위키](https://wikidocs.net/blog/@openwiki/32282/); [eesel AI](https://www.eesel.ai/blog/gemini-4-argon-pricing)
- **2026-10-06** Mistral Large 4 API 프리뷰(가중치는 10/27 예정). — [The Next Web](https://thenextweb.com/news/mistral-releases-large-4-a-1-trillion-parameter-open-weight-ai-model); [바이라인네트워크](https://byline.network/2026/10/7-507/)
- **2026-10-07** Claude Haiku 5.5: $0.10/$0.50(≤100K), $0.50/$2.50(>100K). 배치는 $0.05/$0.25다. — [VentureBeat](https://venturebeat.com/technology/anthropic-launches-claude-haiku-5-5-with-90-api-price-reduction-matching-gpt-6-luna); [Unite.AI](https://www.unite.ai/anthropic-releases-claude-haiku-5-5-cutting-small-model-api-prices/); 배치 가격 — [LMMarketCap](https://lmmarketcap.com/zh/pricing-page/model/claude-haiku-5-5-batch) **[배치는 애그리게이터 단일]**
- **2026-10-07~08** ChatGPT Chat 탭에 GPT-6 배포(유료 Sol, Free·Go Luna). — [9to5AI](https://9to5ai.tech/openai-gpt-6-astra-sol-luna-launch); [TechZoom](https://techzoom.org/gpt-6-free-chatgpt-users/)
- **2026-10-08** GPT-6.1 Sol Ultrafast: $12/$60(표준의 6배), 최대 8배 속도. — [OpenAI Community](https://community.openai.com/t/ultrafast-is-rolling-out-today-for-gpt-6-1-sol-in-the-api-codex-and-chatgpt-work/1404475); [AlphaSignal](https://alphasignal.ai/news/openai-brings-8x-faster-ultrafast-inference-to-gpt-6-1-sol)
- **2026-10-12** Meta Muse Wonder($4/$20, 캐시 $0.20, 웹 검색 1,000회당 $2.50)와 Muse Wonder Full(Muse Code $50·$200 요금제 전용). Muse Code 요금제는 월 $5·$15·$50·$200이다. — [MarkTechPost](https://www.marktechpost.com/2026/10/13/meta-muse-wonder-muse-wonder-full-release/); [eesel AI](https://www.eesel.ai/blog/meta-muse-wonder-pricing)
- **2026-10-13** Gemini 4 Argon GA: 유료 전용, $2/$10(11/30까지)에서 $4/$20으로, 입·출력 100만 토큰 한도. — [Google AI for Developers](https://ai.google.dev/gemini-api/docs/generate-content/latest-model); [VentureBeat](https://venturebeat.com/technology/google-makes-gemini-4-argon-broadly-available-with-limited-time-low-api-pricing-of-2-10-per-1m-token); [MarkTechPost](https://www.marktechpost.com/2026/10/13/google-gemini-4-argon-api-release/)
- **2026-10-14** OpenAI, GPT-4o·4.1 계열 스냅샷 5개의 2027-01-14 종료 통지. — [Digital Applied](https://www.digitalapplied.com/blog/gpt-4o-gpt-4-1-api-shutdown-january-2027); [FourWeekMBA](https://fourweekmba.com/ai-openai-retires-gpt-4o-and-gpt-41-points-to-010-luna/)
- **앞으로의 일정:** 10/20 Vertex AI Gemini 2.5 종료 — [releases.sh](https://releases.sh/release/rel_7AB-2f7vDUz7kcHHVo6FW). 10/23 OpenAI 29개 ID 종료 — [Towards AI](https://pub.towardsai.net/langchain-and-llamaindex-still-default-to-gpt-3-5-turbo-openai-turns-it-off-in-16-days-e28456aa7892). 10/27 Mistral 가중치 공개 — [TNW](https://thenextweb.com/news/mistral-releases-large-4-a-1-trillion-parameter-open-weight-ai-model). 10/29 Pro 200 기존 구독자 한도 전환 — [Codersera](https://codersera.com/blog/chatgpt-pro-500-plan-explained-2026/). 10/31 Evals 읽기 전용, 11/30 Agent Builder 종료 — [OpenAI Deprecations](https://developers.openai.com/api/docs/deprecations). 11/30 Argon 도입가 종료 — [VentureBeat](https://venturebeat.com/technology/google-makes-gemini-4-argon-broadly-available-with-limited-time-low-api-pricing-of-2-10-per-1m-token). 2027-01-14 GPT-4o 스냅샷 종료.

### Inferences
- 6주 동안 주요 5개사가 모두 새 요금표를 냈다. 사장님이 쓰는 SaaS 업체들도 10~12월 사이 모델 교체와 가격 조정을 공지할 가능성이 높다(추론).

### Gaps
- Sonnet 5.5, Fable 5.1 등 Anthropic의 다른 9~10월 출시 여부와 가격은 확인하지 못했다. Haiku 5.5 기사에 "5.5 라인업 완성"이라는 언급만 있다 — [디지털투데이](https://www.digitaltoday.co.kr/cn/view/112034/anthropic-launches-fast-low-cost-ai-claude-haiku-55-cuts-costs-75-percent).
- Microsoft(Copilot 요금·모델)의 9~10월 변경은 조사 범위에서 찾지 못했다. Maia 300 칩 발표(10/12)는 하드웨어 소식이다 — [Microsoft Source](https://news.microsoft.com/source/emea/2026/10/microsoft-announces-maia-300-its-next-generation-custom-ai-chip/).

## 싼·작은 모델은 이제 일상 업무에 "충분한가", 등급 간 가격 차는 얼마인가

### Takeaway
요약, 분류, 답글 같은 일상 업무에는 "충분하다"는 쪽으로 증거가 모인다. 다만 근거는 대부분 벤더 벤치마크다. 복잡한 에이전트 작업에는 아직 상위 모델을 권하는 의견이 많다. 등급 간 출력 단가 차이는 최대 약 100~120배다.

### Cited Findings
- Anthropic은 Haiku 5.5가 코딩, 컴퓨터 사용, 지식 업무 전반에서 Haiku 4.5보다 크게 나아졌다고 말한다(공식 X 게시물 인용). — [gori.me](https://gori.me/it/171039)
- Haiku 5.5의 겨냥 용도는 배치 처리, 요약, 분류, DB 질의처럼 비용에 민감한 업무다. — [디지털투데이](https://www.digitaltoday.co.kr/cn/view/112034/anthropic-launches-fast-low-cost-ai-claude-haiku-55-cuts-costs-75-percent)
- Anthropic 벤치마크 기준으로 Haiku 5.5는 공통 항목 모두에서 GPT-6 Luna를 앞서며 격차는 에이전트 작업에서 가장 크다. 단순 의사결정의 비용·속도 비교는 결과가 달랐다. — [DataCamp](https://www.datacamp.com/vi/blog/claude-haiku-5-5-vs-gpt-6-luna)
- Luna의 가격 인하에는 대체로 성능 향상이 동반되지 않았고, 까다로운 에이전트 작업용 모델은 아니라는 가이드가 있다. — [eesel AI](https://www.eesel.ai/blog/gpt-6-luna-pricing) **[2차]**
- 중간 등급 GPT-6.1 Sol($2/$10)은 최상위 Astra($10/$50)와 Artificial Analysis 지수 1점 이내이고, 작업당 비용은 4분의 1 미만이다. — [AI Weekly](https://aiweekly.co/alerts/openai-unveils-gpt-61-sol-at-one-fifth-astra-pricing-at-devday); [The Batch](https://www.deeplearning.ai/the-batch/sol-nearly-eclipses-astra)
- 등급별 출력 단가(100만 토큰당): Luna·Haiku 5.5 $0.50 / Mistral Large 4 $4.18 / Sol·Argon(도입가) $10 / Muse Wonder·Argon(12월~) $20 / Astra $50 / Sol Ultrafast $60. — [eesel(Luna)](https://www.eesel.ai/blog/gpt-6-luna-pricing); [VentureBeat(Haiku)](https://venturebeat.com/technology/anthropic-launches-claude-haiku-5-5-with-90-api-price-reduction-matching-gpt-6-luna); [OrcaRouter(Mistral)](https://www.orcarouter.ai/blog/mistral-large-4); [OpenAI(Sol)](https://openai.com/index/introducing-gpt-6-1-sol/); [VentureBeat(Argon)](https://venturebeat.com/technology/google-makes-gemini-4-argon-broadly-available-with-limited-time-low-api-pricing-of-2-10-per-1m-token); [eesel(Muse)](https://www.eesel.ai/blog/meta-muse-wonder-pricing); [AI Weekly(Astra)](https://aiweekly.co/alerts/openai-unveils-gpt-61-sol-at-one-fifth-astra-pricing-at-devday); [OpenAIDevs X(Ultrafast)](https://x.com/OpenAIDevs/status/2108262830348886150)
- 단, 작업당 비용은 단가와 다를 수 있다. 최대 추론 설정에서 Haiku 5.5는 작업당 출력 토큰 약 162K, Luna는 약 50K를 쓴다. — [Artificial Analysis](https://artificialanalysis.ai/articles/claude-haiku-5-5) **[검색 요약 기준]**

### Inferences
- 사장님 업무 대부분(짧은 문구 생성, 리뷰 답글, 요약)은 10만 토큰 이하라 저가 구간에 들어간다. 그래서 저가 모델의 이점이 가장 크게 나는 영역이다(추론).
- 이전 호 테마 2가 "40배"를 썼으므로, 이번에는 "충분한가"의 답보다 위쪽 프리미엄(B)이나 숨은 비용(D)을 새 각도로 잡는 편이 낫다.

### Gaps
- 한국어 소상공인 업무(리뷰 답글, 상세페이지 문구)에서 등급별 품질을 비교한 독립 평가는 찾지 못했다.

## 한국에서 플랜·무료 티어가 바뀐 소비자 AI 앱 (ChatGPT Go/Plus, Gemini, Claude, 하이퍼클로바X, 카나나, 에이닷)

### Takeaway
확인된 9~10월 변화는 모두 해외 앱이다. ChatGPT 무료·Go의 GPT-6 Luna 전환(9/22~10/8), ChatGPT Pro 500 신설과 Pro 200 한도 축소(9/29, 10/29 시행), Gemini 4 Argon의 유료 전용(10/13)이 그것이다. **국내 앱(하이퍼클로바X/클로바X, 카나나, 에이닷)의 9~10월 요금·무료 티어 변경은 찾지 못했다.**

### Cited Findings
- ChatGPT 무료·Go가 GPT-6 Luna로 바뀌었다(9/22 데스크톱, 10/8 Chat 탭). — [TechCrunch](https://techcrunch.com/2026/09/22/openai-launches-gpt-6-sol-and-luna/); [Digital Today](https://www.digitaltoday.co.kr/en/view/112142/openai-to-make-gpt-6-available-to-free-users-introduce-intelligent-ui); [TechZoom](https://techzoom.org/gpt-6-free-chatgpt-users/)
- ChatGPT Pro 500($500) 신설, Pro 200 한도 절반, 기존 구독자는 10/29까지 옛 한도. — [ProPakistani](https://propakistani.pk/2026/09/30/chatgpt-gets-500-pro-plan-as-openai-halves-pro-200-limits/); [dsebastien](https://www.dsebastien.net/2026-09-29-chatgpt-pro-500-the-500-plan-that-came-with-a-pro-200-cut/). 한 국내 기사는 요금제 구성을 8달러·20달러·100·200달러에 500달러 신설로 정리했고, 200달러 Pro 한도가 Plus 대비 20배에서 10배로 줄었다고 썼다(검색 요약). 제목 "싼 구독료 미끼로 AI 의존 높이더니… 챗GPT 월67만원"으로 미루어 이 기사로 추정된다 — [Daum 뉴스](https://v.daum.net/v/4tMQEh4qlv) **[원문 미열람, 날짜·귀속 추정]**
- 한국 Go는 15,000원(출시 당시, 미국 대비 약 27% 비쌈)이고 광고가 붙는다. Plus 이상은 광고가 없다. — [네이트뉴스](https://m.news.nate.com/view/20260119n34230); [Korea Times](https://www.koreatimes.co.kr/business/companies/20260619/openai-brings-chatgpt-ads-to-korea-keeps-paid-plans-ad-free) **[배경]**
- Gemini 4 Argon은 무료 계정에서 쓸 수 없고 Google AI Pro·Ultra가 필요하다(Pro 포함 여부는 상충). — [Layer3 Labs](https://www.layer3labs.io/guides/is-gemini-4-argon-free); [Let's Data Science](https://letsdatascience.com/news/google-releases-gemini-4-argon-for-scientific-computing-644a49ff)
- 국내 Gemini 정리(2026-09-15 블로그): 무료로 Gemini 3 Pro·Deep Research·이미지 생성을 쓸 수 있다. Ultra 원화 가격은 119,000원과 300,000원 두 가지로 표기돼 있다. 대학생 AI Plus 1년 무료는 2026-12-31 종료로 표기돼 있다. — [디지털마케터](https://www.digitalmarketer.co.kr/insights/gemini-free-limits-guide) **[단일 출처·블로그]**
- **[배경]** Claude: Fable 5가 7/20부터 Pro 포함분에서 빠졌다(일회성 $100 크레딧 후 API 요금). — [The Decoder](https://the-decoder.com/anthropic-slashes-claude-fable-5-limits-in-max-and-team-premium-and-pushes-pro-users-toward-api-pricing/); [Digital Applied](https://www.digitalapplied.com/blog/claude-fable-5-usage-credits-july-7-pricing-guide-2026). 5월에는 '무제한 AI' 종료와 에이전트 과금 전환으로 "AI 비용 2~3배"라는 분석이 나왔다 — [머니투데이, 2026-05-18](https://www.mt.co.kr/tech/2026/05/18/2026051810232766772)
- **[배경]** 카카오: '카나나 인 카카오톡'은 3월 안드로이드까지 정식 출시를 마쳤다. 카카오톡에 ChatGPT Go 플랜을 적용할 예정이라는 언급이 있다. — [증권사 리포트, 2026-05](https://stock.pstatic.net/stock-research/company/57/20260508_company_817732000.pdf) **[검색 요약 기준, 어느 리포트의 언급인지 귀속 불확실]**
- **[배경]** 네이버클라우드는 DTW 2026(5월)에서 하이퍼클로바X 멀티모달·VLM·옴니모델 라인업을 하반기에 내놓겠다고 밝혔다. — [전자신문, 2026-05-20](https://www.etnews.com/20260520000317)
- **[배경]** 독자 AI 파운데이션 모델 2차 평가(8/18): 업스테이지·SKT·LG가 3차로 진출했다. 한 매체는 SKT 종합 1위, 업스테이지 2위로 보도했다. — [머니투데이, 2026-08-18](https://www.mt.co.kr/tech/2026/08/18/2026081814570930924); [MTN, 2026-08-27](https://news.mtn.co.kr/news-detail/2026082720102251703)
- 10월 초 SKT·업스테이지 등이 '독자 AI 사이버보안 협의체'를 출범했다. SKT는 A.X K3에, 업스테이지는 차기 솔라에 보안 데이터를 학습시킬 계획이다. — [서플](https://supple.kr/news/cmuytphb7003zgf03menqsf1m) **[단일 출처, 날짜는 검색 요약상 "10일 전"]**

### Inferences
- 국내 앱 요금에 9~10월 소식이 없다는 것 자체가 신호일 수 있다. 국내 사업자는 아직 무료 확산 단계이고, 증권사는 카나나 수익화를 2027년 상반기로 본다(검색 요약상 증권사 전망, 리포트 귀속 불확실). 뉴스레터에서 "국내 AI는 아직 공짜, 해외 AI는 층이 나뉘는 중"이라는 대비로 쓸 수는 있다. 다만 근거가 약하니 단정하지 말 것.

### Gaps
- 클로바X, 카나나, 에이닷, 익시오 등 국내 소비자 앱의 9~10월 요금·한도 변경: 검색 3회에서 관련 기사가 나오지 않았다. 네이버·카카오·SKT 보도자료를 직접 확인해야 한다(이 환경에서는 열람 불가).
- ChatGPT Go·Plus의 현재 원화 가격(13,000원 표기 여부)은 공식 페이지로 확인하지 못했다.
- Claude 무료·Pro 플랜의 9~10월 변경은 찾지 못했다.

## 소상공인이 이미 쓰는 도구(챗봇·자동화)를 깨뜨릴 수 있는 종료·변경

### Takeaway
가장 큰 위험은 **10/23 OpenAI 29개 모델 ID 종료**다. 특히 LangChain·LlamaIndex 기본값이 gpt-3.5-turbo라서 "모델을 지정한 적 없는" 도구도 멈출 수 있다. 다음은 Gemini 2.5 종료(Vertex 10/20, Gemini API는 날짜가 상충하며 신규 프로젝트 제한), **11/30 OpenAI Agent Builder 종료**, 2027-01-14 GPT-4o·4.1 스냅샷 종료다.

### Cited Findings
- 10/23 대상과 기본값 문제. — [Towards AI](https://pub.towardsai.net/langchain-and-llamaindex-still-default-to-gpt-3-5-turbo-openai-turns-it-off-in-16-days-e28456aa7892); [OpenAI Community](https://community.openai.com/t/deprecation-notice-upcoming-model-shutdowns-in-2026/1379553)
- gpt-image-1도 10/23 종료 대상이다. 이미지 자동생성 도구에 영향이 있다. — [OpenAI Community](https://community.openai.com/t/deprecation-notice-upcoming-model-shutdowns-in-2026/1379553). 대체가 GPT-5.6 계열과 gpt-image-2라는 3자 가이드 언급도 있다(검색 요약상 어느 페이지인지 특정 불가. 후보는 [geeks.it.com](https://geeks.it.com/?p=976), [vorplabs](https://vorplabs.com/models/openai-api-model-retirements)) **[귀속 불확실]**
- 파인튜닝: 기존 고객의 신규 파인튜닝 작업 생성이 2027-01-06 이후 막힌다는 3자 정리가 있다(검색 요약, 페이지 특정 불가) **[귀속 불확실]**. GPT-4o·4.1 파인튜닝 버전은 2027-01-14에 함께 중단된다 — [Digital Applied](https://www.digitalapplied.com/blog/gpt-4o-gpt-4-1-api-shutdown-january-2027)
- Agent Builder 11/30 종료, Evals 10/31 읽기 전용. — [OpenAI Deprecations](https://developers.openai.com/api/docs/deprecations); [TheRouter.ai](https://therouter.ai/news/openai-evals-agent-builder-prompts-deprecation-november-2026/)
- Gemini 2.5: Vertex 10/20. Gemini API는 날짜가 삭제됐다는 보도와 10/16 표기가 엇갈린다. 신규 프로젝트 404 제보가 있다. — [releases.sh](https://releases.sh/release/rel_7AB-2f7vDUz7kcHHVo6FW); [tokencost.app](https://tokencost.app/blog/gemini-2-5-shutdown-october-20-migration-cost); [Google AI Forum](https://discuss.ai.google.dev/t/gemini-2-5-pro-returns-no-longer-available-to-new-users-contradicts-official-deprecation-date-oct-16-2026/176380)
- Gemini 2.5 후속 모델명은 출처마다 다르다(gemini-3.5/3.6/3.7-flash). — [releases.sh](https://releases.sh/release/rel_7AB-2f7vDUz7kcHHVo6FW); [Firebase AI Logic](https://firebase.google.com/docs/ai-logic/data-governance) **[어느 것이 맞는지 미확인]**
- Haiku 5.5로 바꿀 때 안전 규칙 변경으로 기존 프롬프트 동작이 달라질 수 있으니 테스트하라는 해설이 있다. — [pasqualepillitteri.it](https://pasqualepillitteri.it/tr/news/17766/claude-haiku-5-5-sizintisi-opus) **[단일 해설]**

### Inferences
- 사장님 대부분은 API를 직접 쓰지 않는다. 그러나 2024~25년에 외주로 만든 스마트스토어·카페24·자체몰 챗봇, 노코드(Make·Zapier) 자동화, 블로그 자동글 도구는 구형 ID를 그대로 둔 경우가 흔할 것이다(추론, 국내 피해 사례 기사는 찾지 못함).
- 실무 체크리스트(추론): ① 쓰는 AI 도구 목록 만들기 ② 업체에 사용 모델명과 10/23 대응 여부 묻기 ③ 10/23 전후로 자동응답 결과 직접 확인하기 ④ 새 모델로 바뀌면 말투와 가격 다시 보기.

### Gaps
- 10/23 종료로 국내 서비스가 영향을 받은 사례나 국내 언론 보도는 찾지 못했다(검색 1회, 결과 없음).
- 카카오톡 채널 챗봇, 네이버 톡톡 AI 등 국내 플랫폼이 구형 OpenAI 모델에 의존하는지는 확인하지 못했다.

## X(트위터)·Threads에서 널리 이야기됐는가 (특정 게시물·계정)

### Takeaway
공식 계정 발표 게시물은 확인했다(@OpenAI, @OpenAIDevs, Anthropic 공식 X). 반응은 Pro 200 한도 축소·$500 요금제 불만이 가장 뚜렷하다. **Threads나 한국어 SNS에서 화제가 된 게시물은 찾지 못했다.** 직접 열람이 막혀 조회수·인용 수는 확인하지 못했다.

### Cited Findings
- @OpenAI의 GPT-6 Sol·Luna 발표 게시물: "Please welcome GPT-6 Sol and GPT-6 Luna to the GPT-6 universe…" — [x.com/OpenAI/status/2102460975790137662](https://x.com/OpenAI/status/2102460975790137662)
- @OpenAIDevs의 Ultrafast 가격 게시물($12/$60, 장애 디버깅·앱 조작 에이전트·실시간 경험용). — [x.com/OpenAIDevs/status/2108262830348886150](https://x.com/OpenAIDevs/status/2108262830348886150) (로컬 덱 10/22 출처, 이번에 재열람하지 못함)
- Anthropic 공식 X의 Haiku 5.5 게시물(4.5 대비 큰 향상, 10만 토큰 이하 작업에서 특히 가성비)은 일본 매체 인용으로만 확인했다. — [gori.me](https://gori.me/it/171039) **[게시물 URL 미확인]**
- **[배경]** Anthropic의 7/18 X 공지(Fable 5 요금제 정리)는 2차 매체들이 인용했다. — [The Decoder](https://the-decoder.com/anthropic-slashes-claude-fable-5-limits-in-max-and-team-premium-and-pushes-pro-users-toward-api-pricing/)
- OpenAI의 'Tibo'가 기존 Pro 구독자는 20배 한도를 "for a while" 유지하고 "lots of credits"를 받는다고 썼다(2차 인용). — [Codersera](https://codersera.com/blog/chatgpt-pro-500-plan-explained-2026/); [dsebastien](https://www.dsebastien.net/2026-09-29-chatgpt-pro-500-the-500-plan-that-came-with-a-pro-200-cut/) **[원 게시물 URL 미확인]**
- 반응: DevDay 중에 한도를 깎은 것이 반발을 샀고 Plus 사용자가 가장 불만이라는 논평이 있다 — [dsebastien](https://www.dsebastien.net/2026-09-29-chatgpt-pro-500-the-500-plan-that-came-with-a-pro-200-cut/); [Aixploria](https://www.aixploria.com/en/ai-radar/chatgpt-500-dollar-tier-buys-speed-200-plan-shrinks/). 36Kr 기사 제목이 "$500 진입 문턱에 사용자 분노, 속도는 사지만 한도는 더 빨리 소진"이라는 취지라는 검색 요약도 있다 — [36Kr](https://eu.36kr.com/en/p/4018091622485894) **[제목 요약만, 본문 미확인]**
- Haiku 5.5 출시 전 "Opus를 넘는다"는 유출설이 돌았고, Anthropic은 출시 예정만 확인했다. 유출 내용에는 근거가 없었다는 해설이 있다. — [pasqualepillitteri.it](https://pasqualepillitteri.it/zh/news/17776/claude-haiku-5-5-xielou-opus)

### Inferences
- 개발자·파워유저 커뮤니티에서 가장 많이 다툰 주제는 "비싼 속도"와 "구독 한도 축소"였다. 이는 후보 B(요금 양극화) 논지와 맞는다. 다만 한국 소상공인 커뮤니티의 반응 근거는 없다.

### Gaps
- Threads, 네이버 카페, 한국 X 계정의 반응은 찾지 못했다. SNS 검색 도구가 없고 X 페이지 직접 열람도 막혔다.
- 게시물별 조회·인용·좋아요 수는 확인할 수 없었다.
