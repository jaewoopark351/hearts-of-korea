# 산둥 자유 공화국의 호출과 실행 구조

기준일: **2026-11-19 (Asia/Seoul)**. `feat/korean-focus-expansion-ai`, HEAD `0c19f58fa7a9ff898196dcdbe46edfd0ad5fdbbc`의 **미커밋 변경을 포함한 현재 checkout**을 읽어 작성했다. 이 문서의 Mermaid는 현행 소스 설명이며 이번에 효과·UI·저장·게임 검사를 실행했다는 뜻이 아니다.

[구조 문서 안내](README.md) · [프로젝트 README](../../README.md) · [물리 출처와 수명주기](load-and-lifecycle.md)

출범 영토·지도자·종속 지위는 [19절](../HOK_KOREAN_DEMOCRATIC_SUPPORT_INTELLIGENCE_PLAN.md#19-shandong-warlord-integration-implementation)의 SND 기본 편입, [21절](../HOK_KOREAN_DEMOCRATIC_SUPPORT_INTELLIGENCE_PLAN.md#21-shandong-weng-wenhao-leader-implementation)의 전용 웡원하오와 [22절의 자치령 전환](../HOK_KOREAN_DEMOCRATIC_SUPPORT_INTELLIGENCE_PLAN.md#22-shandong-dominion-implementation)을 따른다. 최신 중점 진입 조건과 기간은 [23절의 CHI 50%·기본 70일](../HOK_KOREAN_DEMOCRATIC_SUPPORT_INTELLIGENCE_PLAN.md#23-shandong-focus-chi-support-and-duration)을 적용한 소스다. 자치령·Together for Victory 변경과 이번 CHI 조건·기간 변경은 **소스 반영 / 런타임 미실행** 상태다. 실제 조건 UI·70일 진행·효과·저장은 이번에 확인하지 않았다. 이전 피감독국의 효과·UI·저장, cost 5·35일 설정과 21절 지도자 검증은 당시 소스의 이력이며 최신 변경의 검증으로 옮기지 않는다. 전면 편입 이전의 구현·초기 문서화·중간 소스도 각각의 이력으로 남는다.

<a id="d15-formation-calls"></a>

## D15. 중점 호출과 공유 참조

실선은 호출·참조이고 시간 순서 전체를 뜻하지 않는다. 중점의 가용 조건과 helper의 진입 guard는 별도 블록이다.

```mermaid
---
config:
  theme: dark
---
flowchart TB
    Focus["korea.txt<br/>KOR_overthrow_the_chinese_dictators<br/>기본 70일 · cost 10"]
    Available["중점 available / 취소 조건<br/>민주·독립 한국, 중국 대표국 상태<br/>TfV·기존 KCH 부재·안전한 거점<br/>CHI 존재·민주 지지도 50% 이상"]
    Form["KOR scope의 hidden_effect<br/>HOK_KOR_form_chinese_democratic_government"]
    CanForm["공유 진입 guard<br/>HOK_KOR_chinese_government_can_form"]
    CHIDemocracy["HOK_KOR_chinese_government_has_chi_democracy<br/>고정 CHI 존재·민주 지지도 50% 이상"]
    Bootstrap["HOK_KOR_chinese_government_can_bootstrap_state"]
    Transfer["HOK_KOR_chinese_government_can_transfer_state"]
    Mainland["HOK_KOR_chinese_government_is_mainland"]
    Donor["HOK_KOR_chinese_government_is_donor"]
    Targets["HOK_KOR_is_chinese_democratic_support_target<br/>기존 정식 중국 대상 집합"]
    Cores["HOK_KOR_chinese_government_grant_mainland_cores"]
    Decision["KOR_New_China_Government<br/>별도 visible / available / complete_effect"]
    Goals["completion_reward의 별도 전쟁명분 지급"]

    Focus -->|조건 조회| Available
    Available -->|안전한 거점 조회| Bootstrap
    Available -->|CHI 조건 조회| CHIDemocracy
    Focus -->|완료 시 호출| Form
    Form --> CanForm
    CanForm --> Bootstrap
    CanForm -->|생성 직전 재검사| CHIDemocracy
    Bootstrap --> Transfer
    Transfer --> Mainland
    Transfer -->|소유국·통제국 검사| Donor
    Donor --> Targets
    Form -->|핵심주 부여| Cores
    Cores --> Mainland
    Focus -->|해금 안내와 완료 이력| Decision
    Decision -->|인정 완료 시 재사용| Cores
    Focus --> Goals
    Goals -->|대상 조회| Targets
```

직접 호출은 [한국 중점](../../common/national_focus/korea.txt)의 `completion_reward.hidden_effect`에 있다. 효과 본문과 핵심주·선택 helper는 [정부 효과 파일](../../common/scripted_effects/HOK_KOR_chinese_government_effects.txt), 진입·지역·보호·거점 조건은 [정부 공유 trigger](../../common/scripted_triggers/HOK_KOR_chinese_government_state_triggers.txt), 정식 중국 대상 집합은 [지원 대상 trigger](../../common/scripted_triggers/HOK_KOR_chinese_democratic_support_triggers.txt)에서 정의한다.

중점과 helper의 DLC 조건은 현재 **Together for Victory(TfV)**다. 기존 표시 키 `HOK_KOR_chinese_government_mtg_tt`는 ID를 보존하고 값만 TfV 안내로 바꿨으므로 키 이름을 현재 MtG 요구로 읽지 않는다. 중점의 가용 조건에는 한국의 정치·독립과 `WTT_current_china_leader` 상태가 더 있다. helper의 `can_form`만을 중점의 모든 조건으로 읽으면 안 된다. 중점 완료의 전쟁명분 지급은 형성 helper 바깥에 있으며, 자동 선전포고 명령을 추가하지 않는다.

중점 `available`과 형성 `can_form`은 같은 `HOK_KOR_chinese_government_has_chi_democracy`를 조회한다. 이 조건은 **고정 CHI가 존재하고 민주주의 지지도가 50% 이상**인지를 검사한다. 다른 중국국의 지지도를 합산하거나 `WTT_current_china_leader`의 지지도로 대체하지 않는다. 기존 대표국의 존재·비민주정부 조건은 별도다. 대표국이 CHI이고 민주정부로 전환하면 그 기존 조건 때문에 차단되며, CHI 지지도 조건만 통과했다고 전체 가용 조건이 충족되는 것은 아니다.

기본 기간은 `cost = 10`의 **70일**이다. 기존 `cancel_if_invalid = yes`·`continue_if_invalid = no`를 유지하므로 진행 중 CHI가 사라지거나 지지도가 50% 미만이 되면 취소 대상이다. 실제 취소 시점·조건 UI·기간 진행은 미확인이다. 생성 helper도 효과 시작 전에 같은 CHI 조건을 재검사하며, 실패하면 영토·전력 snapshot과 생성 본문을 실행하지 않는다. helper 밖의 기존 전쟁명분 루프까지 이 guard가 감싸는 것은 아니다. 각 donor의 영토·전력 비율 계산에는 새 50% 문턱을 적용하지 않는다.

[인정 결정](../../common/decisions/KOR_decision.txt)의 `KOR_New_China_Government`는 같은 형성 helper를 다시 호출하지 않는다. 완료 중점으로 보이게 되지만 별도 가용 조건이 남고, 완료 효과는 기존 CHI 한정 합병·cosmetic tag 변경과 공유 핵심주 부여다. 이 연결은 모든 중국 세력이 즉시 합병된다는 뜻이 아니다.

<a id="d16-formation-scopes"></a>

## D16. 한국·참여국·실제 생성국의 순서

`KCH`는 `original_tag`이며 실제 생성국의 고정 태그를 약속하지 않는다. 생성 child가 저장한 `HOK_KOR_chinese_democratic_government` global event target을 이용해 이후 효과에서 같은 생성국을 가리킨다.

```mermaid
---
config:
  theme: dark
---
sequenceDiagram
    participant KOR as 한국 / 진입 scope
    participant Donors as 적격 중국 원국들
    participant New as 실제 생성국 / original_tag KCH

    KOR->>KOR: can_form 확인, sponsor event target 저장
    KOR->>Donors: 이관 전 p·영토 예산·후보를 기록
    KOR->>KOR: 기본 영토와 연결 추가 영토 선택 완료
    KOR->>New: create_dynamic_country
    activate New
    New->>New: 생성국 global event target 저장
    New->>New: 민주정부 설정, 전용 Weng 이동·승격
    New->>New: 본토 핵심주, 안전한 첫 거점·수도
    deactivate New
    KOR->>New: 필요 시 기존 비행장 확보 또는 최소 기지 보충
    KOR->>Donors: 참여국이며 p 양수인 원국을 순회
    Donors->>New: transfer_units_fraction에 같은 p 입력
    KOR->>Donors: 전면 소멸 조건의 SND만 잔여 자산 처리
    KOR->>New: 나머지 선택 영토 이전, 마지막 주 포함
    KOR->>New: 한국 자치령 설정, 세력 편입 명령
    KOR->>KOR: 후보·선택·snapshot·변수·생성국 global target 정리
```

선택 helper는 **주 scope**에서 표식을 남기고 그 원소유국을 참여국으로 표시하며 원국의 영토 예산을 차감한다. sponsor event target은 한국의 진행 변수로 돌아가는 참조다. 국가별 비율·예산과 후보 선택을 실제 소유권 이관보다 먼저 계산하므로, 먼저 넘긴 주 때문에 뒤의 계산 기준이 바뀌지 않는다. 최종 이전과 SND 소멸 guard에서는 현재의 이전 가능성을 다시 검사한다.

첫 거점과 먼저 확보할 기존 비행장은 원국이 전력 이관 전에 마지막 주를 잃지 않도록 bootstrap 조건을 적용한다. 공군 귀순이 필요한 참여국이 있을 때 생성국의 기지를 먼저 확보한다. 최소 기지 보충은 기존 선택 영토의 비행장으로 해결되지 않을 때의 분기다.

`transfer_units_fraction`에는 육군·해군·공군·비축에 같은 p를 입력하고 지휘관을 원국에 두는 조건을 사용한다. **비율 입력과 실제 단위 수의 정확한 비례는 별개**다. 엔진의 단위 배분, 국가 소멸과 지휘관 기록에 관한 관측·한계는 [전면 편입 incident](../incidents/2026-11-19-shandong-full-integration.md)를 따른다.

<a id="d17-gates-and-branches"></a>

## D17. 진입·영토 선택·잔여 자산 분기

아래의 적격은 공유 trigger의 본토 집합·소유/통제·완전 통제·한국/일본 측 보호 조건을 포함한다. 주 번호를 별도 복제하지 않으며 정확한 대상 목록은 [유지 지리 자료](../data/HOK_KOREAN_CHINESE_GOVERNMENT_STATE_GROUPS.json)와 소스 trigger를 따른다.

```mermaid
---
config:
  theme: dark
---
flowchart TB
    Gate{"TfV, 기존 KCH 부재<br/>CHI 존재·민주 지지도 50% 이상<br/>안전한 기본 거점 가능?"}
    Stop["helper 본문 미실행"]
    Snapshot["적격 원국별 이관 전 기록<br/>p = 민주 지지도, 0~90%로 제한<br/>적격 주 수 × p 예산"]
    Seeds["기존 적격 기본 거점 선택"]
    SND{"SND 소유의 미선택 적격 후보가 있는가?"}
    Full["해당 SND 후보 모두 기본 선택<br/>지지도 수량 제한 없음<br/>적격 정복지·고립지도 포함"]
    Fallback["기존 기본 거점 경로 유지<br/>SND 부재가 보호 우회를 만들지 않음"]
    Other["다른 원국의 추가 후보<br/>선택 영토와 육지 인접 + 예산 1 이상<br/>선택할 때 원소유국 예산 차감"]
    Create["생성국·안전 거점·필요한 비행장 준비"]
    Share{"참여국마다 p가 양수인가?"}
    Defect["동일 p의 전력·비축 귀순 명령"]
    Skip["p=0 이관 명령 생략"]
    AllDonors["모든 참여국의 이관 순회 종료"]
    Drain{"참여 SND에 남은 소유 주가 있고<br/>그 전부가 선택됨 + 현재 이전 가능?"}
    Clear["SND 미귀순 장비·연료 0 처리<br/>잔여 수송선도 별도 제거"]
    Retain["잔여 처리하지 않음<br/>보호 주가 남은 SND·다른 원국 보존"]
    Finish["나머지 선택 영토 이전<br/>자치령·세력·임시 자료 정리"]

    Gate -->|아니오| Stop
    Gate -->|예| Snapshot --> Seeds --> SND
    SND -->|예| Full --> Other
    SND -->|아니오| Fallback --> Other
    Other --> Create --> Share
    Share -->|예| Defect --> AllDonors
    Share -->|아니오| Skip --> AllDonors
    AllDonors --> Drain
    Drain -->|예| Clear --> Finish
    Drain -->|아니오| Retain --> Finish
```

SND의 기본 선택도 적격 필터를 통과한 **실제 소유 주**에 한정한다. SND 핵심주라는 이유만으로 타국 소유 영토를 모두 가져오지 않는다. 고립된 적격 SND 영토는 기본 선택이며 다른 원국의 연결 확장 출발점이 될 수 있다. SND가 없더라도 기존 안전 거점이 있으면 출범할 수 있고, 그 거점마저 부적격이면 차단된다. 타국 연결 선택의 반복은 새 선택이 없거나 소스의 반복 상한에 도달하면 끝난다.

잔여 처리는 **귀순 뒤·마지막 영토 이전 앞**에 있다. `set_equipment_fraction = 0`, `set_fuel = 0` 뒤 공식 수송선 getter를 임시 변수에 받아 음수 장비 지급으로 제거한다. 이는 소멸할 SND의 미귀순분 추가 승계를 막는 처리이며 모든 참여국의 잔여 전력을 일괄 삭제하는 규칙이 아니다. 보호·제외 영토가 남아 SND가 존속할 때는 해당 guard를 통과하지 않는다.

<a id="d18-weng-lifecycle"></a>

## D18. 전용 웡원하오의 초기화·이동·표시

```mermaid
---
config:
  theme: dark
---
flowchart TB
    Vanilla["설치 원본 · 외부 참조<br/>CHI Weng의 이름 키 / 대형 GFX<br/>예전 socialism 지도자 역할"]
    Definition["common/characters/HOK_KCH_characters.txt<br/>별도 ID HOK_KCH_weng_wenhao"]
    History["history/countries/KCH - Korean China.txt<br/>새 게임에 전용 인물 recruit_character"]
    Registered["초기화된 전용 인물과 현재 소속"]
    Child["출범 효과의 실제 생성국 child<br/>민주정부 설정 뒤"]
    Lookup["every_possible_country<br/>has_character로 실제 소속 조회"]
    Move["전용 character scope<br/>set_nationality = PREV.PREV<br/>실제 생성국으로 이동"]
    Promote["생성국 scope<br/>promote_character, ideology = socialism"]
    Display["기존 이름 키 CHI_weng_wenhao<br/>기존 GFX_portrait_chi_weng_wenhao 사용"]
    Original["원본 CHI_weng_wenhao는 별도 유지<br/>CHI 소속·모집·DLC별 역할 보존"]

    Vanilla -.->|참고·재사용| Definition
    Definition --> History --> Registered
    Registered --> Lookup
    Child --> Lookup --> Move --> Promote --> Display
    Vanilla -.->|설치본 이름·GFX 해석| Display
    Vanilla -.->|원본 인물의 별도 경로| Original
```

핵심 정의와 진입부는 [캐릭터 정의](../../common/characters/HOK_KCH_characters.txt), [KCH 국가 이력](../../history/countries/KCH%20-%20Korean%20China.txt), [형성 조정 효과](../../common/scripted_effects/HOK_KOR_chinese_government_effects__003_HOK_KOR_form_chinese_democratic_government.txt)다. 2026-12-03 책임 분리 후 출범 시 인물 이동·승격은 [지도자 초기화 효과](../../common/scripted_effects/HOK_KOR_refactor_chinese_government_initialize_leadership.txt)에 있다. 캐릭터 scope에서 `PREV`는 조회된 소속국, `PREV.PREV`는 실제 생성국을 가리키는 이 코드의 중첩이다. 이를 모든 iterator의 보편 규칙으로 확대하지 않는다. runtime에서 다시 모집하는 대신 새 게임 이력의 모집과 출범 시 이동·승격을 분리한다. 편집 전에는 [편집 원본 안내](../HOK_RUNTIME_SOURCE_LAYOUT.md)를 읽는다.

`socialism`은 설치본의 민주주의 하위 이념이다. 전용 인물은 원본 이름 키·대형 초상화와 예전 지도자 만료일을 재사용하고 명시적 특성·고문·군사 역할을 복제하지 않는다. 설치 원본의 이름·GFX·역할 경로와 외부 번역 검토 근거는 [웡원하오 incident](../incidents/2026-11-19-shandong-weng-wenhao.md)에 유지한다. 이 문서화에서 본체·번역·이미지를 수정하거나 이름/GFX 등록을 다시 실행하지 않았다.

원본 `CHI_weng_wenhao`는 이동·삭제·은퇴시키지 않는다. NCNS 사용 시의 고문 역할과 미사용 시의 예전 민주주의 지도자 역할을 보존하며, 후자는 항상 현재 중국 집권자라는 뜻이 아니다. 양국의 같은 인물 병존은 승인된 계약이다. 이미 출범한 저장의 자동 교체나 새 history 인물이 없는 구 저장의 소급 모집은 추가하지 않았다.

<a id="scope-and-maintenance"></a>

## 문서화 범위와 유지 조건

| 후보·접점 | 이번 처리와 근거 |
|---|---|
| CHI 민주 지지도·중점 기본 기간 | **문서 수정** — [23절](../HOK_KOREAN_DEMOCRATIC_SUPPORT_INTELLIGENCE_PLAN.md#23-shandong-focus-chi-support-and-duration)의 CHI 존재·50% 이상 공유 조건과 기본 70일을 D15·D17 및 본문에 반영. 실제 조건 UI·기간 진행·취소·효과·저장은 **미검증** |
| 한국 종속 지위·DLC 조건·효과 안내 | **문서 수정** — [22절](../HOK_KOREAN_DEMOCRATIC_SUPPORT_INTELLIGENCE_PLAN.md#22-shandong-dominion-implementation)의 자치령·TfV 소스를 D15–D17과 본문에 반영. 이번 자치령의 실행·UI·저장은 **미검증** |
| D16 생성·이전 순서 | **의도적 유지** — 새 CHI 조건은 기존 can_form 진입 검사에 연결되며 그 뒤의 효과 순서를 바꾸지 않으므로 Mermaid 원본 유지 |
| D18 전용 지도자 수명주기 | **의도적 유지** — 자치령 전환은 전용 인물의 초기화·이동·승격·표시 연결을 바꾸지 않으므로 Mermaid 원본 유지 |
| 중점·인정 결정·공유 trigger/effect·세 지도자 파일 | **의도적 유지** — 자치령·TfV·CHI 문턱·기본 기간 변경 외의 호출·분기·scope를 유지. 이번 문서 작업은 게임 코드를 수정하지 않음 |
| 본토·보호·기본 거점·SND 전면 선택 | **의도적 유지** — [19절](../HOK_KOREAN_DEMOCRATIC_SUPPORT_INTELLIGENCE_PLAN.md#19-shandong-warlord-integration-implementation)의 계약과 공유 trigger를 사용. 주/프로빈스 새 대응표·지도 변경은 **제외** |
| 이름 키·GFX·원본 CHI·활성 번역의 관련 경로 | **의도적 유지** — [21절](../HOK_KOREAN_DEMOCRATIC_SUPPORT_INTELLIGENCE_PLAN.md#21-shandong-weng-wenhao-leader-implementation)과 지도자 incident의 재사용 근거를 연결. 새 현지화·자산·중국 콘텐츠 변경은 **제외** |
| 실제 효과·한국어 UI·새 저장 왕복 | 과거 피감독국에서 수행된 범위는 [전면 편입 기록](../incidents/2026-11-19-shandong-full-integration.md)과 [지도자 기록](../incidents/2026-11-19-shandong-weng-wenhao.md)에서 따로 확인. 이번 자치령의 결과로 재사용하지 않음 |
| 구 저장 초기화·장기 선거/만료·다른 활성 모드 조합·멀티플레이 | **미확인 또는 범위 제외** — 해당 incident의 한계를 유지. 현재 live 선택과 기록된 검증 구성의 차이는 [D13](load-and-lifecycle.md#d13-physical-sources)을 따름 |

중점의 가용/취소·완료 보상, 중국 대상 집합, 보호·거점 trigger, 영토/전력 처리 순서가 바뀌면 D15–D17을 함께 갱신한다. 전용 인물 ID·history 모집·소속 이동·승격·이름/GFX·원본 CHI 역할이 바뀌면 D16·D18과 21절을 대조한다. 변경 시에는 [변경 영향 절차](../HOK_CHANGE_COVERAGE_REVIEW.md), 표시 경로에는 [현지화 스킬](../../.agents/skills/hok-localisation-review/SKILL.md), 지리 조건에는 [주 참조 스킬](../../.agents/skills/hok-state-reference-review/SKILL.md)을 먼저 적용한다.

이 문서의 확인은 소스·유지 기록의 읽기 대조에 한정한다. Mermaid 렌더링·새 게임·강제 효과·정상 중점 진행·새 저장·기존 캠페인·장기·DLC 추가 조합·멀티플레이를 이번 작업에서 실행했다고 주장하지 않는다.
