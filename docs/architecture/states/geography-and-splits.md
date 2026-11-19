# STATE의 지리 소속과 한국 주 분할

[STATE 상세 색인](README.md) · [전체 구조도](../README.md) · [프로젝트 README](../../../README.md)

기준일: **2026-11-19 (Asia/Seoul)**. 브랜치 `feat/korean-focus-expansion-ai`, HEAD `0c19f58fa7a9ff898196dcdbe46edfd0ad5fdbbc`와 **기존 미커밋 변경을 포함한 현재 작업 소스**를 읽어 작성했다. 최초 작성은 현재 파일의 관계와 과거 분할 대응을 설명한 문서 작업이며, 지도·게임·렌더러·검사 스크립트를 실행한 결과가 아니었다.

**이미지 후속:** PNG 미리보기를 누르면 SVG를 연다. 편집 원본은 아래 접힌 Mermaid 블록이며 SVG·PNG는 이 Markdown에서 생성하는 파생물이다. 최초 작성과 구분한 이번 이미지 생성·시각 확인은 [State 목차](README.md#image-render-followup)에 기록했다.

프로빈스·STATE·전략 지역의 ID는 별개다. 아래 화살표는 각 그림에 적힌 정의·소속·검토 관계이며 객체지향 상속이나 엔진의 효과 실행 순서를 뜻하지 않는다. 개요는 [기존 지도 구조도 D09·D10](../map-data.md)을 함께 본다.

<a id="s04-province-state-region"></a>

## S04. 프로빈스의 정체성과 두 지리 소속

프로빈스 색상과 ID의 대응, 주의 프로빈스 묶음, 전략 지역의 프로빈스 묶음은 서로 연결되지만 다른 데이터다. **STATE → 전략 지역이라는 단일 부모 계층은 없다.** 양쪽의 `provinces` 목록을 프로빈스 ID로 각각 대조한다.

[![S04 · 프로빈스의 정체성과 두 지리 소속](images/S04.dark.png)](images/S04.dark.svg)

<details>
<summary>Mermaid 편집 원본</summary>

```mermaid
---
config:
  theme: dark
---
flowchart LR
    S04_BITMAP["provinces.bmp · 픽셀 RGB"] -->|"RGB 대응"| S04_DEFINITION["definition.csv · 프로빈스 ID·RGB·속성"]
    S04_DEFINITION -->|"ID 정의"| S04_PROVINCE["프로빈스 ID"]
    S04_STATE["history/states · STATE 정의"] -->|"provinces 목록에 포함"| S04_PROVINCE
    S04_REGION["map/strategicregions · 전략 지역"] -->|"독립된 provinces 목록에 포함"| S04_PROVINCE
    S04_RAIL["railways.txt · 철도 경로"] -->|"프로빈스 ID 열 참조"| S04_PROVINCE
    S04_SUPPLY["supply_nodes.txt · 보급 거점"] -->|"거점 프로빈스 ID 참조"| S04_PROVINCE
    S04_HISTORY["주 history의 건물·승점"] -->|"주 단위 건물 레벨"| S04_STATE
    S04_HISTORY -->|"프로빈스 지정 건물·승점 ID"| S04_PROVINCE
    S04_POSITIONS["map/buildings.txt · 표시 배치"] -->|"첫 필드는 STATE ID"| S04_STATE
    S04_POSITIONS -.->|"배치 좌표가 속한 지역 대조"| S04_PROVINCE
```

</details>

| 읽을 대상 | 입력의 종류와 주의점 |
|---|---|
| [definition.csv](../../../map/definition.csv)와 [provinces.bmp](../../../map/provinces.bmp) | ID와 RGB·프로빈스 속성, 지도 픽셀을 대응시킨다. 주의 표시명 키나 건물 개수를 정의하는 파일은 아니다. |
| [STATE 1083](<../../../history/states/1083 - Hwanghae.txt>)와 [전략 지역 186](../../../map/strategicregions/186-Korea.txt) | 각자의 `provinces` 목록이 프로빈스를 참조한다. STATE ID와 전략 지역 ID를 같은 종류로 검색·치환하지 않는다. |
| [railways.txt](../../../map/railways.txt)·[supply_nodes.txt](../../../map/supply_nodes.txt) | 철도 경로와 보급 거점의 프로빈스 ID를 사용한다. 주가 늘었다는 이유만으로 새 STATE ID를 이 목록에 넣지 않는다. |
| [경상남도 이력](<../../../history/states/1086 - Gyeongsangnam.txt>) | `industrial_complex`·`dockyard`·`air_base` 같은 주 단위 건물과, `4056 = { naval_base = … }` 같은 프로빈스 지정 건물을 구분한다. 같은 파일의 `victory_points`도 프로빈스 ID·승점 쌍이다. |
| [map/buildings.txt](../../../map/buildings.txt) | 첫 필드는 STATE ID이고 뒤에는 건물 종류·배치 좌표 등이 이어진다. 이 좌표를 프로빈스 ID로 해석하지 않는다. 건물의 지도상 표시 배치와 `history.buildings`의 실제 건물 레벨도 별개다. |

작은 실례로, `definition.csv`의 **프로빈스 1003**은 RGB `5;9;185`로 정의되고, 현재 **STATE 1083**과 **전략 지역 186**의 목록에 각각 포함된다. STATE 1083의 표시 키는 `HOK_KOR_STATE_1083`이며, 그 주의 승점 항목은 또 다른 프로빈스 `13438`을 사용한다. `1003`·`1083`·`186`·`13438`을 같은 번호로 맞추는 관계가 아니다. 이는 위 파일의 읽기 사례이며 비트맵 경계·보급 연결·실제 화면을 새로 검증한 결과는 아니다.

<a id="s05-korean-split-map"></a>

## S05. 확정된 한국 9주 → 15주 대응

기준은 [한국 주 분할 계획](../../HOK_KOREAN_STATE_SPLIT_PLAN.md)이 가리키는 [확정 대응 JSON](../../data/HOK_KOREAN_STATE_SPLIT_MAPPING.json)이다. JSON의 기록일은 **2026-11-07**, 기준 소스 커밋은 `0d73d49726abbfa435c73f1bf8cc24d4a5af014b`, 적용 정책은 `new-game-only; no backward-save migration`이다. 초기 계획의 “유지 ID 미정” 문구를 최종 적용 상태로 읽지 않는다. 아래는 그 확정 대응과 현재 파일의 연결이며, 과거 실행 결과를 11월 19일에 재시험했다는 뜻이 아니다.

실선은 분할 전 ID와 후속 ID의 대응이다. **여섯 기존 ID를 한 후속 주에 남기고 다른 후속 주 여섯 곳에만 1086–1091을 부여했다.** 기존 ID를 항상 북도 또는 남도에 남긴 규칙이 아니다.

[![S05 · 확정된 한국 9주에서 15주 대응](images/S05.dark.png)](images/S05.dark.svg)

<details>
<summary>Mermaid 편집 원본</summary>

```mermaid
---
config:
  theme: dark
---
flowchart LR
    subgraph S05_SPLIT["분할한 여섯 도 · 후속 열두 주"]
        S05_OLD_1030["이전 경상 1030"] -->|"기존 ID 유지"| S05_NEW_1030["경상북도 1030"]
        S05_OLD_1030 -->|"새 ID"| S05_NEW_1086["경상남도 1086"]
        S05_OLD_1031["이전 충청 1031"] -->|"기존 ID 유지"| S05_NEW_1031["충청남도 1031"]
        S05_OLD_1031 -->|"새 ID"| S05_NEW_1087["충청북도 1087"]
        S05_OLD_1082["이전 전라 1082"] -->|"기존 ID 유지"| S05_NEW_1082["전라북도 1082"]
        S05_OLD_1082 -->|"새 ID"| S05_NEW_1088["전라남도 1088"]
        S05_OLD_527["이전 평안 527"] -->|"기존 ID 유지"| S05_NEW_527["평안남도 527"]
        S05_OLD_527 -->|"새 ID"| S05_NEW_1089["평안북도 1089"]
        S05_OLD_1028["이전 함경 1028"] -->|"기존 ID 유지"| S05_NEW_1028["함경남도 1028"]
        S05_OLD_1028 -->|"새 ID"| S05_NEW_1090["함경북도 1090"]
        S05_OLD_1083["이전 황해 1083"] -->|"기존 ID 유지"| S05_NEW_1083["황해남도 1083"]
        S05_OLD_1083 -->|"새 ID"| S05_NEW_1091["황해북도 1091"]
    end
    subgraph S05_KEEP["분할하지 않은 세 주"]
        S05_OLD_525["이전 경기 525"] -->|"유지"| S05_NEW_525["경기 525"]
        S05_OLD_1029["이전 강원 1029"] -->|"유지"| S05_NEW_1029["강원 1029"]
        S05_OLD_1084["이전 제주 1084"] -->|"유지"| S05_NEW_1084["제주 1084"]
    end
```

</details>

분할된 열두 후속 주는 모두 **`HOK_KOR_STATE_<id>`** 표시 키를 사용한다. 기존 `STATE_<id>` 현지화 정의는 호환 참조용 별칭으로 보존한다. 전체 프로빈스·인구·자원·건물·날짜별 소유/통제·수치 배분은 JSON을 원본 대장으로 두고 이 페이지에 복제하지 않는다.

| 이전 도 | 기존 ID를 유지한 현재 파일·표시 키 | 새 ID의 현재 파일·표시 키 |
|---|---|---|
| 경상 | [1030 경상북도](<../../../history/states/1030 - Gyeongsang.txt>) · `HOK_KOR_STATE_1030` | [1086 경상남도](<../../../history/states/1086 - Gyeongsangnam.txt>) · `HOK_KOR_STATE_1086` |
| 충청 | [1031 충청남도](<../../../history/states/1031 - Chungcheong Jeolla.txt>) · `HOK_KOR_STATE_1031` | [1087 충청북도](<../../../history/states/1087 - Chungcheongbuk.txt>) · `HOK_KOR_STATE_1087` |
| 전라 | [1082 전라북도](<../../../history/states/1082 - Jeolla.txt>) · `HOK_KOR_STATE_1082` | [1088 전라남도](<../../../history/states/1088 - Jeollanam.txt>) · `HOK_KOR_STATE_1088` |
| 평안 | [527 평안남도](<../../../history/states/527-North Korea.txt>) · `HOK_KOR_STATE_527` | [1089 평안북도](<../../../history/states/1089 - Pyeonganbuk.txt>) · `HOK_KOR_STATE_1089` |
| 함경 | [1028 함경남도](<../../../history/states/1028 - Hamgyong.txt>) · `HOK_KOR_STATE_1028` | [1090 함경북도](<../../../history/states/1090 - Hamgyeongbuk.txt>) · `HOK_KOR_STATE_1090` |
| 황해 | [1083 황해남도](<../../../history/states/1083 - Hwanghae.txt>) · `HOK_KOR_STATE_1083` | [1091 황해북도](<../../../history/states/1091 - Hwanghaebuk.txt>) · `HOK_KOR_STATE_1091` |

이 표의 범위는 분할 계획의 한국 9→15주다. [쓰시마 1085](<../../../history/states/1085 - Tsushima.txt>)는 별도 주이며 기존 `STATE_1088` 이름 키를 계속 사용한다. 새 전라남도 STATE 1088의 이름은 `HOK_KOR_STATE_1088`이므로 두 키를 혼동하거나 쓰시마를 재번호하지 않는다.

JSON의 `province_policy`는 **기존 프로빈스와 geometry를 유지한 재배정**을 기록한다. 이는 이 분할의 정책이다. 앞으로 STATE를 바꾸는 모든 작업에서 프로빈스 번호·색상·경계가 자동 보존된다는 일반 규칙은 아니다. 새 프로빈스나 픽셀 경계·인접을 변경하는 작업은 별도 지도 영향 범위를 가진다.

<a id="s06-reference-migration"></a>

## S06. 변경 전에 확인할 이관 영향

이 그림은 **검토할 참조의 갈래**이며 게임이 실행하는 분기문이 아니다. 기존 도 전체를 뜻한 조건, 특정 도시·항구에 주던 보상, 기존 저장용 분기를 먼저 구분한다. ID가 존재한다는 이유만으로 모든 옛 참조를 남기거나 모든 호출에 두 후속 ID를 넣지 않는다.

[![S06 · 변경 전에 확인할 이관 영향](images/S06.dark.png)](images/S06.dark.svg)

<details>
<summary>Mermaid 편집 원본</summary>

```mermaid
---
config:
  theme: dark
---
flowchart TD
    S06_SCOPE["변경 STATE·기대 지리 범위·보존 의도"] --> S06_KIND{"기존 프로빈스 재묶음만인가?"}
    S06_KIND -->|"재배정 범위"| S06_MEMBERS["후속 주의 프로빈스 집합·현재 부모"]
    S06_KIND -->|"새 프로빈스·경계·RGB도 변경"| S06_TOPOLOGY["정의·비트맵·인접·해안·배치까지 범위 확대"]
    S06_TOPOLOGY -->|"변경 뒤 프로빈스 집합·부모 확정"| S06_MEMBERS
    S06_TOPOLOGY -->|"변경된 ID·위치를 대조"| S06_PROVINCE_REFS["승점·항구·요새·표시 좌표·철도·보급 참조"]
    S06_MEMBERS -->|"새 부모와 독립 목록 대조"| S06_PROVINCE_REFS
    S06_MEMBERS -->|"직접·공유 호출자 추적"| S06_CALLERS["중점·결정·사건·on_action·helper·AI"]
    S06_CALLERS -->|"전체 도 조건과 단일 거점 보상 분리"| S06_REWARDS["고정 총량·비용·기간·취소·대체 경로 보존"]
    S06_MEMBERS -->|"주 단위 값·날짜 이력"| S06_STATE_DATA["소유·통제·핵심주·자원·건물·변수/표식"]
    S06_STATE_DATA -->|"건설 공간의 입력과 제한 분리"| S06_CAPACITY["카테고리 기본 슬롯·추가 슬롯·기술/보정·상한"]
    S06_CALLERS -->|"국가 actor와 조건을 별도 추적"| S06_COUNTRY["국가의 세력·종속·해방·합병 관계"]
    S06_PROVINCE_REFS --> S06_LEDGER["수정·의도적 유지·제외·미확인과 근거 기록"]
    S06_REWARDS --> S06_LEDGER
    S06_CAPACITY --> S06_LEDGER
    S06_COUNTRY --> S06_LEDGER
```

</details>

| 영향 갈래 | 실제 소스에서 확인할 관계 |
|---|---|
| 프로빈스 지정 보상 | 경상남도 파일의 프로빈스 `4056`처럼, 승점·항구·프로빈스 건물은 해당 프로빈스의 현재 부모 주 아래인지 확인한다. 프로빈스가 그대로여도 주 wrapper는 바뀔 수 있다. |
| 지도상 위치·보급 | `map/buildings.txt`의 부모 STATE와 위치, 철도·보급·전략 지역의 독립 프로빈스 참조를 대조한다. 현재 한국 분할에서는 주 수 증가만을 이유로 이 프로빈스 참조를 바꾸지 않는 정책을 기록했다. 실제 연결성·표시의 검증은 별개다. |
| 주 단위 보상과 공간 | `state_category`가 가리키는 카테고리의 `local_building_slots`, `add_extra_state_shared_building_slots`, 기술·국가 보정, 전역 공유 상한과 건물 유형별 상한을 따로 읽는다. 카테고리 변경·슬롯 추가·공장 레벨 추가는 같은 효과가 아니다. 이 도표는 최종 가용 슬롯의 계산식이나 수치를 제시하지 않는다. |
| 시작·날짜별 총량 | 인구·자원·공장·공군기지·항구·승점의 기존 총량과 배분 의도를 확인한다. 양 후속 주에 기존 보상 전체를 복제하지 않는다. 한국 분할은 기반시설 레벨을 양쪽에 유지한 선택도 별도로 기록했으므로 모든 주별 레벨 합이 보존된다고 요약하지 않는다. |
| 조건·후속·저장 | 전체 도 소유/통제 조건, 지역 강조, 지급 대상, 취소, 마지막 주·해방·내전·기존 저장 분기를 함께 추적한다. 이미 개편된 남북도별 사업은 각 현행 명세를 읽고 초기 도 단위 설계와 구분한다. |
| 국가 scope | 세력·종속 관계는 STATE의 소속 필드가 아니다. 영토 변경과 연결된 국가의 존재·actor·조건을 읽되 새 주마다 세력·외교 보상을 복제하지 않는다. |

주 카테고리 정의는 현재 설치본 `common/state_category/`, 공유 상한은 `common/defines/00_defines.lua`, 건물 유형 설정은 `common/buildings/00_buildings.txt`가 원본 대조 대상이다. 실제 슬롯 값과 분할 당시 수치·검증 조건은 [분할 계획](../../HOK_KOREAN_STATE_SPLIT_PLAN.md)과 [분할 구현 기록](../../incidents/2026-11-07-korean-state-split-implementation.md)을 따른다. 이 페이지에서 상한을 재설계하거나 모든 건물의 수용량을 감사하지 않았다.

## 근거와 갱신 기준

| 관계를 바꿀 때 | 함께 읽고 갱신할 근거 |
|---|---|
| S04의 ID·소속·위치 | [definition.csv](../../../map/definition.csv), [STATE 1083](<../../../history/states/1083 - Hwanghae.txt>), [전략 지역 186](../../../map/strategicregions/186-Korea.txt), [표시 배치](../../../map/buildings.txt), [철도](../../../map/railways.txt), [보급](../../../map/supply_nodes.txt) |
| S05의 기존·신규 ID와 표시 키 | [확정 대응 JSON](../../data/HOK_KOREAN_STATE_SPLIT_MAPPING.json), 위 현재 주 파일, [한국어 표시 키](../../../localisation/korean/HOK_KOR_state_split_l_korean.yml)와 [paired English 채널](../../../localisation/english/HOK_KOR_state_split_l_english.yml) |
| S06의 조건·보상·사용처 | [한국 중점](../../../common/national_focus/korea.txt), [한국 결정](../../../common/decisions/KOR_decision.txt), [한국 사건](../../../events/korea.txt), [연구망 공유 효과](../../../common/scripted_effects/HOK_KOR_research_network_effects.txt), [현행 지도 참조 정렬 계획](../../HOK_STATE_REFERENCE_ALIGNMENT_PLAN.md) |
| 분할 뒤 국토개발·공업 투자 조건 | [국토개발 개편 명세](../../HOK_KOREAN_CNDP_STATE_DEVELOPMENT_PLAN.md), [분할 계획의 후속 적용 기록](../../HOK_KOREAN_STATE_SPLIT_PLAN.md) |
| 영향 범위와 기록 방식 | [주 참조 스킬](../../../.agents/skills/hok-state-reference-review/SKILL.md), [변경 영향 검토 절차](../../HOK_CHANGE_COVERAGE_REVIEW.md), [구조도 갱신 안내](../maintenance.md) |

S04는 지리 데이터의 종류·소속이 바뀔 때, S05는 확정 대응·표시 키·관련 주 파일이 바뀔 때, S06은 지리 참조의 의미·호출·보상/저장 정책이 바뀔 때 갱신한다. 수치만 바뀌어 관계가 같다면 해당 명세를 갱신하고 도표는 의도적으로 유지한 이유를 남긴다.

최초 작성은 이 문서의 세 도표와 소스 연결뿐이었다. 그때 전역 지도 감사·새 분할 적용·구형 저장 마이그레이션·게임/테스트/렌더러 실행은 수행하지 않았다. 이번 이미지 후속도 Mermaid의 관계·숫자와 게임 파일·기존 ID를 바꾸지 않으며 생성·렌더 확인은 State 목차에 따로 기록한다. 이전 분할의 실행·화면·저장 한계는 해당 날짜의 구현 기록에 남겨 두고 문서 이미지 생성으로 재검증 완료 처리하지 않는다.
