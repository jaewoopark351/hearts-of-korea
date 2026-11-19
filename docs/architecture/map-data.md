# 지도 데이터와 국가 관계

[구조도 색인](README.md) · [저장소 README](../../README.md)

기준일: **2026-11-19 (Asia/Seoul)**. 브랜치 `feat/korean-focus-expansion-ai`, HEAD `0c19f58fa7a9ff898196dcdbe46edfd0ad5fdbbc`와 **기존 미커밋 변경을 포함한 현재 작업 파일**을 기준으로 작성했다. HEAD만으로 아래 도표를 재현할 수 있다는 뜻은 아니다.

이 문서는 지도 파일의 데이터 관계를 설명한다. 프로빈스·주·전략 지역은 서로 다른 ID 공간이며, 연결선은 표시한 소속·참조 관계다. 클래스 상속이나 게임의 실행 순서를 표현하지 않는다.

**[State 전용 상세 도표 S01–S12](states/README.md)**에서는 주 데이터의 객체 관계와 scope, 한국 9→15주 분할, 소유·통제·영토 이전, 변경 영향·저장·건설 슬롯을 따로 설명한다. 아래 D09/D10은 전체 지도를 읽는 개요로 유지한다.

<a id="map-membership"></a>

## D09. 프로빈스의 두 소속과 지도 참조

주는 `history/states/`의 `provinces` 목록으로, 전략 지역은 `map/strategicregions/`의 별도 `provinces` 목록으로 프로빈스를 묶는다. **주가 전략 지역의 자식인 계층으로 표현하지 않는다.** 두 묶음은 프로빈스 ID를 통해 대조한다.

```mermaid
---
config:
  theme: dark
---
flowchart LR
    D09_BITMAP["map/provinces.bmp · 지도 색상"] -->|"RGB 대응"| D09_DEFINITION["map/definition.csv · ID와 RGB·속성"]
    D09_DEFINITION -->|"ID 정의"| D09_PROVINCE["프로빈스 ID"]
    D09_STATE["history/states · 주 정의"] -->|"provinces 목록에 포함"| D09_PROVINCE
    D09_REGION["map/strategicregions · 전략 지역 정의"] -->|"별도 provinces 목록에 포함"| D09_PROVINCE
    D09_RAILWAYS["map/railways.txt · 철도 경로"] -->|"프로빈스 ID 참조"| D09_PROVINCE
    D09_SUPPLY["map/supply_nodes.txt · 보급 거점"] -->|"프로빈스 ID 참조"| D09_PROVINCE
    D09_STATE -.->|"name 값이 표시 키를 참조"| D09_STATE_NAME["주의 현지화 키"]
```

현재 파일의 작은 대조 사례는 다음과 같다.

| 대상 | 읽은 소스와 관계 |
|---|---|
| 프로빈스 `1003` | [definition.csv](../../map/definition.csv)의 해당 행은 RGB `5;9;185`, `land`, 해안 여부 `true`, 지형 `plains`를 기록한다. 비트맵의 실제 픽셀 경계는 이 문서에서 재검사하지 않았다. |
| 주 `1083` | [황해남도 주 정의](<../../history/states/1083 - Hwanghae.txt>)의 `provinces`에 `1003`이 포함된다. 표시 키는 `HOK_KOR_STATE_1083`이다. |
| 전략 지역 `186` | [한반도 전략 지역](../../map/strategicregions/186-Korea.txt)의 독립된 `provinces` 목록에도 `1003`이 포함된다. |
| 주 표시명 | [한국어 주 이름](../../localisation/korean/HOK_KOR_state_split_l_korean.yml)과 [레거시 English 채널](../../localisation/english/HOK_KOR_state_split_l_english.yml)은 같은 키를 “황해남도”로 정의한다. 표시 경로는 [D11](presentation-assets.md#localisation-path)을 따른다. |

프로빈스 ID `1003`, 주 ID `1083`, 전략 지역 ID `186`, 표시 키의 숫자를 같은 번호로 맞추는 작업은 이 관계에서 도출되지 않는다. 철도·보급 파일의 연결은 ID 참조의 종류를 보여 주며, 예시 프로빈스 `1003`이 반드시 보급 거점이라는 뜻은 아니다.

<a id="political-relations"></a>

## D10. 소유·통제·핵심주는 별개 관계

아래 A·B·C는 관계를 구분하는 예시 국가다. 실제 캠페인의 국가 상태를 나타내지 않는다. 주의 대표 통제국을 조회하는 조건과, 그 주의 모든 프로빈스가 한 국가의 통제 아래 있는지 검사하는 조건도 구분한다.

```mermaid
---
config:
  theme: dark
---
flowchart LR
    D10_STATE["하나의 주"] -->|"owner · is_owned_by"| D10_OWNER["국가 A · 소유 관계"]
    D10_STATE -->|"controller · is_controlled_by"| D10_CONTROLLER["국가 B · 주 통제 관계"]
    D10_STATE -->|"add_core_of · 복수 관계 가능"| D10_CORE["국가 C 등 · 핵심주 관계"]
    D10_STATE -->|"provinces 목록"| D10_PROVINCES["주의 개별 프로빈스"]
    D10_PROVINCES -->|"혼합 점령 여부가 중요"| D10_FULL["is_fully_controlled_by · 완전 통제 검사"]
    D10_CONTROLLER -->|"검사할 통제국"| D10_FULL
    D10_TRANSFER["산둥 정부의 주 이전 적격 트리거"] -->|"소유국 자격을 별도 검사"| D10_OWNER
    D10_TRANSFER -->|"통제국 자격을 별도 검사"| D10_CONTROLLER
    D10_TRANSFER -->|"완전 통제를 추가 요구"| D10_FULL
    D10_TRANSFER -->|"별도 범위·보호 조건"| D10_GEOGRAPHY["본토 집합 · 한국·일본 측 보호"]
```

현재 [산둥 주 이전 트리거](../../common/scripted_triggers/HOK_KOR_chinese_government_state_triggers.txt)의 `HOK_KOR_chinese_government_can_transfer_state`는 본토 여부, 한국 소유/통제 제외, `is_fully_controlled_by = CONTROLLER`, 소유국·통제국 각각의 donor 자격을 함께 확인한다. 핵심주 보유만으로 이전을 허용하지 않는다. [출범 효과](../../common/scripted_effects/HOK_KOR_chinese_government_effects.txt)도 핵심주 부여와 실제 `transfer_state`를 별도 처리한다.

주 `1083`의 이력에는 최초 `owner = KOR`·`add_core_of = KOR`와 `1939.3.14`의 `owner = JAP`·`controller = JAP`가 따로 적혀 있다. 이는 소스의 날짜별 명령을 읽은 사례이며, 특정 북마크나 저장에서의 실제 상태를 새로 실행해 관측한 결과가 아니다.

## 주요 소스와 읽을 조건

| 확인할 내용 | 소스 |
|---|---|
| 색상·ID·지형의 대응 | [provinces.bmp](../../map/provinces.bmp), [definition.csv](../../map/definition.csv) |
| 주와 전략 지역의 독립된 구성 사례 | [주 1083](<../../history/states/1083 - Hwanghae.txt>), [전략 지역 186](../../map/strategicregions/186-Korea.txt) |
| 지도에 연결된 보급 참조 | [railways.txt](../../map/railways.txt), [supply_nodes.txt](../../map/supply_nodes.txt) |
| 현재 산둥의 지리·소유·통제 조건 | [주 트리거](../../common/scripted_triggers/HOK_KOR_chinese_government_state_triggers.txt), [출범 효과](../../common/scripted_effects/HOK_KOR_chinese_government_effects.txt) |
| 산둥의 지리 목록·출처를 바꿀 때 | [유지되는 지리 대장](../data/HOK_KOREAN_CHINESE_GOVERNMENT_STATE_GROUPS.json). 이 JSON은 문서용 대장이며 엔진이 읽는 주 정의가 아니다. |
| 주/프로빈스 참조를 검토·변경할 때 | [주 참조 스킬](../../.agents/skills/hok-state-reference-review/SKILL.md), [변경 영향 검토 절차](../HOK_CHANGE_COVERAGE_REVIEW.md) |
| 분할 전후 대응과 수리 이력을 비교할 때 | [현행 지도 참조 정렬 계획](../HOK_STATE_REFERENCE_ALIGNMENT_PLAN.md), [한국 주 분할 계획](../HOK_KOREAN_STATE_SPLIT_PLAN.md) |

## 갱신 기준과 범위

- 프로빈스 소속, 전략 지역 목록, 지도 색상/ID, 철도·보급 참조를 바꾸면 **D09와 사례 표**를 함께 대조한다. 한 파일의 유효 ID 확인을 전체 지도 무결성 검사로 확대하지 않는다.
- 소유·통제·핵심주 처리나 공용 이전 트리거를 바꾸면 **D10과 해당 기능의 명세·사용처**를 갱신한다. 주 이전과 핵심주 부여를 같은 효과로 요약하지 않는다.
- 날짜·브랜치·HEAD·미커밋 변경 포함 여부를 갱신하고, 기존 실행 결과는 그 결과의 소스·조건을 유지 기록에 남긴다. 도표 변경만으로 엔진 검증 상태를 바꾸지 않는다.

| 처리 | 이 문서의 범위 |
|---|---|
| 수정 | 현재 소스 관계를 설명하는 두 Mermaid 도표와 읽기 사례를 문서화했다. |
| 의도적 유지 | 모든 지도·이력·게임플레이 파일과 기존 ID를 그대로 참조한다. |
| 제외 | 지도 수정, 전체 ID/경계 감사, 테스트·게임 실행·정리·업로드는 이 문서 작업에 포함하지 않는다. |
| 미확인 | 도표만으로 전체 지도의 분할 일관성·실제 통제·효과 실행·저장 호환성을 판정하지 않는다. 기존 검증은 해당 기능의 실행 기록을 따른다. |
