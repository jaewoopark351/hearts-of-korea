# 국가와 주의 소유·통제·핵심주·이전

[STATE 상세 목차](README.md) · [전체 구조 목차](../README.md) · [지도 관계 요약](../map-data.md) · [산둥 전체 흐름](../shandong-government.md)

기준일: **2026-11-19 (Asia/Seoul)**. 브랜치 `feat/korean-focus-expansion-ai`, HEAD `0c19f58fa7a9ff898196dcdbe46edfd0ad5fdbbc`와 **기존 미커밋 변경을 포함한 현재 소스**를 읽었다. 상태는 **현행 소스 설명 / 관계 개념도**다. 최초 작성 때에는 게임·효과·저장·검사 스크립트·Mermaid 렌더러를 실행하지 않았다.

산둥 출범의 최신 종속 지위와 DLC 조건은 [22절의 자치령 전환](../../HOK_KOREAN_DEMOCRATIC_SUPPORT_INTELLIGENCE_PLAN.md#22-shandong-dominion-implementation)을 따른다. 이번 자치령·Together for Victory 조건 변경은 **소스 반영 / 런타임 미실행** 상태다. 영토·핵심주·보호·donor별 지지도 계산·전력·지도자, 자동 전쟁을 추가하지 않는 규칙과 기존 세력 처리 순서는 유지하며, 아래 이전 실행과 21절 지도자 증거는 당시 피감독국 소스의 이력이다.

최신 중점 진입 조건과 기간은 [23절의 CHI 50%·기본 70일](../../HOK_KOREAN_DEMOCRATIC_SUPPORT_INTELLIGENCE_PLAN.md#23-shandong-focus-chi-support-and-duration)을 따른다. 고정 CHI의 존재·민주주의 지지도 50% 이상을 중점 가용과 형성 guard에서 함께 검사하고 기본 기간을 70일로 바꾼 소스이며, 실제 조건 UI·기간 진행·취소·효과·저장은 미확인이다. 과거 cost 5·35일 설정과 당시 실행 관측은 최신 변경의 검증으로 사용하지 않는다.

**이미지 후속:** PNG 미리보기를 누르면 SVG를 연다. 편집 원본은 아래 접힌 Mermaid 블록이며 SVG·PNG는 이 Markdown에서 생성하는 파생물이다. 최초 작성과 구분한 이번 이미지 생성·시각 확인은 [State 목차](README.md#image-render-followup)에 기록했다.

이 문서는 국가가 주가 되는 변환을 설명하지 않는다. 국가와 주는 별개의 참조 대상이며, 국가 생성 뒤 기존 주의 소유·통제 관계를 바꿀 수 있다. 프로빈스 소속·실제 경계·전략 지역은 다른 STATE 상세 문서와 [지도 요약](../map-data.md)의 범위다.

<a id="s07-country-state-relations"></a>

## S07. 국가·주·프로빈스의 서로 다른 관계

선은 관계이며 상속·효과 호출·파일 실행 순서가 아니다. 속성은 읽기 위한 개념 표기이고 실제 저장 스키마나 새로운 스크립트 필드가 아니다. `0..1`은 한 시점의 단일 국가 참조를 표현하며 모든 지도 데이터의 유효성·국가 존재를 검증한 cardinality 보증은 아니다.

여기서 Province는 주의 `provinces` 목록에 포함된 프로빈스 부분집합이다. 해상 프로빈스까지 포함한 전체 지도 프로빈스가 반드시 State에 속한다고 일반화하지 않는다.

[![S07 · 국가·주·프로빈스의 서로 다른 관계](images/S07.dark.png)](images/S07.dark.svg)

<details>
<summary>Mermaid 편집 원본</summary>

```mermaid
---
config:
  theme: dark
---
classDiagram
    class Country {
        tag
        runtime_existence
    }
    class State {
        state_id
        owner_reference
        state_controller_reference
        core_relations
        claim_relations
    }
    class Province {
        province_id
        province_controller_reference
    }
    class StateHistory {
        initial_and_dated_history
    }
    class RuntimeEffect {
        explicit_state_or_control_effect
    }

    Country "0..1" <-- "0..*" State : owner
    Country "0..1" <-- "0..*" State : state controller
    Country "0..*" -- "0..*" State : core
    Country "0..*" -- "0..*" State : claim
    State "1" -- "1..*" Province : provinces membership
    Country "0..1" <-- "0..*" Province : province control
    StateHistory ..> State : starting date initialization
    RuntimeEffect ..> State : changes specified relations
```

</details>

한 국가가 소유하는 주와 통제하는 주의 집합은 다를 수 있다. 하나의 주에는 여러 국가의 핵심주·영유권 관계가 있을 수 있으며 **핵심주나 영유권 추가는 소유권 이전과 별개**다. 주의 대표 통제국과 개별 프로빈스 통제도 구분한다. 한 주의 프로빈스가 여러 통제국으로 나뉘면 주 단위의 `controller` 조회 하나만으로 완전 통제를 결론 내릴 수 없다.

[주 이력 디렉터리](../../../history/states/)의 `state` 정의는 주 ID·프로빈스 목록과 시작/날짜별 `history`를 담는다. 그 이력의 `owner = TAG`, `controller = TAG`와 런타임의 `owner = { ... }`, `controller = { ... }` scope 이동은 문맥이 다르다. 전자는 초기화 명령을 읽는 곳이고, 후자는 그 시점의 소유국·통제국 조건/효과를 읽는 곳이다. 국가 이력의 수도·정치·인물 모집도 주 소유권 명령과 혼동하지 않는다.

`owner`만 적힌 이력에서 생략된 `controller`가 어떻게 초기화되는지는 이 도표로 단정하지 않는다. `transfer_state`의 명시적 소유·통제 설정 계약을 모든 history 기본값에 복사해 해석해서도 안 된다. 새 게임 이력과 기존 저장 복원의 구분은 [수명주기 D14](../load-and-lifecycle.md#d14-lifecycle)를 따른다.

<a id="command-contracts"></a>

## 명령·조회 계약

정식 scope·역할은 읽기 전용 설치본 `C:/Program Files (x86)/Steam/steamapps/common/Hearts of Iron IV/documentation/`의 `effects_documentation.md`와 `triggers_documentation.md`에서 아래 이름의 항목을 대조했다. 대상 엔진의 유지 기록은 [웡원하오 incident](../../incidents/2026-11-19-shandong-weng-wenhao.md)를 따른다. 명령 문서의 계약과 이번에 새로 실행해 관측한 결과는 구분한다.

| 명령·조건 | 진입 scope·대상과 의미 | 구분할 관계·한계 |
|---|---|---|
| `transfer_state = <state_id>` | **COUNTRY** scope. 그 국가로 대상 주의 **소유국과 통제국을 설정**하는 정식 효과 | 주/프로빈스 ID나 핵심주를 새로 만드는 명령이 아니다. 산둥 소스도 핵심주 효과를 별도로 호출 |
| `add_core_of = <country>` | **STATE** scope. 현재 주를 대상 국가의 핵심주로 추가 | 소유·통제를 지급하는 효과와 별개. 산둥 핵심주 helper는 본토 집합을 순회하므로 실제 선택·이전 집합과 같다고 가정하지 않음 |
| `add_claim_by = <country>` | **STATE** scope. 현재 주에 대상 국가의 영유권 관계를 추가 | 핵심주·소유·통제로 대체하지 않음. 현행 산둥 형성 helper는 이 명령을 추가하지 않음 |
| `set_state_controller` | 설치 문서상 **COUNTRY** scope의 주 통제 설정 효과 | 소유권 이전과 구분. 현행 산둥 형성은 이 효과 대신 `transfer_state`를 사용 |
| `set_province_controller` | 설치 문서상 **COUNTRY** scope의 프로빈스 통제 설정 효과 | 개별 프로빈스 통제와 주 소유를 구분. 이 문서는 확인하지 않은 세부 인수 문법이나 부수 효과를 제시하지 않음 |
| `is_owned_by = <country>` | **STATE** scope에서 소유 관계 조회 | 같은 국가의 통제·핵심주라는 뜻이 아님 |
| `is_controlled_by = <country>` | **STATE** scope에서 주 통제 관계 조회 | 주의 모든 프로빈스가 같은 국가 통제라는 검사로 대신하지 않음 |
| `is_fully_controlled_by = <country>` | **STATE** scope에서 지정 국가의 완전 통제 검사 | 산둥은 `CONTROLLER`를 대상으로 추가 검사하여 혼합 통제 주를 제외 |
| `country_exists = <country>` / 국가 scope의 `exists = yes` | 지정 국가의 존재 / 현재 국가 scope의 존재를 조회 | 주의 존재·소유·통제를 조회하는 명령이 아니다. 국가 태그 정의나 핵심주 참조가 있다는 사실만으로 존재를 판정하지 않음 |

국가 참조가 정의돼 있는 것, 현재 국가가 존재하는 것, 그 국가가 특정 주를 소유하는 것은 각각 확인할 사실이다. 영토가 없는 모든 경우의 `exists` 의미나 국가 소멸 처리를 하나의 보편 규칙으로 새로 정하지 않는다. 산둥의 마지막 주 이후 관측은 아래 연결한 당시 실행 기록에 한정한다.

<a id="s08-transfer-eligibility"></a>

## S08. 산둥의 주 이전 적격과 안전한 첫 거점

아래는 [주 trigger](../../../common/scripted_triggers/HOK_KOR_chinese_government_state_triggers.txt)의 논리 조건을 설명하는 분기다. **그린 순서대로 엔진이 평가하거나 단락 평가한다는 뜻은 아니다.** 일반 이전 적격과 bootstrap의 추가 조건을 분리한다.

그림의 helper 이름은 공통 접두사 `HOK_KOR_chinese_government_`를 생략했다. 비교 연산자는 그림에서 빠지지 않도록 “1보다 큼”처럼 풀어 쓴다.

[![S08 · 산둥의 주 이전 적격과 안전한 첫 거점](images/S08.dark.png)](images/S08.dark.svg)

<details>
<summary>Mermaid 편집 원본</summary>

```mermaid
---
config:
  theme: dark
---
flowchart TB
    State["현재 주 / STATE scope"]
    Mainland{"기존 본토 집합인가?<br/>is_mainland"}
    Korean{"한국 소유 또는<br/>한국 주 통제인가?"}
    Full{"현재 주 통제국이<br/>완전 통제하는가?"}
    Both{"소유국과 통제국이<br/>각각 is_donor 적격인가?"}
    Rule["각 국가의 donor 조건<br/>존재하는 정식 중국 대상·비동적 국가<br/>일본 직접 종속 제외<br/>종속국이면 그 overlord의 일본 종속도 제외"]
    Reject["일반 이전 부적격"]
    Eligible["일반 이전 적격<br/>can_transfer_state"]
    Enough{"소유국의 소유 주 수가<br/>1보다 큰가?"}
    Bootstrap["안전한 첫 거점 적격<br/>can_bootstrap_state"]
    NormalOnly["일반 적격일 수 있으나<br/>첫 거점으로는 부적격"]

    State --> Mainland
    Mainland -->|아니오| Reject
    Mainland -->|예| Korean
    Korean -->|예| Reject
    Korean -->|아니오| Full
    Full -->|아니오| Reject
    Full -->|예| Both
    Both -.->|공유 조건의 의미| Rule
    Both -->|아니오| Reject
    Both -->|예| Eligible
    Eligible --> Enough
    Enough -->|예| Bootstrap
    Enough -->|아니오| NormalOnly
```

</details>

donor가 사용하는 [정식 중국 대상 trigger](../../../common/scripted_triggers/HOK_KOR_chinese_democratic_support_triggers.txt)는 `exists = yes`, `is_dynamic_country = no`와 명시 태그 집합을 요구한다. 일본 자체는 그 집합에 포함되지 않는다. `is_subject_of = JAP`를 제외하고, 현재 국가가 종속국일 때는 `overlord = { is_subject_of = JAP }`도 제외한다. **일본과 같은 세력이라는 이유만으로 전부 제외하는 조건은 이 helper에 없다.**

소유국과 통제국이 서로 같아야 한다는 조건도 없다. 각각 donor에 적격이고 현재 통제국이 주를 완전 통제하는지를 따로 본다. 후보 계산·참여국 표시·영토 예산 차감은 [선택 효과](../../../common/scripted_effects/HOK_KOR_chinese_government_effects.txt)의 **원소유국** 기준이며 통제국 지지도로 바꾸어 계산하지 않는다. core·claim 보유는 이 적격 검사의 대체 조건이 아니다.

bootstrap은 일반 적격에 **소유국의 소유 주 수가 1보다 큼**을 추가한다. 이는 첫 거점이나 먼저 받을 비행장을 넘기는 순간 원국의 마지막 소유 주까지 넘기지 않기 위한 조건이다. 점령한 주 수나 controller의 영토 수를 세는 조건이 아니다. helper 전체 진입의 `can_form`은 이와 별도로 Together for Victory(TfV), **고정 CHI의 존재·민주주의 지지도 50% 이상**, 기존 KCH 부재, 기존 두 기본 거점 중 하나의 bootstrap 가능성을 요구한다. CHI 조건은 중점 `available`과 같은 `HOK_KOR_chinese_government_has_chi_democracy`를 사용한다.

CHI의 50% 문턱은 출범 진입 조건이며 모든 donor에게 민주주의 지지도 50%를 요구하거나 지지도를 합산하는 규칙이 아니다. 한국의 민주정부·독립, 현재 `WTT_current_china_leader`의 존재·비민주정부 조건도 중점에서 별도로 유지한다. `cancel_if_invalid = yes`·`continue_if_invalid = no`이므로 진행 중 CHI 부재·50% 미만은 취소 대상이며, 실제 취소 시점은 이번에 확인하지 않았다. 이 진입 조건·기본 70일 변경은 아래 주 적격이나 이전 순서를 바꾸지 않는다.

SND의 적격 주 전부를 기본 선택하는 규칙은 적격 검사 **후의 선택 정책**이다. SND라는 이유로 한국 보호·혼합 통제·본토 범위·일본 종속 검사를 건너뛰지 않는다. SND 부재 시 기본 거점 경로, 다른 중국국의 지지도·연결 선택과 잔여 자산 분기는 [산둥 D17](../shandong-government.md#d17-gates-and-branches)에 연결한다.

<a id="s09-selection-and-transfer"></a>

## S09. 선택 기록과 실제 소유·통제 이전의 순서

이 시퀀스는 [형성 helper](../../../common/scripted_effects/HOK_KOR_chinese_government_effects.txt)의 명시 효과 순서다. 여러 효과를 하나의 원자적 트랜잭션으로 보장하거나 모든 엔진 콜백·동시성·멀티플레이 동작을 설명하는 그림은 아니다.

[![S09 · 선택 기록과 실제 소유·통제 이전의 순서](images/S09.dark.png)](images/S09.dark.svg)

<details>
<summary>Mermaid 편집 원본</summary>

```mermaid
---
config:
  theme: dark
---
sequenceDiagram
    participant KOR as 한국 / helper 진입
    participant Owners as 원소유국들 / COUNTRY
    participant States as 기존 주들 / STATE
    participant New as 실제 생성국 / original_tag KCH

    KOR->>Owners: 이관 전 민주 지지도 p와 영토 예산 기록
    Owners->>States: 일반 적격 후보에 candidate 표식
    KOR->>States: 기본 거점·SND 전면·연결 추가 영토 선택
    States->>States: selected 주 표식 기록
    States->>Owners: 참여국 표시와 예산 차감
    Note over Owners,States: 이 단계는 선택 기록이며 소유권 이전이 아님
    KOR->>New: create_dynamic_country
    New->>States: 본토 집합에 add_core_of / 소유와 별개
    New->>States: bootstrap 재검사 후 첫 transfer_state·수도
    New->>States: 필요 시 안전한 기존 비행장 주를 먼저 이전
    Note over KOR,New: 없으면 생성국 수도에 최소 비행장 보충
    Owners->>New: 참여국의 양수 p로 전력·비축 귀순
    KOR->>Owners: 전면 소멸 조건을 재검사한 SND만 잔여 자산 처리
    KOR->>States: selected + 현재 can_transfer_state 재검사
    New->>States: 나머지 transfer_state / 마지막 주 포함
    KOR->>New: 자치령·세력 처리
    KOR->>States: 후보·선택 표식 정리
    KOR->>Owners: snapshot·참여 표식·계산 변수 정리
```

</details>

`create_dynamic_country`는 국가를 생성하고 실제 생성국을 event target으로 보존한다. 뒤의 이전 대상은 **기존 주**이며 이 소스는 새 주/프로빈스 ID나 지도를 생성하지 않는다. `add_core_of = PREV`는 해당 helper의 주 scope에서 생성국 핵심주 관계를 추가한다. `transfer_state`는 생성국 COUNTRY scope에서 대상 주를 받아 소유·통제를 설정한다. 두 명령의 대상 집합과 역할을 같은 것으로 요약하지 않는다.

초기 후보·비율·선택을 먼저 기록한 뒤 소유권을 바꾸므로 선행 이전으로 뒤의 원소유국 예산 기준이 바뀌는 일을 피한다. 첫 거점과 먼저 받을 비행장은 bootstrap을 다시 확인하고, 마지막 이전 순회는 `selected` 표식뿐 아니라 **그 시점의 `can_transfer_state`도 다시 확인**한다. SND 잔여 처리도 현재 남은 소유 주가 있고 그 전부가 선택·이전 가능할 때만 적용한다. 이는 소스의 후반 재검사이며 모든 가능한 외부 상태 변화나 엔진 내부 동시성에 대한 완전한 방어를 입증한 것은 아니다.

핵심주는 먼저 주어도 원국 전력은 별도 국가 자산이다. 원국이 남아 있을 때 비례 귀순을 처리하고 마지막 주는 그 뒤 넘긴다. 형성 helper의 지휘관·군종·비축·수송선·연료·소멸 보정 상세와 당시 실제 결과는 [전면 편입 incident](../../incidents/2026-11-19-shandong-full-integration.md)를 따른다. [지도자 incident](../../incidents/2026-11-19-shandong-weng-wenhao.md)의 새 게임·새 저장 증거도 당시 세 파일·DLC·구성에 한정하며 이번 문서의 재실행 결과로 합산하지 않는다.

<a id="sources-and-maintenance"></a>

## 근거·처리 범위·갱신 조건

| 관계·후보 | 이번 처리·유지 근거 |
|---|---|
| CHI 존재·50% 문턱·기본 70일 | **문서 수정** — [최신 계약 23절](../../HOK_KOREAN_DEMOCRATIC_SUPPORT_INTELLIGENCE_PLAN.md#23-shandong-focus-chi-support-and-duration)을 S08의 도표 밖 진입 설명에 반영. 조건 UI·기간 진행·취소·효과·저장은 **미검증** |
| 한국 자치령 지위·TfV 진입 조건 | **문서 수정** — [최신 계약 22절](../../HOK_KOREAN_DEMOCRATIC_SUPPORT_INTELLIGENCE_PLAN.md#22-shandong-dominion-implementation)을 S09 라벨과 S08 본문에 반영. 이번 자치령의 실행·UI·저장은 **미검증** |
| S07 관계도·S08 이전 적격도·S09 이전 순서 | **의도적 유지** — 국가·주 관계, donor·보호·완전 통제·bootstrap 조건과 효과 순서는 그대로다. TfV·CHI 문턱은 S08 도표 밖의 `can_form` 진입 조건이므로 세 Mermaid 원본 유지 |
| 국가·주·프로빈스의 관계와 명령 scope | **문서 수정** — S07과 계약 표를 작성. 설치본 문서와 현재 source를 읽은 설명이며 엔진 클래스·저장 스키마 구현 보증은 아님 |
| 산둥 적격·거점·선택·이전·핵심주 순서 | **의도적 유지** — [공유 trigger](../../../common/scripted_triggers/HOK_KOR_chinese_government_state_triggers.txt), [형성 효과](../../../common/scripted_effects/HOK_KOR_chinese_government_effects.txt), [현행 계약 19절](../../HOK_KOREAN_DEMOCRATIC_SUPPORT_INTELLIGENCE_PLAN.md#19-shandong-warlord-integration-implementation)을 도표화. 게임 코드 변경 없음 |
| 현재 주/프로빈스 ID·경계·전체 대응표 | **제외** — [현행 참조 정렬 계획](../../HOK_STATE_REFERENCE_ALIGNMENT_PLAN.md)과 STATE 상세 자료를 연결. 이번에 새 번호표·지도를 만들거나 전수 검증하지 않음 |
| 기존 실행·UI·저장 | **기록 참조** — 위 incident의 당시 소스·구성을 유지. 문서 작성으로 새 통과·미검증 상태를 바꾸지 않음 |
| 생략된 history controller 기본값·모든 소멸/동시성·다른 모드 조합 | **미확인** — 확인하지 않은 엔진 규칙을 관계도에서 추론하지 않음 |

소유·통제·core/claim 효과나 해당 query를 바꾸면 **S07·계약 표**를 대조한다. 중국 대상·일본 종속·완전 통제·한국 보호·bootstrap 조건을 바꾸면 **S08과 모든 관련 호출자**를 확인한다. snapshot·선택·비행장·전력·마지막 주·잔여 처리 순서를 바꾸면 **S09와 산둥 D15–D18**을 함께 확인한다. 기존 관계가 같다면 그림을 유지한 근거를 변경 기록에 남긴다.

실제 참조 변경 전에는 [주 참조 스킬](../../../.agents/skills/hok-state-reference-review/SKILL.md)과 [변경 영향 절차](../../HOK_CHANGE_COVERAGE_REVIEW.md), 분할 전후 대응을 다룰 때는 [현행 참조 정렬 계획](../../HOK_STATE_REFERENCE_ALIGNMENT_PLAN.md)을 먼저 읽는다. 도표 작성 형식·실행 증거의 경계는 [구조 문서 유지 안내](../maintenance.md)를 따른다. 최초 작성은 소스 읽기 대조였으며, 이번 파생 이미지 생성·렌더 확인은 State 목차의 별도 기록을 따른다. 이미지 제공을 새 시험·게임·효과 실행의 증거로 사용하지 않는다.
