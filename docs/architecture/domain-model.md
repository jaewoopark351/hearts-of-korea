# HOK의 콘텐츠 개념과 실행 문맥

작성·소스 확인: **2026-11-19 (Asia/Seoul)**. 기준은 `feat/korean-focus-expansion-ai`, HEAD `0c19f58fa7a9ff898196dcdbe46edfd0ad5fdbbc` 위의 **현재 미커밋 작업 트리**다. HEAD만으로 아래 내용을 재현할 수는 없다. 이 문서는 소스 읽기에 따른 구조 설명이며 새 게임 실행·UI·저장 호환성 검증 결과가 아니다.

[아키텍처 목차](README.md) · [프로젝트 README](../../README.md) · [콘텐츠 연결과 진행](content-flow.md) · [유지·갱신 안내](maintenance.md)

주(State)의 필드와 객체 관계는 [State 클래스·정의·scope 상세 S01–S03](states/definition-and-scope.md), 소유·통제·핵심주 관계는 [국가와 주 상세 S07](states/ownership-and-transfer.md#s07-country-state-relations)에서 확대해 볼 수 있다.

<a id="d03-domain-relations"></a>

## D03 — 콘텐츠 개념의 관계

아래 `classDiagram`은 개념을 모아 읽기 위한 UML 형태의 표기다. HOI4 내부 C++ 클래스나 모드의 객체 지향 클래스 선언을 복원한 것이 아니다. 화살표는 지정한 종류의 참조·관계만 뜻하며, 상속·객체 수명·배타적 소유·관계의 개수를 표현하지 않는다.

```mermaid
---
config:
  theme: dark
---
classDiagram
    class Country {
        tag
        original_tag
        politics
        scoped_flags_variables
    }
    class State {
        state_id
        provinces
        buildings
        scoped_flags_variables
    }
    class Character {
        character_token
        name_key
        portraits
        roles
    }
    class Focus {
        focus_id
        prerequisite
        available
        completion_reward
    }
    class Decision {
        decision_id
        visible
        available
        cost_and_timers
        complete_effect
    }
    class Event {
        namespace_and_id
        receiving_scope
        trigger_and_options
    }
    class Idea {
        idea_id
        picture
        modifier_block
    }
    class Modifier {
        modifier_keys_and_values
    }

    Country --> State : owner 관계
    Country --> State : controller 관계
    Country --> State : core 또는 claim 관계
    Country --> Character : 모집 소속 지도자 역할
    Focus --> Country : 중점 국가의 조건과 보상
    Decision --> Country : 조건 비용 효과의 문맥
    Event --> Country : country_event 수신 문맥
    Country --> Idea : 국민정신 보유와 기간
    Decision ..> Idea : 지원 결정의 add_timed_idea
    Idea --> Modifier : modifier 블록
    Modifier ..> Country : 해당 범위의 수치 보정
```

| 구분 | 이 그림을 읽을 때 지킬 경계 | 현재 소스의 예 |
|---|---|---|
| 국가와 주 | 소유·통제·핵심주·영유권은 서로 다른 관계다. 핵심주 부여가 소유권 이전을 뜻하지 않는다. | [출범 효과](../../common/scripted_effects/HOK_KOR_chinese_government_effects.txt)의 `grant_mainland_cores`, `transfer_state`와 [보호 트리거](../../common/scripted_triggers/HOK_KOR_chinese_government_state_triggers.txt) |
| 국가와 캐릭터 | 인물의 표시 이름, 캐릭터 토큰, 현재 소속, 역할을 구분한다. 역사적으로 같은 사람이어도 별도 토큰을 사용하도록 승인된 콘텐츠가 있다. | [전용 웡원하오](../../common/characters/HOK_KCH_characters.txt)의 토큰은 `HOK_KCH_weng_wenhao`, 이름 키는 `CHI_weng_wenhao`다. 원본 CHI 인물을 이동시키는 정의가 아니다. |
| 중점·결정·사건 | 정의 파일의 위치와 실제 평가·실행 scope는 같은 개념이 아니다. 조건을 읽는 시점과 효과가 실행되는 시점도 다르다. | [한국 중점](../../common/national_focus/korea.txt), [중국 지원 결정](../../common/decisions/HOK_KOR_democratic_support.txt), [한국 사건](../../events/korea.txt) |
| 국민정신과 modifier | 국민정신은 이름·그림·보유 기간 등을 가진 콘텐츠이고, 그 안의 `modifier`는 적용할 수치 키·값이다. 모든 modifier가 국민정신에 속한다는 뜻은 아니다. | [기존 한국 국민정신](../../common/ideas/korea.txt)의 `KOR_democrat_sponsored_by_korea`는 `democratic_drift = 0.1`을 담는다. [정보국 국민정신](../../common/ideas/HOK_KOR_democratic_intelligence.txt)은 별도 정의다. |

국가 태그와 `original_tag`도 구분한다. 산둥 출범 효과는 `original_tag = KCH`로 생성국을 만들지만 실제 동적 태그를 `D04` 등 특정 값으로 고정하지 않는다. `D04`는 [이전 실행 기록](../incidents/2026-11-19-shandong-full-integration.md)에서 관측한 값이지 새 콘텐츠가 의존할 안정 ID가 아니다. 같은 이유로 저장의 숫자 캐릭터 ID를 `common/characters/`의 안정 토큰처럼 사용하지 않는다.

<a id="d04-scope-context"></a>

## D04 — 대표 코드에서 scope가 바뀌는 지점

아래는 [출범 helper](../../common/scripted_effects/HOK_KOR_chinese_government_effects.txt) 안의 서로 다른 두 구간을 골라 그린 문맥도다. 전체 실행 순서도는 [콘텐츠 연결](content-flow.md#d05-call-and-reference)과 별도의 산둥 기능 문서를 따른다. 실선은 해당 구문으로 들어가는 문맥, 점선은 이 코드 위치에서 참조하는 대상을 뜻한다.

```mermaid
---
config:
  theme: dark
---
flowchart TB
    subgraph donor_walk[후보 주 집계 구간]
        Sponsor[한국 출범 helper<br/>Country scope]
        Donor[every_country<br/>적격 donor Country scope]
        Owned[every_owned_state<br/>State scope]
        Budget[PREV로 donor의 예산 변수 갱신]
        Sponsor --> Donor --> Owned
        Owned -. 이 구문의 PREV .-> Budget
        Budget -. 변수의 소유국 .-> Donor
    end

    subgraph leader_walk[생성국의 지도자 이동 구간]
        Created[create_dynamic_country의 child<br/>새 Country scope]
        Holder[every_possible_country<br/>전용 인물을 보유한 Country scope]
        Person[HOK_KCH_weng_wenhao 블록<br/>Character scope]
        Promote[promote_character<br/>생성국 Country scope에서 실행]
        Created --> Holder --> Person
        Person -. 이 구문의 PREV.PREV .-> Created
        Created --> Promote
    end
```

`ROOT`·`THIS`·`PREV`·`FROM`은 일반 언어의 지역 변수나 중괄호에 따른 어휘적 스택 이름이 아니다. 진입점과 각 엔진 명령의 scope 계약에 따라 해석해야 한다. 모든 중괄호가 scope를 바꾸는 것도 아니다. 예를 들어 `limit`는 효과 안에 있어도 조건 평가 문맥이고, `if`로 한 번 감쌌다는 이유만으로 `PREV`를 한 단계 더 거슬러 올라간다고 계산하면 안 된다.

| 표기 | 읽는 방법과 현재 예의 범위 |
|---|---|
| `THIS` | 그 명령에서의 현재 scope. 위 도식에서도 Country·State·Character가 달라진다. 항상 플레이 국가라는 뜻이 아니다. |
| `ROOT` | 해당 진입점의 root 문맥. [한국 중점](../../common/national_focus/korea.txt)의 중국 축출 보상은 `every_country` 안에서 `ROOT`로 중점 국가에 전쟁명분을 지급한다. 다른 사건·on_action에서도 ROOT가 한국이라고 일반화하지 않는다. |
| `PREV` | 해당 scope 전환에서 제공하는 이전 문맥. 후보 집계의 `every_owned_state`에서 사용한 `PREV`는 donor 국가다. |
| `PREV.PREV` | 웡원하오 이동 코드의 **Character → 현재 소유국 → 생성국** 문맥에서 이동 대상인 생성국을 가리킨다. 다른 호출부에 그대로 복사할 수 있는 보편 공식은 아니다. |
| `FROM`·연쇄 표기 | 사건·on_action 등 진입점이 넘기는 문맥에 따라 의미가 달라진다. 호출자와 해당 후크의 계약 없이 “직전 국가”로 해석하지 않는다. |
| 국가·주 직접 scope | `KOR = { ... }`, `597 = { ... }`처럼 지정한 데이터 종류로 전환한다. 숫자가 주 ID인지 프로빈스 ID인지는 명령 문맥으로 확인한다. |
| event target·변수 | `event_target:...`, global event target, 국가/주 변수는 별도의 저장·참조 수단이다. ROOT/PREV와 같은 종류의 문맥 식별자가 아니다. 소유 scope·수명·정리 시점을 별도로 추적한다. |

현재 웡원하오는 [KCH 국가 이력](<../../history/countries/KCH - Korean China.txt>)에서 시작 시 전용 토큰을 모집하고, 출범 helper에서 그 토큰의 실제 보유국을 찾아 생성국으로 이동한 뒤 승격한다. `recruit_character`를 출범 시 반복 호출하는 모델로 그리지 않는다. 이 초기화와 출범 시 이동의 분리는 [현행 지도자 구현 계약](../HOK_KOREAN_DEMOCRATIC_SUPPORT_INTELLIGENCE_PLAN.md#21-shandong-weng-wenhao-leader-implementation)을 따른다. 이미 출범한 저장을 자동 이관한다는 뜻은 아니다.

<a id="domain-maintenance"></a>

## 갱신 조건과 확인 범위

국가 생성 방식, 주 보호·코어·이전 의미, 캐릭터 초기화·소속 이동, 공용 helper의 입력 scope가 바뀌면 D03/D04와 직접 연결된 출처를 함께 갱신한다. 실제 대상·표시를 바꾸기 전에는 [변경 영향 검토 절차](../HOK_CHANGE_COVERAGE_REVIEW.md), [주 참조 검토 스킬](../../.agents/skills/hok-state-reference-review/SKILL.md), [현지화 검토 스킬](../../.agents/skills/hok-localisation-review/SKILL.md)의 해당 조건을 먼저 적용한다. 지도자 변경은 위 21절, 영토·전력 변경은 [산둥 출범 계약 19절](../HOK_KOREAN_DEMOCRATIC_SUPPORT_INTELLIGENCE_PLAN.md#19-shandong-warlord-integration-implementation)을 먼저 읽는다.

이번 문서 작업은 선택한 코드와 설명의 읽기 대조에 한정한다. 전체 HOK 콘텐츠의 정형 모델, 모든 scope 계약, loader 등록 결과, 모든 DLC·기존 저장의 호환성을 증명하지 않는다. 새 검사·렌더러·게임 실행은 수행하지 않았다. 기존 시험 PNG 4개의 정리 미결은 [이전 구현 기록](../incidents/2026-11-19-shandong-full-integration.md)의 위치 목록대로 유지하며 이 문서화에서 정리하지 않는다.
