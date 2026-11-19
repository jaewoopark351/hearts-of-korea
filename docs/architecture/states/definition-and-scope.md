# State의 정의, 데이터와 scope

작성·소스 확인: **2026-11-19 (Asia/Seoul)**. 기준은 `feat/korean-focus-expansion-ai`, HEAD `0c19f58fa7a9ff898196dcdbe46edfd0ad5fdbbc` 위의 **현재 미커밋 작업 트리**다. 이 문서는 주 정의와 대표 호출부를 읽어 설명한 것이며, HEAD만의 구조나 새 실행 결과를 뜻하지 않는다.

[State 목차](README.md) · [지리와 분할](geography-and-splits.md) · [소유와 이전](ownership-and-transfer.md) · [지도 데이터 개요](../map-data.md) · [프로젝트 README](../../../README.md)

**이미지 후속:** PNG 미리보기를 누르면 SVG를 연다. 편집 원본은 아래 접힌 Mermaid 블록이며 SVG·PNG는 이 Markdown에서 생성하는 파생물이다. 최초 작성과 구분한 이번 이미지 생성·시각 확인은 [State 목차](README.md#image-render-followup)에 기록했다.

여기서 **State는 주**, **province는 프로빈스**다. 주는 여러 프로빈스를 묶어 인구·자원·산업과 정치적 관계를 다루는 단위다. 같은 숫자가 보이더라도 주 ID, 프로빈스 ID, 전략 지역 ID, 현지화 키를 명령 문맥에 따라 구별해야 한다. 아래 클래스 모양은 소스 개념을 정리하는 표기이며 HOI4 내부 C++ 클래스·상속·메모리 구조를 복원한 것이 아니다.

<a id="s01-state-concept"></a>

## S01 — 주 정의에 담긴 데이터와 실행 중 관계

화살표는 데이터 묶음 또는 명시한 관계를 뜻한다. 관계 개수, 배타적 소유, 객체 수명이나 클래스 상속은 표현하지 않는다. `history`의 초기화 명령과 실행 중의 소유·통제·핵심주 관계를 같은 필드 목록으로 취급하지 않는다.

[![S01 · 주 정의에 담긴 데이터와 실행 중 관계](images/S01.dark.png)](images/S01.dark.svg)

<details>
<summary>Mermaid 편집 원본</summary>

```mermaid
---
config:
  theme: dark
---
classDiagram
    class State {
        state_id
        name_localisation_key
        state_category_token
        manpower_number
        buildings_max_level_factor
        local_supplies
    }
    class ProvinceList {
        province_ids
    }
    class ResourceAmounts {
        resource_token_and_amount
    }
    class StateHistory {
        owner_country_tag
        add_core_of_country_tag
        buildings_block
        victory_points_pairs
        dated_effect_blocks
    }
    class BuildingEntries {
        state_level_building_entries
        province_keyed_building_entries
        conditional_building_entries
    }
    class VictoryPointEntries {
        province_id
        victory_point_value
    }
    class StateRuntimeData {
        state_flags
        scoped_numeric_variables
    }
    class Country {
        country_tag_or_scope
        country_flags
        country_numeric_variables
    }

    State --> ProvinceList : provinces 데이터
    State --> ResourceAmounts : resources 데이터
    State --> StateHistory : history 초기화 명령
    StateHistory --> BuildingEntries : buildings 내용
    StateHistory --> VictoryPointEntries : victory_points 내용
    State --> StateRuntimeData : 실행 중 주 scope의 데이터
    State --> Country : owner 관계
    State --> Country : controller 관계
    Country --> State : core 또는 claim 관계
```

</details>

위 도표의 관계 label은 아래와 같이 읽는다. State의 정의 항목과 국가 관계가 다르고, State에 둔 표식·변수와 Country에 둔 표식·변수도 다르다.

| 묶음 | 소스에서의 뜻과 현재 사례 |
|---|---|
| 식별·표시 | [주 1083](<../../../history/states/1083 - Hwanghae.txt>)의 `id = 1083`은 주 ID, `name = "HOK_KOR_STATE_1083"`은 표시명 조회 키다. 파일명 `Hwanghae`가 현재 표시명이라는 뜻은 아니다. 표시 키의 현행 한국어 값은 [주 이름 파일](../../../localisation/korean/HOK_KOR_state_split_l_korean.yml)의 “황해남도”다. |
| 수치·카테고리 | 같은 주의 `manpower = 1470817`, `state_category = town`, `buildings_max_level_factor = 1.000`, `local_supplies = 0.000`은 서로 다른 설정이다. `manpower` 값을 국가의 현재 가용 인력으로 읽거나 카테고리를 실제 사용 가능한 건설 슬롯 수와 동일시하지 않는다. |
| 자원·프로빈스 | `resources`는 자원 종류와 수량, `provinces`는 프로빈스 ID 목록이다. 1083에는 `resources` 블록이 없으며, [주 525](../../../history/states/525-South Korea.txt)에는 `aluminium = 9.000`이 있다. 생략된 항목을 다른 주에서 상속한다고 가정하지 않는다. |
| 이력 | 1083의 `history`는 최초 `owner = KOR`, `add_core_of = KOR`, 건물·승점과 `1939.3.14`의 소유·통제 명령을 담는다. 날짜별 명령은 클래스 상속 관계가 아니다. 특정 북마크나 기존 저장에서 실제로 평가된 결과는 이 소스 설명만으로 판정하지 않는다. |
| 실행 중 관계 | `owner`, `controller`, 핵심주·영유권은 구별한다. 한 국가가 핵심주를 갖는 것과 그 국가가 해당 주를 소유·완전 통제하는 것은 다른 사실이다. 상세 이전 조건은 [소유와 이전](ownership-and-transfer.md)을 따른다. |
| 실행 중 표식·변수 | [산둥 helper](../../../common/scripted_effects/HOK_KOR_chinese_government_effects.txt)는 State에 `HOK_KOR_chinese_government_selected` 표식을 두고, 소유국 Country에 `HOK_KOR_chinese_government_participant` 표식과 `HOK_KOR_chinese_government_land_budget` 숫자 변수를 둔다. 이름이 비슷해도 저장 scope가 다르다. 표식은 숫자 변수와 같은 자료가 아니며, 여기서의 구분은 엔진 내부 저장 타입 선언이 아니다. |

<a id="s02-state-file-tree"></a>

## S02 — 실제 주 파일의 중첩과 ID 종류

실선은 **파일 안의 블록·항목 위치**, 점선은 **프로빈스 ID 참조**다. 파일의 위치 관계가 효과 실행 순서나 객체 상속을 뜻하지 않는다. 1083에 없는 자원·프로빈스 건물은 525의 실제 항목으로 보충했다. 두 주 사이에 데이터 상속·공유가 있다는 뜻은 아니다.

[![S02 · 실제 주 파일의 중첩과 ID 종류](images/S02.dark.png)](images/S02.dark.svg)

<details>
<summary>Mermaid 편집 원본</summary>

```mermaid
---
config:
  theme: dark
---
flowchart TB
    subgraph State1083["1083 - Hwanghae.txt · 실제 정의"]
        S1083["state = { ... }"]
        Id1083["id = 1083 · 주 ID<br/>name = HOK_KOR_STATE_1083 · 현지화 키"]
        Scalars1083["manpower = 1470817<br/>state_category = town<br/>buildings_max_level_factor = 1.000<br/>local_supplies = 0.000"]
        Provinces1083["provinces = { 1003 4107 7155<br/>13438 13440 13441 } · 프로빈스 ID"]
        History1083["history = { ... }"]
        Politics1083["owner = KOR<br/>add_core_of = KOR · 국가 태그"]
        Buildings1083["buildings = { infrastructure = 1 }<br/>주 수준 건물 항목"]
        Vp1083["victory_points = { 13438 1 }<br/>프로빈스 ID + 승점"]
        Date1083["1939.3.14 = {<br/>owner = JAP · controller = JAP }"]
        S1083 --> Id1083
        S1083 --> Scalars1083
        S1083 --> Provinces1083
        S1083 --> History1083
        History1083 --> Politics1083
        History1083 --> Buildings1083
        History1083 --> Vp1083
        History1083 --> Date1083
        Vp1083 -. "13438 참조" .-> Provinces1083
    end

    subgraph State525["525-South Korea.txt · 중첩 건물 보조 사례"]
        S525["state · id = 525"]
        Resources525["resources = { aluminium = 9.000 }"]
        Provinces525["provinces · 7125 7221 12040 13414 등"]
        History525["history"]
        Buildings525["buildings"]
        StateBuildings525["infrastructure = 3 · industrial_complex = 3<br/>arms_factory = 1 · anti_air_building = 2<br/>air_base = 3 · 주 수준"]
        Province7221["7221 = { naval_base = 4<br/>coastal_bunker = 1 } · 프로빈스별"]
        Province7125["7125 = { landmark_gyeongbokgung = {<br/>allowed = { has_dlc = Gotterdammerung }<br/>level = 1 } } · 조건부 프로빈스 건물"]
        Vp525["victory_points 블록 네 개<br/>7125 30 · 7221 10 · 12040 3 · 13414 3"]
        S525 --> Resources525
        S525 --> Provinces525
        S525 --> History525
        History525 --> Buildings525
        Buildings525 --> StateBuildings525
        Buildings525 --> Province7221
        Buildings525 --> Province7125
        History525 --> Vp525
        Province7221 -. "7221 참조" .-> Provinces525
        Province7125 -. "7125 참조" .-> Provinces525
        Vp525 -. "각 첫 값은 프로빈스 ID" .-> Provinces525
    end
```

</details>

`history/buildings` 아래에는 건물 종류를 직접 적는 항목과 **프로빈스 ID를 키로 삼는 하위 블록**이 함께 있다. 항구가 주 파일 안에 있다는 이유로 `7221`을 주 ID로 해석하지 않는다. `air_base = 3`도 지도상의 기지 아이콘 위치 데이터와 같은 항목은 아니다. 지도상의 배치·비트맵·보급 참조는 [지도 데이터 개요](../map-data.md)와 [지리와 분할](geography-and-splits.md)을 함께 읽는다.

`victory_points`가 같은 `history` 안에서 네 번 나오는 525의 형태를 보존해 그렸다. 일반 사전처럼 같은 키를 하나로 덮어쓰거나 정렬·병합하는 변환을 전제로 삼지 않는다. 위 숫자와 조건은 현재 소스에 적힌 값이며, DLC 조합별 실제 건설·표시 결과를 새로 확인한 것은 아니다.

| 예시 토큰 | 종류·조회 지점 | 같은 숫자로 맞추면 안 되는 이유 |
|---|---|---|
| `1083` | `state/id`; 주 직접 scope의 대상 | 파일명이 아니라 블록의 ID를 읽는다. |
| `HOK_KOR_STATE_1083` | 주 `name`에 지정한 현지화 키 | 키의 숫자는 표시 키 이름의 일부다. 프로빈스 ID가 아니다. |
| `13438` | 1083의 `provinces`, 승점 쌍 첫 값, [definition.csv](../../../map/definition.csv)의 프로빈스 ID | 승점 `1`은 다른 ID가 아니라 수치다. |
| `7221` | 525의 프로빈스 목록과 건물 하위 블록 키 | `naval_base`의 위치 참조이며 State 7221을 선언하지 않는다. |
| `186` | [전략 지역 정의](../../../map/strategicregions/186-Korea.txt)의 `id` | 전략 지역은 별도 `provinces` 목록을 가진다. 주 ID와 독립된 참조다. |
| `KOR`, `JAP` | 이력의 국가 태그 | 현지화 키나 숫자 주 ID와 다른 대상 종류다. |

<a id="s03-state-scope"></a>

## S03 — Country와 State를 오가는 실제 문맥

아래는 [출범 helper](../../../common/scripted_effects/HOK_KOR_chinese_government_effects.txt)의 **서로 다른 구간**을 나란히 그린 것이다. 세 구간을 연속 실행하는 전체 순서도로 읽지 않는다. 실선은 해당 구문의 scope 전환·실행 위치, 점선은 명령이 참조하는 대상이다.

[![S03 · Country와 State를 오가는 실제 문맥](images/S03.dark.png)](images/S03.dark.svg)

<details>
<summary>Mermaid 편집 원본</summary>

```mermaid
---
config:
  theme: dark
---
flowchart TB
    subgraph CoreWalk["핵심주 helper · Country에서 진입"]
        CoreCountry["호출 Country<br/>생성국 또는 기존 KCH 경로"]
        CoreStates["every_state<br/>limit = is_mainland · State scope"]
        CoreEffect["add_core_of = PREV<br/>현재 State에 핵심주 관계 추가"]
        CoreCountry --> CoreStates --> CoreEffect
        CoreEffect -. "이 호출의 PREV · 국가 대상" .-> CoreCountry
    end

    subgraph CandidateWalk["후보 집계·선택 · State에서 소유국으로"]
        DonorCountry["every_country의 donor<br/>Country scope"]
        CandidateState["every_owned_state<br/>State scope"]
        BudgetCountry["PREV = { add_to_variable = ... }<br/>donor Country의 예산"]
        SelectedState["선택 helper · State scope<br/>set_state_flag = selected"]
        OwnerCountry["owner = { ... }<br/>소유국 Country에 participant·예산 처리"]
        DonorCountry --> CandidateState
        CandidateState --> BudgetCountry
        BudgetCountry -. "이 구문의 PREV" .-> DonorCountry
        SelectedState --> OwnerCountry
    end

    subgraph CreatedCountryWalk["생성국 · 주 ID 입력과 인물 이동"]
        CreatedCountry["create_dynamic_country child<br/>새 Country scope"]
        CapitalEffect["transfer_state = 597<br/>set_capital = { state = 597 ... }<br/>실행 위치는 Country"]
        State597["597 · 주 ID<br/>대체 분기는 743"]
        HolderCountry["every_possible_country<br/>전용 인물을 가진 Country scope"]
        Character["HOK_KCH_weng_wenhao = { ... }<br/>Character scope"]
        Nationality["set_nationality = PREV.PREV<br/>이동 대상은 생성국 Country"]
        CreatedCountry --> CapitalEffect
        CapitalEffect -. "State를 값으로 받음" .-> State597
        CreatedCountry --> HolderCountry --> Character --> Nationality
        Nationality -. "이 구문의 PREV.PREV" .-> CreatedCountry
    end
```

</details>

핵심주 helper의 실제 이름은 `HOK_KOR_chinese_government_grant_mainland_cores`다. `every_state`의 필터는 [주 트리거](../../../common/scripted_triggers/HOK_KOR_chinese_government_state_triggers.txt)의 본토 집합이며, 모든 국가의 소유 주를 이전하는 반복문이 아니다. 호출자는 출범 효과의 생성국과 [기존 중국 인정 결정](../../../common/decisions/KOR_decision.txt)의 KCH 문맥으로 구분한다. 인정 결정에서 CHI는 KCH가 합병할 대상이며 helper의 호출 Country가 아니다. 핵심주 부여가 소유·통제 변경을 대신하지 않는다.

후보 집계의 `every_owned_state`와 별도의 선택 helper `HOK_KOR_chinese_government_select_state`도 다른 구간이다. 전자는 State에서 `PREV`로 donor 예산을 집계하고, 후자는 State 표식을 설정한 뒤 `owner`로 소유국의 표식·예산을 바꾼다. 이처럼 **표식이나 변수를 실행한 현재 scope**를 추적해야 한다.

생성국에서 `set_capital`이 State ID를 받는다고 해서 그 명령 안이 State scope로 바뀌지는 않는다. 마찬가지로 승점의 프로빈스 ID를 썼다고 Character나 Country scope가 생기지 않는다. 웡원하오 예는 주를 경유해 캐릭터를 얻는 흐름이 아니라, 같은 생성국에서 시작하는 **별도의 국가→국가→캐릭터** 문맥이다. [전용 인물 정의](../../../common/characters/HOK_KCH_characters.txt)와 [KCH 국가 이력](<../../../history/countries/KCH - Korean China.txt>)은 캐릭터 토큰과 시작 모집을 맡고, 위 출범 효과가 현재 보유국에서 생성국으로 이동시킨다.

| 명령·참조 | 실행 scope 또는 데이터 위치 | 받는 대상의 종류 |
|---|---|---|
| `every_owned_state` | Country에서 진입, 자식은 State | 현재 국가가 소유한 주 중 `limit` 통과 대상 |
| `every_state` | 이 helper는 Country에서 진입, 자식은 State | `limit`로 고른 주; 소유국으로 자동 한정하지 않음 |
| `owner = { ... }` | 현재 State에서 Country로 전환 | 그 주의 소유국 |
| `add_core_of = PREV` | State | 이 호출에서 PREV가 가리키는 Country |
| `transfer_state = 597` | Country | 넘겨받을 State ID; 소유·통제 변경 |
| `set_capital = { state = 597 ... }` | Country | 수도를 둘 State ID |
| `history/victory_points = { 13438 1 }` | 주 이력 데이터 | 프로빈스 ID와 승점 값 |
| `history/buildings/7221 = { ... }` | 주 이력의 건물 데이터 | 프로빈스 ID를 키로 한 건물 위치 |
| `provinces`, `definition.csv` | 주 목록·지도 정의 | 프로빈스 ID; 주 ID 입력 명령으로 대신 읽지 않음 |
| `set_nationality = PREV.PREV` | 이 예에서는 Character | 이 호출의 생성국 Country |

`ROOT`, `THIS`, `PREV`, `PREV.PREV`, `FROM`은 엔진의 진입점·scope 전환 계약에 따라 해석하는 문맥 식별자다. 중괄호 수로 계산하는 어휘적 변수 스택이 아니다. `limit`, `if` 또는 효과의 인수 블록마다 이전 scope가 한 단계씩 늘어난다고 가정하지 않는다. 다른 호출부의 의미는 [공통 scope 설명](../domain-model.md#d04-scope-context)과 실제 호출자를 함께 확인한다. event target·국가 변수·주 변수 역시 이 식별자들과 별도의 참조·저장 수단이다.

## 근거와 갱신 조건

현재 문법의 대조 자료는 읽기 전용 설치 원본 `C:\Program Files (x86)\Steam\steamapps\common\Hearts of Iron IV\documentation\effects_documentation.md`의 `add_core_of`, `every_owned_state`, `every_state`, `set_capital`, `set_nationality`, `set_state_flag`, `set_variable`, `transfer_state` 항목이다. 이 문서의 명령별 Supported Scopes와 설명을 대조했으며, 설치 파일을 복사·수정하거나 게임을 새로 실행하지 않았다.

| 바뀌는 대상 | 함께 읽고 갱신할 곳 |
|---|---|
| 주 정의의 항목·중첩·자원·건물·승점 | S01/S02와 실제 주 파일. 슬롯·수치 배분을 바꿀 때는 [한국 주 분할 계획](../../HOK_KOREAN_STATE_SPLIT_PLAN.md)과 [프로빈스·수치 대응표](../../data/HOK_KOREAN_STATE_SPLIT_MAPPING.json)를 먼저 읽는다. |
| 프로빈스 소속·주 이름·분할 대응·지도 참조 | S02, [지리와 분할](geography-and-splits.md), [지도 개요](../map-data.md). 현재 지도에 참조 코드를 맞출 때는 [참조 정렬 계획](../../HOK_STATE_REFERENCE_ALIGNMENT_PLAN.md), 한국 남북도 대응을 다룰 때는 [분할 구현 기록](../../incidents/2026-11-07-korean-state-split-implementation.md)을 먼저 읽는다. |
| helper 입력 scope·반복문·국가/주 표식·변수 | S03과 [scope 개요](../domain-model.md), [소유와 이전](ownership-and-transfer.md). 호출자·대체 경로와 `PREV`의 의미를 다시 읽는다. |
| 생성국의 지도자 초기화·소속 이동 | S03의 해당 구간과 [지도자 구현 계약](../../HOK_KOREAN_DEMOCRATIC_SUPPORT_INTELLIGENCE_PLAN.md#21-shandong-weng-wenhao-leader-implementation)을 먼저 대조한다. 다른 주 처리와 무관하면 나머지 도표는 유지한다. |

실제 주/프로빈스 참조를 검토·변경하기 전에는 [주 참조 검토 스킬](../../../.agents/skills/hok-state-reference-review/SKILL.md)과 [변경 영향 검토 절차](../../HOK_CHANGE_COVERAGE_REVIEW.md)를 적용한다. 아키텍처 관계를 고칠 때는 [도표 유지 안내](../maintenance.md)의 기준·출처·확인 상태도 갱신한다.

| 처리 | 최초 문서 작성의 범위 |
|---|---|
| 수정 | 이 문서의 S01–S03과 소스 설명만 작성했다. |
| 의도적 유지 | 주·프로빈스·현지화·캐릭터 ID와 모든 게임 코드·지도·이력 파일, 기존 미커밋 작업을 보존한다. |
| 제외 | 최초 작성에서는 전체 지도 감사, 지도/게임플레이 수정, 검사 도구·렌더러·게임 실행·저장 실험을 수행하지 않았다. |
| 미확인 | 최초 작성 당시 Mermaid 실제 렌더링은 미확인이었다. 이번 이미지 후속은 State 목차의 별도 기록을 따른다. 현재 캠페인/UI/기존 저장의 주 상태와 모든 호출자의 scope는 이 읽기 설명으로 입증하지 않으며, 이전 실행 결과는 해당 구현 기록의 소스·조건을 따른다. |

기존 시험 PNG 4개의 정리 미결은 [아키텍처 목차](../README.md)의 기록대로 유지하며 이번에는 이동·삭제하지 않는다.

[State 목차](README.md) · [아키텍처 목차](../README.md) · [프로젝트 README](../../../README.md)
