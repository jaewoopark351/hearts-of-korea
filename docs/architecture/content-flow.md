# HOK 콘텐츠의 호출·참조와 중점 진행

작성·소스 확인: **2026-11-19 (Asia/Seoul)**. 기준은 `feat/korean-focus-expansion-ai`, HEAD `0c19f58fa7a9ff898196dcdbe46edfd0ad5fdbbc` 위의 **현재 미커밋 작업 트리**다. 아래 그림은 선택한 소스의 연결을 설명하며, 새 런타임·UI·정상 진행·저장 검증 결과를 추가하지 않는다.

**2026-12-03 호출 후속:** D05에 책임별 처리 helper를 반영했다. 기존 ID·분기·효과 순서는 유지하며 등록부와 처리를 나눈 것이다. 현재 정의 위치는 [편집 원본 안내](../HOK_RUNTIME_SOURCE_LAYOUT.md)와 [소스 이관 인덱스](../data/HOK_RUNTIME_SOURCE_INDEX.json)에서 찾는다. 나머지 중점 선행·배타·배치 관계 도표는 그 관계가 바뀌지 않아 유지한다. 실행 확인 범위는 [구현 기록](../incidents/2026-12-03-project-refactoring.md)을 따른다.

**2026-12-05 병무청 후속:** `c67b3f58ce03fd8a2b40b6a279efdb9fa568f71c` 위의 미커밋 구현을 읽어 [D20](#d20-mma-callup-sequence)에 중점 완료→90일 예약→추가 소집 선택→다음 회차·영구 종료의 연결을 추가했다. D05의 중국·시민사회 대표 경로와 D06·D07의 선행·배치 관계는 유지한다. 이 후속은 소스 구조 설명이며, 이번 문서 작업에서 게임·정상 90일 진행·저장 검증을 실행하지 않았다.

[아키텍처 목차](README.md) · [프로젝트 README](../../README.md) · [도메인과 scope](domain-model.md) · [유지·갱신 안내](maintenance.md)

<a id="d05-call-and-reference"></a>

## D05 — 진입점에서 조건·효과·데이터로

실선은 표시한 구문의 호출 또는 상태 변경 연결, 점선은 조건 조회다. 모든 콘텐츠가 공용 helper를 거치는 것은 아니다. 사건 선택지와 결정 보상은 효과를 직접 실행할 수도 있다. 이 그림은 서로 다른 대표 경로를 한곳에 놓은 것으로, 한 번의 출범에서 모두 실행된다는 뜻이 아니다.

```mermaid
---
config:
  theme: dark
---
flowchart TB
    F[Focus<br/>KOR_overthrow_the_chinese_dictators]
    D[Decision<br/>KOR_New_China_Government]
    S[Decision<br/>HOK_KOR_support_democracy_in_china]
    E[Event option<br/>kor_events.62 수락]
    O[on_action<br/>on_monthly_KOR]

    Form[scripted effect<br/>HOK_KOR_form_chinese_democratic_government]
    Core[scripted effect<br/>HOK_KOR_chinese_government_grant_mainland_cores]
    Gate[scripted triggers<br/>can_form / can_transfer_state]
    Targets[scripted trigger<br/>HOK_KOR_is_chinese_democratic_support_target]
    Civic[scripted effect<br/>HOK_KOR_monthly_civic_update]
    Transfer["영토 이전 처리 helper"]
    SupportApply["지원 결정 적용 helper<br/>기존 hidden_effect 안에서 호출"]
    Recognize["중국 인정 결정 적용 helper"]
    EventApply["kor_events.62 수락 처리 helper"]
    Drift["시민사회 월간 정책 변화 helper"]
    Sync["HOK_KOR_sync_civic_state<br/>저장 상태의 보정 투영"]
    Data[(Country / State / Character 데이터)]
    Idea[기간제 idea<br/>KOR_democrat_sponsored_by_korea]

    F -->|completion_reward| Form
    Form -. limit와 후보 재확인 .-> Gate
    Gate -. 적격 관계 조회 .-> Data
    Form -->|create_dynamic_country| Data
    Form --> Transfer -->|선택된 주의 transfer_state| Data
    Form --> Core
    D --> Recognize
    Recognize -->|KCH 문맥의 helper 호출| Core
    Recognize -->|CHI 한정 annex_country| Data
    Core -->|State scope의 add_core_of| Data
    S -. available와 지급 대상 필터 .-> Targets
    Targets -. 존재와 태그 조회 .-> Data
    S --> SupportApply -->|대상 필터 뒤 add_timed_idea| Idea
    Idea -->|대상국의 기간제 국민정신| Data
    E --> EventApply -->|transfer_state 등| Data
    O -->|KOR scope로 명시 호출| Civic
    Civic --> Drift -->|월간 변수 변화| Data
    Civic --> Sync -->|정책·영향·부패 보정| Data
```

| 그림의 경로 | 읽은 실제 정의 | 해석의 경계 |
|---|---|---|
| 중국 축출 중점 → 출범 helper | [한국 중점](../../common/national_focus/korea.txt)의 `KOR_overthrow_the_chinese_dictators`, [출범 조정 효과](../../common/scripted_effects/HOK_KOR_chinese_government_effects__003_HOK_KOR_form_chinese_democratic_government.txt), [영토 이전 처리](../../common/scripted_effects/HOK_KOR_refactor_chinese_government_transfer_selected_territory.txt) | `completion_reward` 안의 순서와 helper의 입력 scope를 확인한다. 툴팁만으로 효과 호출을 대신하지 않는다. |
| 중국 인정 결정 → 공용 핵심주 helper | [인정 결정 등록](../../common/decisions/KOR_decision__020_KOR_New_China_Government.txt), [인정 적용](../../common/scripted_effects/HOK_KOR_refactor_decision_KOR_New_China_Government_complete_effect_apply_2.txt), [핵심주 부여](../../common/scripted_effects/HOK_KOR_chinese_government_effects.txt) | 인정 결정은 CHI 한정 합병과 공용 핵심주 부여를 사용한다. 출범 helper 전체를 재호출하지 않는다. |
| 중국 지원 결정 → 필터·기간제 국민정신 | [지원 결정](../../common/decisions/HOK_KOR_democratic_support.txt), [16태그 필터](../../common/scripted_triggers/HOK_KOR_chinese_democratic_support_triggers.txt), [지원 적용](../../common/scripted_effects/HOK_KOR_refactor_decision_HOK_KOR_support_democracy_in_china_complete_effect_hidden_2.txt), [기존 국민정신](../../common/ideas/korea__001_country__023_KOR_democrat_sponsored_by_korea.txt) | 결정 효과는 당시 현존하는 적격 국가를 순회한다. 지원 이후 생긴 국가에 자동 소급 지급하는 반복 후크가 아니다. |
| 사건 선택지 → 적용 helper | [한국 사건](../../events/korea__064_kor_events_62.txt)의 `kor_events.62` 수락 선택지, [수락 처리](../../common/scripted_effects/HOK_KOR_refactor_event_kor_events_62_option_6_apply_1.txt) | 인도차이나 관련 별도 경로다. 산둥 출범이 이 사건을 호출한다는 선은 없다. |
| 월간 후크 → 명시적 KOR scope → civic helper | [시민사회 후크](../../common/on_actions/HOK_KOR_civic_on_actions.txt), [월간 조정](../../common/scripted_effects/HOK_KOR_civic_effects__018_HOK_KOR_monthly_civic_update.txt), [정책 변화](../../common/scripted_effects/HOK_KOR_refactor_civic_monthly_policy_drift.txt), [상태 투영](../../common/scripted_effects/HOK_KOR_civic_effects.txt) | 월간 호출의 대표 예다. 다른 후크의 ROOT·FROM이나 호출 주기를 여기에서 추론하지 않는다. |

코드상의 이름 참조와 파일 로드는 구분한다. 같은 helper 이름의 참조가 있다는 사실만으로 파일 발견·정의 등록·올바른 scope 실행·실제 표시가 모두 확인된 것은 아니다. 활성 번역의 동일 파일명 덮어쓰기와 바닐라 상속도 기능별 명세에서 따로 추적한다.

**2026-12-04 병기창의 별도 경로:** 「아시아 민주주의의 선봉」의 [보상 원본](../../src/runtime/common/national_focus/korea/147_focus_KOR_the_vanguard_of_asian_democracy/04_completion_reward.part)은 [진행 효과](../../common/scripted_effects/HOK_KOR_democratic_arsenal_effects.txt)의 `start → continue`를 호출한다. [배치 효과](../../common/scripted_effects/HOK_KOR_democratic_arsenal_allocation_effects.txt)·[배치 조건](../../common/scripted_triggers/HOK_KOR_democratic_arsenal_allocation_triggers.txt)이 국내6개를 배치한 뒤 [국내 사건](../../events/HOK_KOR_democratic_arsenal.txt) `.1`을 예약하고, 그 단일 버튼의 `confirm → continue`에서4개를 더 배치한 뒤 `.2` 세계 뉴스를 한 번 호출한다. 배치 불가분이 있을 때만 `.3` 숨은 사건이7일 뒤 `retry → continue`로 돌아간다. 위 D05의 기존 중국·시민사회 대표 경로 자체와 D06·D07의 선행·좌표는 바뀌지 않아 도표 원본·다크 미리보기는 의도적으로 유지했다. 이 별도 경로의 효과·표시·저장 증거와 지역 대장은 [병기창 구현 기록](../HOK_KOREAN_DEMOCRATIC_ARSENAL_PLAN.md#implementation-20261204)을 따른다.

<a id="d06-focus-prerequisite"></a>

## D06 — 선행·상호 배타 관계

아래 네 중점만의 부분 그래프다. 화살표는 자식 `prerequisite`의 직접 선행, 가로선은 양쪽에 선언된 `mutually_exclusive`다. `available`·`bypass`·취소·정치/세력 조건은 생략했으므로, 이 그래프만으로 지금 선택 가능하다고 판단하지 않는다.

```mermaid
---
config:
  theme: dark
---
flowchart TB
    A[만주 선제타격<br/>KOR_preemptive_strike_on_manchuria]
    B[유럽의 해방<br/>KOR_liberation_of_the_europe]
    C[아시아 연합 창설<br/>KOR_founding_of_the_asian_union]
    D[아시아 독립국가 초대<br/>KOR_invitation_to_independent_asian_countries]
    A -->|prerequisite| B
    A -->|prerequisite| C
    B ---|mutually_exclusive 양쪽 선언| C
    C -->|prerequisite| D
```

[한국 중점 소스](../../common/national_focus/korea.txt)의 유럽 해방·아시아 연합 블록은 모두 만주 선제타격을 직접 선행으로 선언하고 서로 배타다. 독립국가 초대는 아시아 연합 창설을 선행으로 선언한다. 만주 선제타격 자체의 더 앞선 조건과 다른 배타 상대는 이 부분 그래프 밖에 있다. 여러 `prerequisite` 블록의 조합이나 블록 안의 복수 후보를 추가로 그릴 때는 해당 문맥의 AND/OR 의미를 읽고 별도 표시해야 한다.

<a id="d07-focus-placement"></a>

## D07 — 같은 중점의 배치 기준 관계

이번에는 같은 네 노드에서 **배치 기준 참조만** 그린다. 선은 자식의 `relative_position_id`이고, 값은 소스의 상대 `x, y`다. Mermaid가 그린 상자 위치는 HOI4 좌표·아이콘 크기·실제 연결선을 재현한 것이 아니다.

```mermaid
---
config:
  theme: dark
---
flowchart TB
    A[만주 선제타격<br/>KOR_preemptive_strike_on_manchuria]
    B[유럽의 해방<br/>KOR_liberation_of_the_europe]
    C[아시아 연합 창설<br/>KOR_founding_of_the_asian_union]
    D[아시아 독립국가 초대<br/>KOR_invitation_to_independent_asian_countries]
    A -->|relative_position_id / x=-2 y=2| B
    A -->|relative_position_id / x=1 y=2| C
    C -->|relative_position_id / x=0 y=2| D
```

이 네 노드에서는 선행과 배치 기준의 일부 연결이 일치하지만, 두 필드는 독립된 계약이다. `relative_position_id`는 중점을 해금하지 않고, `prerequisite`는 상대 좌표를 정의하지 않는다. 조건부 `offset`, SHOW/HIDE, 부모의 이동과 전체 anchor 사슬을 적용해야 최종 위치를 논의할 수 있다.

| 자식 중점 | 현재 소스의 배치 기준 | 상대 좌표 |
|---|---|---|
| `KOR_liberation_of_the_europe` | `KOR_preemptive_strike_on_manchuria` | `(-2, 2)` |
| `KOR_founding_of_the_asian_union` | `KOR_preemptive_strike_on_manchuria` | `(1, 2)` |
| `KOR_invitation_to_independent_asian_countries` | `KOR_founding_of_the_asian_union` | `(0, 2)` |

위 값은 이번에 읽은 [현재 코드](../../common/national_focus/korea.txt)의 원시 상대값이다. 과거 좌표표의 다른 수치를 자동으로 현행 값으로 바꾸어 사용하지 않는다. 실제 중점을 추가·이동하기 전에는 [배치 계획](../HOK_KOREAN_FOCUS_LAYOUT_PLAN.md), [좌표 명세의 최신 범위와 이전 이력](../HOK_KOREAN_FOCUS_LAYOUT_COORDINATES.md), [압축 배치 사건 기록](../incidents/2026-09-21-korean-focus-compact.md)을 먼저 읽는다.

<a id="democratic-support-decision-cycle"></a>

## 실제 지원 결정의 조건·기간 주기

`HOK_KOR_support_democracy_in_china`는 다음의 **소스 규칙 주기**로 읽는다. 아래 이름은 엔진에 새로 정의한 상태값이 아니다. 이 결정에 없는 취소·환불·추가 대기 상태를 도입하지 않는다.

**완료 중점에 따른 노출 확인 → 현재 가용 조건 확인 → 선택 시 비용·효과 처리 → 결정 기간과 각 대상의 정신 기간 경과 → 현재 조건 재평가**

| 단계 | 실제 소스 규칙 |
|---|---|
| 노출 | 개별 결정의 `visible`은 `KOR_support_for_democracy_in_china` 완료를 요구한다. [범주](../../common/decisions/categories/HOK_KOR_democratic_support.txt)는 중국·일본 지원 중점 중 하나만 완료해도 보일 수 있으므로 범주와 개별 결정의 노출을 혼동하지 않는다. |
| 가용 | 민주정부·독립, 현존 적격 국가가 하나 이상, 현존 적격 국가 중 어느 곳에도 `KOR_democrat_sponsored_by_korea`가 없음을 검사한다. 일부 국가에만 이전 지원이 남아도 묶음 재지급을 막는다. |
| 선택·지급 | `cost = 25`와 `complete_effect`가 있고, 그 효과의 `every_country`가 당시 현존하는 16태그 필터 통과국에 `add_timed_idea`를 180일 지급한다. 이때 목록에 없던 나중 생성국은 다음 구입 때 다시 판정한다. |
| 기간 | `days_remove = 180`은 결정의 기간이고 `add_timed_idea ... days = 180`은 각 대상 정신의 기간이다. 서로 다른 타이머를 하나의 영구 표식으로 그리지 않는다. |
| 재평가 | `fire_only_once = no`, `days_re_enable = 0`이다. 기간 이후에도 현재 노출·가용·비용 조건을 만족해야 다시 선택할 수 있다. 이 정의에는 별도의 `remove_effect`·`cancel_effect`가 없다. |

근거는 [지원 결정](../../common/decisions/HOK_KOR_democratic_support.txt), [범주](../../common/decisions/categories/HOK_KOR_democratic_support.txt), [공용 대상 필터](../../common/scripted_triggers/HOK_KOR_chinese_democratic_support_triggers.txt)와 [기능 명세의 16태그 확장 범위](../HOK_KOREAN_DEMOCRATIC_SUPPORT_INTELLIGENCE_PLAN.md#14-2026-11-19-최신-중국-군벌-대상-16태그-확장)다. 이전 실행 결과와 이번 소스 구조 설명을 구분하며, 이 문서화에서 새 기간 진행이나 재구매 시험은 하지 않았다.

<a id="d20-mma-callup-sequence"></a>

## D20 — 병무청의 다섯 차례 추가 소집

화살표는 중점 완료 국가의 **country scope**에서 처리하는 호출·예약·선택과 종료를 나타낸다. `N`은 실제 다섯 개의 회차별 정의를 묶어 표시한 문서 표기이며, 스크립트 매개변수나 무제한 반복문이 아니다. 최초 사건은 중점 완료 90일 뒤, 2~5회는 앞 회차의 수락·보류를 처리한 90일 뒤 예약된다. 미응답 상태에서는 다음 회차를 예약하지 않는다.

```mermaid
---
config:
  theme: dark
---
flowchart TB
    Focus["국민 총동원령 완료<br/>381 completion_reward"]
    Grant["병무청 I → II 교체<br/>또는 II 직접 지급"]
    Begin["HOK_KOR_mma_callup_begin<br/>미시작·미종료일 때 한 번 초기화"]
    Queue["90일 예약<br/>숨은 HOK_KOR_MMA.11~15"]
    Dispatch{"현재 회차·예약·자격<br/>중복 방지 조건 통과?"}
    Popup["표시 사건 HOK_KOR_MMA.1~5<br/>popup_N·awaiting_choice 기록"]
    Answer{"선택 시 can_answer_N<br/>현재 자격·미처리 재확인"}
    Accept["수락: 인력 +100,000<br/>수락수 +1·회차 처리 표식"]
    Defer["보류: 추가 인력 없음<br/>같은 회차 처리 표식"]
    Finish["finish_N<br/>미응답 해제·해결수 +1"]
    More{"처리한 회차"}
    Done["5회 완료: completed·ended<br/>병무청 II 상시 효과는 유지"]
    Invalid["무효·중복·늦은 통지<br/>지급·새 예약 없음"]
    Loss["파시즘 정부 상실 / II 제거<br/>후크·on_remove·recheck"]
    Stopped["영구 중단: ended·종료 이유<br/>대기·예약 표식 해제"]

    Focus --> Grant --> Begin -->|첫 회차| Queue
    Queue --> Dispatch
    Dispatch -->|통과| Popup --> Answer
    Dispatch -->|불통과| Invalid
    Answer -->|수락| Accept --> Finish
    Answer -->|보류| Defer --> Finish
    Answer -->|이미 처리·자격 없음| Invalid
    Finish --> More
    More -->|1~4회: 다음 회차 번호| Queue
    More -->|5회| Done
    Queue -. 현재 자격 상실 .-> Loss
    Popup -. 현재 자격 상실 .-> Loss
    Loss --> Stopped
```

| 경로·상태 | 실제 편집 원본·정의 | 소스에서 확인한 의미 |
|---|---|---|
| 중점 → II → 1회 시작 | [381 보상 조각](../../src/runtime/common/national_focus/korea/381_focus_HOK_KOR_nrsc_manpower_coordination/07_completion_reward.part) → [게임 출력](../../common/national_focus/korea.txt), [진행 효과](../../common/scripted_effects/HOK_KOR_mma_callup_effects.txt)의 `HOK_KOR_mma_callup_begin` | 기존 I→II·II 직접 지급 분기 뒤의 공통 지점에서 시작한다. `original_tag = KOR`, 미시작·미종료를 확인하며 시작·종료 이력을 다시 초기화하지 않는다. |
| 예약 → 숨은 도착 → 표시 | [사건 정의](../../events/HOK_KOR_mma_callup.txt)의 `.11`~`.15` → `dispatch_1`~`dispatch_5` → `.1`~`.5`, [공용 조건](../../common/scripted_triggers/HOK_KOR_mma_callup_triggers.txt)의 `can_dispatch_N`·`can_show_N` | `scheduled_N`, 현재 회차, `shown_N`, `popup_N`, 미응답·미처리를 구분한다. 소스는 표시 사건에 `timeout_days = 365000`을 명시한다. 실제 미응답·시간 경과 동작은 별도 실행 확인이 필요하다. |
| 선택 → 지급·소비 → 후속 | [진행 효과](../../common/scripted_effects/HOK_KOR_mma_callup_effects.txt)의 `accept_N`·`defer_N`·`finish_N`, [선택 가능 조건](../../common/scripted_triggers/HOK_KOR_mma_callup_triggers.txt)의 `can_answer_N` | 두 선택 모두 회차를 소비하며 수락만 100,000을 지급한다. 1~4회 처리 후 다음 회차를 90일 예약하고, 5회 처리 후 완료·종료를 기록한다. `resolved_N`을 다시 검사하여 같은 회차의 중복 지급을 막는 구조다. |
| 정부·정신 상실 → 영구 중단 | [정부 변경 후크](../../common/on_actions/HOK_KOR_mma_callup_on_actions.txt), [병무청 II 정의](../../common/ideas/HOK_KOR_fascist_mobilization__002_HOK_KOR_nrsc_manpower_administration_2.txt)의 `on_remove`, [진행 효과](../../common/scripted_effects/HOK_KOR_mma_callup_effects.txt)의 `recheck`·종료 처리 | 후크는 시작·미종료 국가만 진행 효과로 보낸다. 정부 상실·II 제거를 각 이유 표식으로 기록하고 대기·예약 표식을 해제한다. 이벤트 큐의 물리 삭제를 수행한다는 뜻은 아니며, 늦게 도착한 사건은 조건으로 무효화한다. 복귀 시 재시작 경로는 없다. |
| 오래된 표시 사건·무효 선택 | [사건 정의](../../events/HOK_KOR_mma_callup.txt)의 수락·보류 helper와 `HOK_KOR_MMA.cancelled`, [한글 표시](../../localisation/korean/HOK_KOR_mma_callup_l_korean.yml)의 조건 안내 | 열린 창의 선택지 목록은 상실 뒤에도 기존 A/B로 남는 것을 실제 확인했다. 어느 선택도 helper의 `recheck`와 현재 회차 guard를 통과해야 지급·예약한다. 무효 통지는 추가 지급·예약 없이 닫히며, 정적 툴팁에 이를 명시한다. 별도 `cancelled`는 최초 표시 조건의 대체 선택이며 이미 열린 창에 자동 추가된다고 보장하지 않는다. 중복 창을 닫았다는 사실만으로 유효한 다른 회차를 종료하지 않는다. |
| 표시 참조 | [동원 중점 조각](../../src/runtime/presentation/localisation/shared/HOK_KOR_fascist_mobilization/focus_text/001.part), [정신 조각](../../src/runtime/presentation/localisation/shared/HOK_KOR_fascist_mobilization/national_spirit_text/002.part), [새 사건·안내 한글](../../localisation/korean/HOK_KOR_mma_callup_l_korean.yml)·[본체 English 채널](../../localisation/english/HOK_KOR_mma_callup_l_english.yml) | 기존 표시 조각은 manifest로 두 본체 채널에 조립된다. 새 사건 파일은 개별 현지화 정의다. 본체 두 채널은 한국어 본문을 유지하고, 실제 영어는 별도 번역 저장소가 제공한다. 키 존재와 실제 UI 표시는 따로 검증한다. |

국가 소유의 표식·변수, 사건 예약과 기존 저장의 관계는 [수명주기 설명](load-and-lifecycle.md#mma-callup-lifecycle-20261205)을 따른다. 설계·검증 범위는 [병무청 후속안](../HOK_KOREAN_COMMUNIST_FASCIST_REWARD_PROSE_PLAN.md#military-manpower-agency-callup-plan)과 후속 구현 기록을 구분해 읽는다. 이 도표의 소스 확인은 실제 정부 변경 callback 호출, 90일 정상 진행, 다섯 사건·양 선택·미응답 UI나 저장 복원을 통과시킨 결과가 아니다.

**문서 그림 확인 — 2026-12-05:** 이 Markdown의 D20 원본을 기존 Mermaid 12.3.0·외부 Playwright 환경으로 다크 SVG/PNG 렌더하고 모든 상자·문구·분기선과 전체 영역을 시각 확인했다. 추출 입력 `D20.mmd`, 최종 `D20.dark.svg`·`D20.dark.png`, 해시·렌더 설정의 `rendered.json`, 소스·링크 대조의 `source-review.json`은 `C:/hoi/test/mma-callup-20261205-01/architecture/`에 있다. SVG 자체에도 다크 배경을 넣어 독립 파일로 열어도 밝아지지 않게 했다. 최초 SVG 후처리 오류본은 같은 폴더의 `attempt1-invalid-xml-postprocessing/`에 최종본과 구분해 보존했다. 편집 원본은 계속 이 Mermaid 블록이며 외부 `.mmd`는 렌더 입력 사본이다.

같은 도표를 다시 렌더할 때는 기존 외부 환경을 사용한다. 이 명령은 문서 그림만 외부 작업 폴더에 만들며 게임이나 런처를 실행하지 않는다.

```powershell
& 'C:/hoi/test/state-diagrams-render-20261119/venv/Scripts/python.exe' -B 'C:/hoi/test/mma-callup-20261205-01/architecture/render_D20.py'
```

<a id="content-flow-maintenance"></a>

## 갱신 조건과 확인 범위

공용 helper의 이름·호출부·scope가 바뀌면 D05를, 직접 선행·상호 배타가 바뀌면 D06을, `relative_position_id`·좌표·offset이 바뀌면 D07과 최신 배치 명세를 함께 갱신한다. 지원 결정의 노출·가용·비용·기간·지급 대상·재구매 규칙이 바뀌면 위 주기 설명도 함께 갱신한다. 플레이어 안내·지역 대상 변경을 하기 전에는 [변경 영향 검토 절차](../HOK_CHANGE_COVERAGE_REVIEW.md)와 관련 [현지화](../../.agents/skills/hok-localisation-review/SKILL.md)·[주 참조](../../.agents/skills/hok-state-reference-review/SKILL.md) 스킬을 먼저 읽는다.

병무청의 시작 호출·예약 시점·회차 조건·선택 처리·정부/정신 상실 종료가 바뀌면 D20과 [대응 수명주기](load-and-lifecycle.md#mma-callup-lifecycle-20261205)를 함께 대조한다. 기존 D05·D14 대표 관계가 그대로라면 전체 도표를 다시 쓰지 않고 변경한 새 경로만 갱신한다.

도면은 전체 중점 트리·모든 사건 체인·전역 후크의 전수 감사가 아니다. 실제 파일 로드, 효과 실행, 표시, 정상 진행, 새 저장 왕복과 기존 저장 호환은 해당 [기능 명세](../HOK_KOREAN_DEMOCRATIC_SUPPORT_INTELLIGENCE_PLAN.md)·사건 기록에서 따로 판정한다. 2026-11-19 최초 문서화는 새 검사·스크립트·렌더러·게임 실행을 포함하지 않았다. 2026-12-03의 D05 실제 렌더와 엔진 초기 로드 비교는 위 후속 구현 기록으로 구분한다.
