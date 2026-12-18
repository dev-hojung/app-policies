# app-policies

모든 앱의 개인정보처리방침(과 일부 앱의 이용약관·지원 페이지)을 모은 정적 사이트. GitHub Pages(`dev-hojung/app-policies`, 공개 저장소)로 게시한다. 게시는 대표 승인 후.

| 페이지 | 파일 | 공개 URL |
|---|---|---|
| 목록 | `index.html` | `https://dev-hojung.github.io/app-policies/` |
| Strike Log | `strike-log/privacy/index.html` | `https://dev-hojung.github.io/app-policies/strike-log/privacy/` |
| Bounce Tower | `bounce-tower/privacy/index.html` | `https://dev-hojung.github.io/app-policies/bounce-tower/privacy/` |
| Strike Log 이용약관 | `strike-log/terms/index.html` | `https://dev-hojung.github.io/app-policies/strike-log/terms/` (시행 중 작성, #454 · 앱 내장 약관(2026-05-22) 개정판, 목록 카드에서 링크) |
| Bounce Tower 이용약관 | `bounce-tower/terms/index.html` | `https://dev-hojung.github.io/app-policies/bounce-tower/terms/` (시행 중 작성, #454 · 첫 약관, 목록 카드·앱 계정 창에서 링크) |
| Plain Focus | `plain-focus/privacy/index.html` | `https://dev-hojung.github.io/app-policies/plain-focus/privacy/` |
| Plain Interval | `plain-interval/privacy/index.html` | `https://dev-hojung.github.io/app-policies/plain-interval/privacy/` |
| Plain Cards | `plain-cards/privacy/index.html` | `https://dev-hojung.github.io/app-policies/plain-cards/privacy/` (앱 상수도 하이픈으로 통일, #339) |
| Calm Pour Sort | `calm-pour-sort/privacy/index.html` | `https://dev-hojung.github.io/app-policies/calm-pour-sort/privacy/` (시행 중, #413 · 앱 상수도 하이픈) |
| Plain Budget / 담백가계부 (구 Today Budget, #467) | `today-budget/privacy/index.html` | `https://dev-hojung.github.io/app-policies/today-budget/privacy/` (시행 중, #452 · 앱 상수 하이픈) |
| Plain Budget 이용약관 | `today-budget/terms/index.html` | `https://dev-hojung.github.io/app-policies/today-budget/terms/` (시행 중, #452 · 첫 약관 페이지, 목록 카드에서 링크) |
| Plain Focus 지원 | `plain-focus/support/index.html` | `https://dev-hojung.github.io/app-policies/plain-focus/support/` (App Store 지원 URL, #339) |
| Plain Interval 지원 | `plain-interval/support/index.html` | `https://dev-hojung.github.io/app-policies/plain-interval/support/` (App Store 지원 URL, #339) |
| 404 | `404.html` | 없는 주소 전체 (GitHub Pages가 저장소 루트의 `404.html`을 보여 줌) |

- **저장소 이름은 반드시 `app-policies`(하이픈).** Pages URL 경로가 저장소 이름을 따른다. 로컬 폴더명은 회사 규칙상 `app_policies`.
  - 로컬 `origin`은 `https://github.com/dev-hojung/app-policies.git`(하이픈)이다(#339, 2026-12-11 `git remote -v` 확인). Pages도 `/app-policies/` 경로로 열린다(목록·방침 200 측정).

## 게시 상태 (#32, 2026-11-22)

> 대표 결정(2026-12-16): 시행일 = 이 저장소(GitHub)에 처음 올린 날. 초안으로 게시하지 않고 올리는 즉시 시행 중으로 표시한다. 새 앱도 첫 게시와 함께 시행 중으로 올린다.

| 페이지 | 상태 |
|---|---|
| `index.html` | 게시 가능. 카드 7개(#410 Calm Pour Sort, #452 Today Budget 추가), 상태 배지(`In effect · 시행 중` / `Draft · 초안`). **모든 카드에 방침·데이터 삭제 링크 2개** (#264). 초안도 목록에서 열린다 |
| `404.html` | 게시 가능 (#259). `noindex`. 링크는 `/app-policies/` 절대 경로만(어느 깊이의 주소에서도 열리므로). 모든 앱 방침 링크, 초안 버튼은 문구 끝에 `(Draft · 초안)` (#264) |
| `plain-focus/privacy/` | **게시 가능.** 운영자명·연락처·시행일 채움(2026-11-22). Play Console 등록 URL: `https://dev-hojung.github.io/app-policies/plain-focus/privacy/` |
| `bounce-tower/privacy/` | **시행 중(2026-12-16 전환).** 시행일 2026-11-21(처음 게시일). 운영자·보호책임자 김호정 / Hojung Kim, 연락처 dev.hojung@gmail.com, 삭제 처리 기한 7일, Analytics 보관 기간 2개월(GA4 기본값 — Firebase 콘솔 설정을 바꾸면 이 값도 고친다) |
| `strike-log/terms/` | **시행 중으로 작성(#454, 시행일 2026-12-17 제안).** 기존 회원 약관 개정이라 약관 2항대로 **앱 안 공지 7일(불리하면 30일) 뒤 게시**하고, 게시일로 날짜 4곳(EN·KO 각 2곳)을 고친다. 근거: 앱 내장 약관(`strike_log_app` `terms_of_service_page.dart` #454 이전판), 클럽 체험 30일·만료 뒤 제한(`strike_log_api/src/groups/README.md` #207, `auth/club-access.guard.ts`, `games/games.service.ts`), 광고 배너·전면(`strike_log_app/lib/core/README.md`), 신고 경로(계정 설정 > 관리자 문의). 바뀐 점: 실명 삭제, 광고 현재형, 신고 조항(24시간 확인 — 대표 확인 필요), 홍보 무상 이용 삭제, 분쟁 면책 축소·고의/중과실 단서, Apple EULA 조항. **차단 기능은 없어 쓰지 않음**(후속 과제) |
| `bounce-tower/terms/` | **시행 중으로 작성(#454, 시행일 2026-12-17 제안 — 게시일과 다르면 EN·KO 2곳씩 수정).** 근거: 익명 계정·`ACCT_LINK_ENABLED=false`·닉네임 2~12자·삭제 경로(`bounce_tower/assets/www/index.html`), 전면·보상형(`lib/ads.dart`), IAP 패키지 없음(`pubspec.yaml`). 앱 링크는 `lib/main.dart` `policyUrls`(앱 업데이트 전까지 미반영) |
| `strike-log/privacy/` | **시행 중(2026-12-16 전환, #265).** 시행일 2026-12-12(#358 대표 결정). 운영자명 김호정/Hojung Kim, 삭제 처리 기한 7일, Discord 문의 사본 보관 90일, 서버 리전 미국 서부(Railway US West). 대표 작업: 서버 `PRIVACY_POLICY_REDIRECT=true`, Play Console URL 교체 |
| `plain-interval/privacy/` | **시행 중(2026-12-16 전환, #160).** 시행일 2026-12-04(처음 게시일). 원문 `hiit_interval_timer/docs/privacy_policy.md`(시행일 같이 채움, 최종 수정 2026-11-25) |
| `plain-focus/support/`, `plain-interval/support/` | **`plain-focus/support/` 게시됨(200, #441 2026-12-17 측정, App Store 지원 URL로 등록됨).** `plain-interval/support/`는 #493 범위. (#339, 2026-12-11 생성) App Store 지원 URL용. 본문은 각 앱 `docs/app_store_listing.md` "지원 페이지 문안"을 그대로 옮기고, 이메일은 방침에 공개된 `dev.hojung@gmail.com`, 방침 링크는 `../privacy/`로 바꿨다. `noindex`·DRAFT 배너 없음, 날짜 줄 없음. 목록·404 카드에는 넣지 않음(카드 링크 규칙 유지). 문안은 iOS 기준("iOS Settings") — 이메일 최종 확정은 대표 |
| `plain-cards/privacy/` | **시행 중(2026-12-16 전환, #259).** 시행일 2026-12-09(처음 게시일). 근거는 `plain_cards` 코드(sqflite 덱·카드, shared_preferences 설정, 광고 SDK만 네트워크 사용) |
| `today-budget/privacy/`, `today-budget/terms/` | **시행 중(#452, 시행일 2026-12-17 제안 — 게시일과 다르면 대표 게시 전 날짜 수정: 각 페이지 EN·KO 2곳 + 앱 `docs/*.md` 2곳).** 근거는 `daily_budget_tracker` 코드(drift DB 4테이블 `lib/data/app_database.dart`, SharedPreferences 키 8개 `lib/core/storage/prefs_keys.dart`, 자동 백업 허용 목록 `res/xml/*backup_rules.xml`, 배너는 내역·통계만, 전면·보상형 없음, iOS ATT 미사용)와 출시 APK 권한 10줄(`daily_budget_tracker/docs/store_privacy_answers.md` 3장). 원문 `daily_budget_tracker/docs/privacy_policy.md`·`terms_of_use.md`. 약관은 금융 조언 아님·데이터 기기 저장·고의/중과실 면책 제외·전속관할 없음·Apple 표준 EULA 병행 적용. 앱 이름은 Plain Budget / 담백가계부로 확정(#467), 패키지는 `com.plan.budget`(#468 확정). 두 페이지 본문은 새 이름으로 반영됐고 구 패키지 문자열은 0건(2026-12-18 `grep` 확인). 운영자/연락처·시행일·약관 법률 문구는 대표 확인 필요 |
| `calm-pour-sort/privacy/` | **시행 중(#413, 시행일 2026-12-16 — 게시일과 다르면 대표 게시 전 날짜 2곳 수정).** #410 초안을 시행 전환: `DRAFT` 배너·`noindex` 삭제, 목록·404 시행 중 묶음. 근거는 `calm_pour_sort` 코드(shared_preferences 키 13개 `lib/core/storage/prefs_keys.dart` — #411에서 최소 이동 기록·효과음·기기 안 계측 로그 2개 추가, 광고 SDK만 네트워크 사용, 플레이 화면 광고 요청 0건, 전면은 6레벨부터·첫 세션 제외·3분 간격)와 병합 매니페스트 권한 9줄. 원문은 `calm_pour_sort/docs/privacy_policy.md`, Play Data safety 답변은 `calm_pour_sort/docs/data_safety.md`. 앱 이름(가칭)·패키지 `com.calmpoursort.app`·운영자/연락처·시행일은 제안값으로 채움(대표 확인 필요, #413 보고서) |

- 운영자명(김호정 / Hojung Kim)과 연락처(dev.hojung@gmail.com)는 출시된 Strike Log 앱의 방침에 이미 공개된 값을 썼다.
- 확인 도구에서 `mailto:` 링크를 허용하도록 수정했다.
- 각 페이지는 단일 HTML(스타일 내장, JS·외부 리소스 없음). 영어(`#en`) 다음 한국어(`#ko`).
- 계정 삭제 앵커(Play Console '데이터 삭제' URL 입력용): `strike-log/privacy/#delete-account`, `bounce-tower/privacy/#delete-data`, `plain-interval/privacy/#delete-data`, `plain-cards/privacy/#delete-data`, `calm-pour-sort/privacy/#delete-data`, `today-budget/privacy/#delete-data`. 이 URL·앵커는 바꾸지 않는다.
- 방침 페이지 공통 틀(#259): 상단·하단 "← All policies" 링크, 스크롤해도 남는 EN/KO 바(CSS `position: sticky`, 높이 65px), 앵커 가림 방지(`scroll-margin-top: 80px`), 영어 날짜 줄과 한국어 섹션 맨 위 날짜 줄(값이 같아야 함). 본문(`section#en`·`#ko`)은 이 틀 작업에서 바꾸지 않았다.
- 게시 전 `[대표 확인 필요: …]` 문자열을 모두 실제 값으로 바꾼다: `grep -rn "대표 확인 필요" .`
- **초안 공개 노출(#264):** 초안 페이지도 목록·404에서 공개 링크되므로, 초안에 남은 `[대표 확인 필요: …]` 문구가 사용자에게 그대로 보인다. 게시 전에 값을 채울지, 이대로 공개할지 대표가 확인한다. 초안은 `noindex`라 검색에는 나오지 않는다.
- `.nojekyll`: Jekyll 처리 없이 그대로 게시.
- 앱의 SDK·권한·수집 데이터가 바뀌면 해당 페이지를 같이 고치고 날짜를 갱신한다.

## 게시 전 점검 (`python3 tools/check_policies.py`)

`ALL OK`가 나와야 게시한다. 점검 항목:
- HTML 구조, 외부 리소스·JS 금지, EN/KO 섹션 수 일치
- 링크: `경로#앵커`는 대상 파일과 그 안의 `id`까지 확인. `/app-policies/…` 절대 경로는 저장소 루트 기준, 그 밖의 `/…`는 실패. `404.html`은 절대 경로만 허용
- 방침 페이지 공통 틀: 상단·하단 목록 링크, sticky `nav.lang`(#en·#ko), `scroll-margin-top`, 영어·한국어 날짜 줄과 두 날짜의 일치(`2026-11-22` = `2026년 11월 22일`)
- 목록: 카드 순서, 배지 글자와 `DRAFTS` 일치, **`APPS`의 모든 카드**에 방침·삭제 링크 2개(카드 안 링크는 자기 앱 `<슬러그>/privacy/`만), `meta description`에 모든 앱
- 404: 방침 링크 집합 = `APPS` 전체, 초안 버튼은 문구에 `(Draft · 초안)`이 있고 시행 중 버튼에는 없음
- 지원 페이지(`SUPPORTS`, #339): 상단·하단 목록 링크, `nav.lang`(#en·#ko), `section#en`·`#ko`, `mailto:` 링크, 두 섹션 모두 `../privacy/` 링크, `noindex` 금지, `<대표 확정 …>`·`[대표 확인 필요: …]` 잔존 금지
- 약관 페이지(`TERMS`, #452): 방침 공통 틀(상단·하단 목록 링크, sticky `nav.lang`, `scroll-margin-top`, 영·한 날짜 줄 일치), EN/KO h2 개수 일치, 두 섹션 모두 `../privacy/` 링크, `mailto:` 링크, `noindex`·`DRAFT` 금지, 자리표시 잔존 금지. 약관이 있는 앱은 목록 카드에 `<슬러그>/terms/` 링크가 반드시 있어야 하고(그 외 앱 카드는 `privacy/`만), 앱 코드의 `/app-policies/<슬러그>/terms` 상수도 폴더와 같아야 한다(없으면 실패)
- 등록 누락: 저장소의 `*/privacy/index.html` 폴더가 `APPS`에 없으면 실패. `*/support/` 폴더가 `SUPPORTS`에 없으면 실패. `*/terms/` 폴더가 `TERMS`에 없거나 `TERMS` 항목이 `APPS` 앱이 아니면 실패. `DRAFTS` 항목이 `APPS` 방침이 아니면(오타) 실패
- 시행 중 페이지(목록·404·모든 앱 방침)에 `[대표 확인 필요: …]`가 남아 있으면 실패
- 초안(현재 없음 — 게시 = 시행) 표시: `noindex`, `DRAFT` 배너. 시행 중 페이지에는 `noindex` 금지
- 앱 상수 정합(#410): 옆 폴더에 앱 코드가 있으면(`../<앱 폴더>/…`, 목록은 `APP_URL_SOURCES`) 앱의 방침 URL 상수에 들어 있는 슬러그가 이 저장소 폴더와 같은지 본다. 시행 중 앱이 다르면 실패하고, 초안 앱이 다르면 `WARN`(통과)이다. `--strict`로 실행하면 초안도 실패한다. 앱 코드가 없으면 `skipped`로 처리한다
- 공개 금지 정보 스캔(`.git`·`.omc` 제외 전 파일): 회사 메일·도메인, 로컬 경로, 개인키, Google/GitHub/AWS 키, 웹훅, JWT, 실제 AdMob 단위 ID, 비밀번호 대입, 사설 IP, 금지 파일(.env·키스토어·key.properties·google-services.json)

## Plain Interval 시행 전환 절차 (#160, 대표가 시행일·패키지명 확정 후)

1. 시행일 채우기: `hiit_interval_timer/docs/privacy_policy.md`(영·한)와 `plain-interval/privacy/index.html`(영·한 meta 줄) 둘 다. 원문을 고쳤다면 "최종 수정일"도 두 파일에서 같이 바꾼다(앱 ARB와 날짜가 같아야 함 — 앱 테스트 `ios_qa_fixes_test.dart`).
2. 페이지에서 `DRAFT` 배너 줄과 `<meta name="robots" content="noindex">` 삭제.
3. `tools/check_policies.py`의 `DRAFTS`에서 `plain-interval/privacy/index.html` 제거.
4. `index.html` Plain Interval 카드: 배지를 `<span class="badge badge-live">In effect · 시행 중</span>`로 바꾸고(링크 2개는 이미 있음), 카드를 시행 중 카드 묶음(초안 카드보다 위)으로 옮긴다.
5. `404.html`의 `/app-policies/plain-interval/privacy/` 버튼 문구 끝에서 ` (Draft · 초안)`을 지우고, 시행 중 버튼 묶음으로 옮긴다. `python3 tools/check_policies.py` → `ALL OK` 확인.
6. 대표가 게시 → Play Console 방침 URL `…/plain-interval/privacy/`, 데이터 삭제 URL `…/plain-interval/privacy/#delete-data` 등록.
7. 앱 출시 빌드에 `--dart-define=PRIVACY_POLICY_PUBLISHED=true` 적용(앱 상수 URL은 끝 `/` 없음 — 게시 후 기기에서 리다이렉트 확인).

## Plain Cards 시행 전환 절차 (#259, 대표 확정 후)

0. ~~경로 확정과 앱 상수 정합~~ **완료(#339, 2026-12-11).** 앱 상수 `plain_cards/lib/app_scope.dart` `AppInfo.privacyPolicyUrl` 기본값을 `…/app-policies/plain-cards/privacy/`(하이픈, 끝 `/`)로 바꿨다. 예전 밑줄 주소는 404였다(측정). 남은 일: `plain_cards/README.md`·`plain_cards/lib/core/README.md`의 예전 주소 표기 정리(Plain Cards 출시 준비 업무).
1. 대표 확정: 패키지명 `com.plaincards.app`, 운영자·보호책임자·연락처(다른 앱과 같은 값 사용 여부), 대상 연령(Play 설정 13세 이상), 시행일.
2. 시행일 채우기: 영어 meta 줄과 한국어 섹션 meta 줄 둘 다(같은 날). 앱 코드가 바뀌었으면 3·6항(저장 정보·권한)을 코드와 다시 대조하고 "최종 수정일"을 갱신한다.
3. 페이지에서 `DRAFT` 배너 줄과 `<meta name="robots" content="noindex">` 삭제.
4. `tools/check_policies.py`의 `DRAFTS`에서 `plain-cards/privacy/index.html` 제거.
5. `index.html` Plain Cards 카드: 배지를 `In effect · 시행 중`(`badge-live`)으로 바꾸고(링크 2개는 이미 있음) 시행 중 카드 묶음으로 이동. `404.html`의 `/app-policies/plain-cards/privacy/` 버튼 문구 끝에서 ` (Draft · 초안)`을 지우고 시행 중 버튼 묶음으로 이동.
6. `python3 tools/check_policies.py` → `ALL OK` 확인.
7. 대표가 게시 → Play Console 방침 URL `…/plain-cards/privacy/`, 데이터 삭제 URL `…/plain-cards/privacy/#delete-data` 등록.

## Calm Pour Sort 시행 전환 절차 (#410 작성, #413에서 0~6단계 완료 · 7단계 대표 대기)

0. 앱 상수 정합 — **완료(#413, 2026-12-16)**: `calm_pour_sort/lib/app_scope.dart` `AppInfo.privacyPolicyUrl` 기본값을 `…/app-policies/calm-pour-sort/privacy/`(하이픈, 끝 `/`)로 고치고 회귀 테스트 `test/app_info_test.dart`를 추가했다. `python3 tools/check_policies.py --strict` → `calm-pour-sort: OK`.
1. 대표 확정: 목표 4 예외(P2) 승인, 앱 이름(가칭 Calm Pour Sort), 패키지명 `com.calmpoursort.app`, 운영자·보호책임자·연락처(다른 앱과 같은 값 사용 여부), 대상 연령(Play 설정 13세 이상), 시행일.
2. 앱 코드와 다시 대조: 저장 키(`prefs_keys.dart`) ↔ 3항, 광고 화면·전면 조건(`interstitial_policy.dart`·`level_ads.dart`·`BannerSlot` 위치) ↔ 5항, 출시 빌드 병합 매니페스트 권한 ↔ 6항, 출시 빌드의 `play-services-ads` 버전 ↔ Google 공식 Data disclosure 페이지가 기준으로 삼는 버전(`calm_pour_sort/docs/data_safety.md` 0장 표). 바뀌었으면 원문(`calm_pour_sort/docs/privacy_policy.md`)과 이 페이지를 같이 고치고 "최종 수정일"을 갱신한다. 보상형·광고 제거 구매(P3)가 들어가면 5항과 Data safety를 다시 쓴다.
3. 시행일 채우기: 영어 meta 줄과 한국어 섹션 meta 줄 둘 다(같은 날).
4. 페이지에서 `DRAFT` 배너 줄과 `<meta name="robots" content="noindex">` 삭제. `tools/check_policies.py`의 `DRAFTS`에서 `calm-pour-sort/privacy/index.html` 제거.
5. `index.html` Calm Pour Sort 카드: 배지를 `In effect · 시행 중`(`badge-live`)으로 바꾸고 시행 중 카드 묶음으로 이동. `404.html`의 `/app-policies/calm-pour-sort/privacy/` 버튼 문구 끝 ` (Draft · 초안)`을 지우고 시행 중 버튼 묶음으로 이동.
6. `python3 tools/check_policies.py --strict` → `ALL OK` 확인(0단계 앱 상수 정합 포함).
7. 대표가 게시 → Play Console 방침 URL `…/calm-pour-sort/privacy/`, (요구 시) 데이터 삭제 URL `…/calm-pour-sort/privacy/#delete-data` 등록, Data safety는 `calm_pour_sort/docs/data_safety.md`대로 입력.

## Strike Log 시행 전환 절차 (#265, 대표가 남은 값 확정·서버 배포 확인 후)

1. 남은 빈칸 9곳 채우기: 시행일(영어 meta 줄 2곳·한국어 meta 줄 2곳, 같은 날), Discord 문의 사본 보관 기간(EN 7항·KO 7항·KO 국외이전 표 Discord 행, 같은 값), 서버 국가·리전(EN 11항·KO 국외이전 표 Railway 행, 같은 값). `grep -n "대표 확인 필요" strike-log/privacy/index.html` → 0건.
2. 페이지에서 `DRAFT` 배너 줄과 `<meta name="robots" content="noindex">` 삭제.
3. `tools/check_policies.py`의 `DRAFTS`에서 `strike-log/privacy/index.html` 제거(`DELETE_ANCHOR`의 `strike-log: delete-account`는 유지).
4. `index.html` Strike Log 카드: 배지를 `<span class="badge badge-live">In effect · 시행 중</span>`로 바꾸고 Plain Focus 카드 바로 아래로 이동(순서 PF → SL → PI → PC → BT). 카드 위 주석의 시행 중·초안 목록도 고친다.
5. `404.html`의 `/app-policies/strike-log/privacy/` 버튼 문구 끝 ` (Draft · 초안)` 삭제, Plain Focus 버튼 바로 아래로 이동.
6. 이 README 게시 상태 표·점검 항목(시행 중/초안 목록)·아래 "게시 전제 조건"에 운영 배포 확인 날짜를 적는다. `python3 tools/check_policies.py` → `ALL OK`.
7. 대표가 게시 → 서버 `PRIVACY_POLICY_REDIRECT=true`, Play Console 방침 URL `…/strike-log/privacy/`, 데이터 삭제 URL `…/strike-log/privacy/#delete-account` 등록, Data safety 점검.

## 새 앱 방침 추가 절차

1. `<앱-슬러그>/privacy/index.html` 생성: 기존 초안(예: `plain-cards`)을 복사해 공통 틀(상단 목록 링크, DRAFT 배너, `noindex`, 영·한 날짜 줄, sticky EN/KO 바, 하단 목록 링크)을 유지하고 본문만 앱 코드 근거로 쓴다. 근거가 없는 값은 `[대표 확인 필요: …]`. 삭제 앵커는 `id="delete-data"` / `id="delete-data-ko"`.
2. `tools/check_policies.py`: `APPS`에 슬러그·이름 추가(목록 순서), `DRAFTS`에 추가. 삭제 앵커가 `delete-data`가 아니면 `DELETE_ANCHOR`에도 추가.
3. `index.html`: `<li class="app-card" id="app-<슬러그>">` 카드를 `<span class="badge badge-soon">Draft · 초안</span>` 배지와 `card-links` 링크 2개(`<슬러그>/privacy/`, `<슬러그>/privacy/#delete-data`)로 추가하고, `meta description`에 앱 이름 추가. 모노그램 색은 `.mark-*`에 추가.
4. `404.html` `.action-list`에 `<a class="secondary" href="/app-policies/<슬러그>/privacy/"><앱 이름> Privacy Policy / 개인정보처리방침 (Draft · 초안)</a>`를 목록 카드와 같은 순서로 추가.
5. README 페이지 표·게시 상태 표에 행 추가.
6. `python3 tools/check_policies.py` → `ALL OK`. **2~4단계 중 하나라도 빠뜨리면 점검이 실패한다**(#264): `APPS`에 없는 방침 폴더, `APPS`에 있는데 카드·링크·404 버튼이 없는 앱, 초안 표시가 없는 404 버튼 모두 `FAILED`.

## 앱 약관 추가 절차 (#452, 다른 앱에 재사용)

1. `<슬러그>/terms/index.html` 생성: `today-budget/terms/index.html`을 복사해 공통 틀(상단 목록 링크, 영·한 날짜 줄, sticky EN/KO 바, 하단 목록 링크, OG `<meta>`)을 유지하고 본문은 앱 기능 근거로 쓴다. 게시 = 시행이므로 `DRAFT`·`noindex` 없이 쓴다. 두 섹션 모두 `../privacy/` 링크와 `mailto:` 문의를 넣는다.
2. 쓰지 않는 문구: 고의·중과실까지 면책하는 표현(약관규제법 제7조), 운영자 소재지 전속관할(제14조), 실제 없는 기능. 책임 제한에는 "고의·중대한 과실 및 법령상 제한할 수 없는 책임은 제외" 단서를 둔다. iOS 앱은 Apple 표준 EULA 병행 적용 조항을 둔다.
3. `tools/check_policies.py`: `TERMS`에 `<슬러그>/terms/index.html` 추가. 앱이 `APP_URL_SOURCES`에 없으면 추가.
4. `index.html` 해당 앱 카드 `card-links`에 `<a href="<슬러그>/terms/">Terms of Use / 이용약관</a>` 추가(404에는 넣지 않음).
5. 앱 코드: `AppInfo.termsUrl`(`…/app-policies/<슬러그>/terms/`)과 설정 화면 "이용약관" 행, ARB en/ko, URL 회귀 테스트.
6. 원문 `<앱>/docs/terms_of_use.md`를 게시본과 같게 둔다. README 페이지 표·게시 상태 표에 행 추가.
7. `python3 tools/check_policies.py --strict` → `ALL OK`. 3~5단계 중 하나라도 빠지면 실패한다.

## 앱별 기존 방침 URL (#32 조사, 2026-11-22)

| 앱 | 앱 안 링크 | 현재 쓰는 웹 URL | 비고 |
|---|---|---|---|
| Plain Focus | `AppInfo.privacyPolicyUrl` = `https://dev-hojung.github.io/app-policies/plain-focus/privacy/` | 위와 같음 | 이 저장소가 원본 |
| Plain Cards | `AppInfo.privacyPolicyUrl` 기본값 = `https://dev-hojung.github.io/app-policies/plain-cards/privacy/` (#339 하이픈 통일) | 위와 같음(초안, 200) | 앱 변경은 커밋·빌드 전까지 미반영 |
| Strike Log | `LegalUrls.privacyPolicy` = `https://dev-hojung.github.io/app-policies/strike-log/privacy/` (#132, `lib/core/constants/legal_urls.dart`), `LegalUrls.termsOfService` = `…/strike-log/terms/` (#454, `test/terms_of_service_page_test.dart`). 서버 `GET /privacy`도 `PRIVACY_POLICY_REDIRECT=true`일 때 같은 주소로 리다이렉트 | 옛 방침 `https://dev-hojung.github.io/strike_log_app/privacy` (`strike_log_app/docs/`, 시행일 2026-05-22) | 앱이 이미 이 저장소 주소를 씀 → 시행 전환 필요(#265). Play Console URL 교체·옛 방침 정리는 대표 작업 |
| Today Budget | `AppInfo.privacyPolicyUrl` 기본값 = `https://dev-hojung.github.io/app-policies/today-budget/privacy/`, `AppInfo.termsUrl` 기본값 = `…/today-budget/terms/` (#452, `test/app_info_test.dart`) | 이 저장소 `today-budget/privacy/`·`terms/`(시행 중, 게시 대기) | 게시 전에는 앱 링크가 404. 앱 변경은 커밋·빌드 전까지 미반영 |
| Calm Pour Sort | `AppInfo.privacyPolicyUrl` 기본값 = `https://dev-hojung.github.io/app-policies/calm-pour-sort/privacy/` (#413 하이픈 수정, `test/app_info_test.dart`) | 이 저장소 `calm-pour-sort/privacy/`(시행 중) | 앱 변경은 커밋·빌드 전까지 미반영. `app_scope.dart`에는 #411 변경도 섞여 있으니 커밋 때 주의 |
| Bounce Tower | `lib/main.dart` `policyUrls` = `…/app-policies/bounce-tower/privacy/`, `…/bounce-tower/terms/` (#454, 계정 창 "Privacy policy · Terms of use" → 네이티브 `openPolicy` 허용 목록, `test/policy_links_test.dart`) | App Store 방침·지원 URL은 아직 옛 주소 `https://dev-hojung.github.io/bounce_tower/privacy` (`store/appstore.md`) | 앱 변경은 빌드·제출 전까지 미반영. App Store URL 통일은 다음 버전 제출 때 대표 결정 |

## 게시 전제 조건 (Strike Log)

Strike Log 방침은 아래 서버 변경(`strike_log_api`)이 **운영 서버에 배포된 뒤에** 게시한다. 배포 전에 게시하면 방침과 실제 동작이 다르다.

- 코드 확인(#265, 2026-12-09, 읽기 전용 git): 세 변경의 커밋(`15cac2c` #123, `afc65e4` #170, `3706f73` #246)이 모두 `origin/main`(HEAD `5ea2157`)에 들어 있다. Railway가 `main`을 자동 배포하는지와 실제 운영 반영 여부는 대표가 Railway 배포 기록으로 확인한다(미확인).

| 방침 문구 | 근거 코드 |
|---|---|
| 인증 기록은 생성 후 24시간 안에 자동 삭제 | `src/email/email.service.ts` `purgeOldAuthRecords()` (매시간, 보관 1시간) |
| 회원 탈퇴 시 해당 이메일의 인증 기록 삭제 | `src/users/users.service.ts` `deleteMe()` |
| Discord 문의 사본의 계정 이메일은 일부 가림 | `src/inquiries/inquiries.service.ts` `maskEmail()` |

## 운영 절차: 삭제 요청 메일을 받았을 때 (Strike Log)

1. 보낸 주소가 가입 이메일인지 확인한다.
2. 운영 DB에서 해당 계정을 탈퇴 처리한다(`deleteMe`와 같은 범위). `email_auth`도 함께 지워진다.
3. Discord 운영 채널에서 해당 사용자 ID가 들어간 문의·오류 알림 메시지를 삭제한다.
4. 방침에 적은 처리 기한 안에 완료 회신을 보낸다.
5. 정기 작업: Discord 문의 사본은 처리 완료 후 방침에 적은 보관 기간이 지나면 삭제한다.
