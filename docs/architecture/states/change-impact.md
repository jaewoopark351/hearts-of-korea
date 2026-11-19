# State 변경 영향·기존 저장·건설 공간

기준: **2026-11-19 (Asia/Seoul)**, `feat/korean-focus-expansion-ai` / `0c19f58`와 현재 미커밋 소스. 이 문서는 현행 참조와 유지 계약을 설명하며 새 수리·지도 이관·게임 검증을 수행한 것이 아니다.

[State 목차](README.md) · [정의와 scope](definition-and-scope.md) · [지도와 분할](geography-and-splits.md) · [소유와 이전](ownership-and-transfer.md)

**이미지 후속:** PNG 미리보기를 누르면 SVG를 연다. 편집 원본은 아래 접힌 Mermaid 블록이며 SVG·PNG는 이 Markdown에서 생성하는 파생물이다. 최초 작성과 구분한 이번 이미지 생성·시각 확인은 [State 목차](README.md#image-render-followup)에 기록했다.

<a id="s10-state-consumers"></a>

## S10 · 주 하나를 바꿀 때 연결되는 소비자

화살표는 **조사해야 하는 참조·소비 관계**다. 한 기능이 아래 모든 파일을 반드시 사용한다는 뜻은 아니다. State ID의 단순 숫자 검색만으로는 iterator·scripted parameter·변수·event target을 통한 동적 대상을 찾을 수 없다.

[![S10 · 주 하나를 바꿀 때 연결되는 소비자](images/S10.dark.png)](images/S10.dark.svg)

<details>
<summary>Mermaid 편집 원본</summary>

```mermaid
---
config:
  theme: dark
---
flowchart LR
    State["State의 ID·소속·데이터·역할"] --> Identity["history/states · 이름·프로빈스·시작/날짜 이력"]
    State --> Map["map · 모델 배치·프로빈스 기반 연결"]
    State --> Politics["국가 관계 · 수도·소유/통제·core/claim"]
    State --> Content["중점·결정·이벤트·on_action"]
    State --> Shared["scripted trigger/effect · 지역 목록·매개변수"]
    State --> Persistence["주 flag/variable · 국가 체계 표식·기존 저장"]
    State --> Display["현지화·강조 대상·조건/효과 안내"]
    Content --> Phases["노출·가용·우회·유지·취소·완료·후속"]
    Shared --> Phases
    Phases --> Targets["조회 대상과 실제 지급/이전 대상 대조"]
    Targets --> Budget["범위·고정 보상 총량·DLC/국가 대안 구분"]
    Persistence --> Budget
    Display -.->|"사용자가 이해하는 지역과 대조"| Targets
    Map -.->|"Province 종류와 부모 State를 대조"| Targets
```

</details>

| 실제 접점 | 읽을 소스·유지 명세 | 구분할 내용 |
|---|---|---|
| 주별 국토개발 사업 | [결정 소스](../../../common/decisions/KOR_decision.txt), [공유 주 조건](../../../common/scripted_triggers/HOK_KOR_cndp_triggers.txt), [현행 사업 명세](../../HOK_KOREAN_CNDP_STATE_DEVELOPMENT_PLAN.md) | 표시·착수·취소·완료 재검사와 주 완료 표식을 함께 추적. 수도/공장 지급과 같은 명령으로 요약하지 않음 |
| 산둥 출범 | [이전 조건](../../../common/scripted_triggers/HOK_KOR_chinese_government_state_triggers.txt), [출범 효과](../../../common/scripted_effects/HOK_KOR_chinese_government_effects.txt) | 후보 집합·주 선택·원소유국 예산·최종 이전을 분리. [S07–S09](ownership-and-transfer.md)를 따름 |
| 중점·사건의 고정 대상 | [한국 중점](../../../common/national_focus/korea.txt), [한국 사건](../../../events/korea.txt), [지리 정렬 기록](../../HOK_STATE_REFERENCE_ALIGNMENT_PLAN.md) | 같은 지역을 뜻하는 조건·강조·이전·코어 목록의 차이를 설명. 과거 후보 표를 현재 결함으로 그대로 재사용하지 않음 |
| 국가 수도·시작 상태 | [한국 국가 이력](<../../../history/countries/KOR - Korea.txt>), [KCH 이력](<../../../history/countries/KCH - Korean China.txt>) | 수도가 요구하는 대상 종류와 Province의 부모 State를 대조. 날짜 이력과 실제 저장 상태를 분리 |
| 승점·프로빈스별 건물 | [주 정의](../../../history/states/), [정의와 scope](definition-and-scope.md) | Province 입력, 해당 주 소속, 고정 수량과 기존 배치를 각각 확인 |
| 화면·지역 이름 | [표시 자산 문서](../presentation-assets.md), [현지화 스킬](../../../.agents/skills/hok-localisation-review/SKILL.md) | ID·파일명·표시 키·활성 언어를 분리. 이름이 맞아도 대상 지리가 맞다는 증거는 아님 |

기존 ID를 유지한 쪽에만 보상을 남기는 정책, 양쪽 후속 주에 걸친 영토 조건 복구, 새 ID의 독립 사업 추가는 서로 다른 설계다. [주 분할 명세](../../HOK_KOREAN_STATE_SPLIT_PLAN.md)와 [현행 참조 정렬 명세](../../HOK_STATE_REFERENCE_ALIGNMENT_PLAN.md)의 기능별 근거를 읽고 판단한다. 유효한 ID라는 이유로 보상을 복제하거나 다른 나라의 코어를 새로 만들지 않는다.

<a id="s11-project-version-and-save"></a>

## S11 · 국가의 체계 버전과 주의 완료 표식

아래는 **현행 국토개발 사업의 대표 분기**다. 지도를 9주에서 15주로 바꾸는 저장 마이그레이션 절차가 아니다. 다이어그램의 새 13개·구형 7개는 기존 명세의 사업 집합이며, 각 결정의 중점 완료·개별 노출·가용 조건은 따로 적용된다.

[![S11 · 국가의 체계 버전과 주의 완료 표식](images/S11.dark.png)](images/S11.dark.svg)

<details>
<summary>Mermaid 편집 원본</summary>

```mermaid
---
config:
  theme: dark
---
flowchart TB
    Entry{"게임 진입 경로"}
    History["새 게임의 KOR 국가 이력"]
    Loaded["기존 저장의 국가·주 상태 복원"]
    SetVersion["국가 표식<br/>HOK_KOR_cndp_state_projects_v1 설정"]
    Version{"해당 국가 표식이 있는가?"}
    New["새 13개 주별 사업의 표시 경로"]
    Legacy["구형 7개 사업의 기존 ID·이력 경로"]
    StateFlag{"개별 대상 주의<br/>HOK_KOR_cndp_developed_v1?"}
    Done["해당 새 주별 사업 숨김"]
    Candidate["중점·노출·가용 조건 재평가"]
    Reward["완료 시 영토 조건 재확인<br/>그 주의 보상과 완료 표식 처리"]

    Entry -->|"새 게임"| History --> SetVersion --> Version
    Entry -->|"저장 로드"| Loaded --> Version
    Version -->|"예"| New --> StateFlag
    Version -->|"아니오"| Legacy
    StateFlag -->|"있음"| Done
    StateFlag -->|"없음"| Candidate
    Candidate -->|"실제 착수·기간 경과·완료 조건 만족"| Reward
    Reward --> StateFlag
```

</details>

현재 [국가 이력](<../../../history/countries/KOR - Korea.txt>)의 새 게임 표식과 [주별 territory trigger](../../../common/scripted_triggers/HOK_KOR_cndp_triggers.txt)의 주 완료 표식은 **소유 scope가 다르다**. 예를 들어 `HOK_KOR_cndp_jeollabuk_territory_trigger`는 국가의 버전 표식·비항복과 주 1082의 소유·완전 통제·미완료를 검사한다. [결정](../../../common/decisions/KOR_decision.txt)의 `HOK_KOR_cndp_develop_jeollabuk`는 이 조건을 착수·취소·완료에 재사용한다.

실제 소스의 완료 처리는 `remove_effect` 안의 재검사이며, 모든 `complete_effect`가 기간 종료 보상이라고 일반화하지 않는다. 취소에 완료 보상을 주는 경로로 그리지 않는다. 주 표식이 있다는 사실만으로 다른 주나 다른 버전의 사업까지 완료됐다고 추정하지 않는다.

기존 저장에는 새 country history 표식이 자동 소급되지 않는다는 계약으로 구형 7개 경로를 유지한다. 이는 구형 지도를 새 지도에 맞추거나 예전 보상을 새 주마다 다시 지급하는 지원이 아니다. 구형·신형 경로의 의도와 실제 검증 한계는 [국토개발 명세](../../HOK_KOREAN_CNDP_STATE_DEVELOPMENT_PLAN.md)와 [구현 기록](../../incidents/2026-11-08-korean-cndp-state-development.md)을 따른다.

<a id="s12-building-space"></a>

## S12 · 주 등급·추가 슬롯·공유 상한·유형별 상한

아래는 건설 가능성을 판단할 때 구분할 **입력과 제약의 관계도**다. 엔진의 반올림·보정 적용 순서를 복원한 정확한 산식은 아니다. 프로빈스의 항구·요새나 지도 모델 위치를 공장 공유 슬롯과 섞지 않는다.

[![S12 · 주 등급·추가 슬롯·공유 상한·유형별 상한](images/S12.dark.png)](images/S12.dark.svg)

<details>
<summary>Mermaid 편집 원본</summary>

```mermaid
---
config:
  theme: dark
---
flowchart LR
    Category["state_category<br/>범주별 기본 local_building_slots"] --> Space["주에서 해금되는 건설 공간의 입력"]
    Extra["명시적 추가 shared slots"] --> Space
    Modifiers["산업 기술·국가/지역 보정 등"] -.->|"적용 조건·계산은 별도 확인"| Space
    Space --> Evaluate["각 제약을 함께 평가"]
    SharedCap["설치 원본 MAX_SHARED_SLOTS = 25"] --> Evaluate
    Occupied["shares_slots 건물의 현재 점유"] --> Evaluate
    TypeCap["건물 유형별 state_max<br/>민공·군공·조선소 각각 20"] --> Evaluate
    Eligibility["유형별 해안·잠금·소유/통제 등 조건"] --> Evaluate
    Evaluate --> Query["free_building_slots 등 조회<br/>건물 유형·include_locked를 구분"]
    Query --> Feature["사업 가용 조건과 실제 보상 판단"]
    OtherBuildings["항구·요새 등 별도 건물 레벨"] -.->|"종류별 정의·Province/State 대상 확인"| Feature
```

</details>

이번에 읽은 설치 원본은 `C:\Program Files (x86)\Steam\steamapps\common\Hearts of Iron IV`의 메타데이터 `Operation Postern v1.19.5.0.7c6c (c184)`다. 아래는 **이 설치본의 설정값**이며 모든 모드 구성에서의 최종 값이나 수정 불가능한 하드코딩이라는 뜻이 아니다.

| 입력·제약 | 읽은 근거 | 해석 |
|---|---|---|
| 기본 범주 슬롯 | 설치 `common/state_category/town.txt`, `large_town.txt`, `city.txt` | `local_building_slots`는 각각 4·5·6. 범주를 올리는 효과와 명시적 추가 슬롯은 다름 |
| 공유 상한 | 설치 `common/defines/00_defines.lua`의 `MAX_SHARED_SLOTS = 25` | 해당 설정의 상한. 주 개수를 늘려도 이 주별 설정 자체가 사라지지 않음 |
| 유형별 상한 | 설치 `common/buildings/00_buildings.txt`의 `industrial_complex`·`arms_factory`·`dockyard` | 각각 `shares_slots = yes`, `state_max = 20`. 공유 25와 종류별 20을 같은 수치로 합치지 않음 |
| HOK의 사업별 선택 | [국토개발 결정](../../../common/decisions/KOR_decision.txt), [CNDP trigger](../../../common/scripted_triggers/HOK_KOR_cndp_triggers.txt) | 낮은 알려진 범주만 올리는 조건, 영구 추가 슬롯, 유형별 여력의 보수적 조회를 구분 |
| 상세 의도·한계 | [주 분할의 슬롯 설명](../../HOK_KOREAN_STATE_SPLIT_PLAN.md), [현행 사업 명세](../../HOK_KOREAN_CNDP_STATE_DEVELOPMENT_PLAN.md) | 해금 공간 증가가 즉시 공장 지급이나 정확한 빈 공유 슬롯 수를 뜻하지 않음 |

HOK 소스에서는 `common/buildings/02_landmark_buildings_HoK.txt`가 별도 랜드마크를 정의한다. 위 공장 세 유형·범주·상한을 현재 선택된 외부 모드까지 전수 대조한 것은 아니다. 현재 플레이셋과 과거 검증 구성은 [로드 문서](../load-and-lifecycle.md)처럼 시점을 구분한다.

현행 CNDP의 일부 부지 전용 사업은 최소 한 유형의 확장 여력이 확인될 때만 허용하는 보수적 판정을 쓴다. 이 조회를 엔진 전체의 정확한 빈 공유 슬롯 getter로 설명하지 않는다. `include_locked`·유형 상한 때문에 차단될 수 있는 구체적인 범위는 위 사업 명세를 따른다. 이 문서에서 건설·초과 지급·실제 UI 상한을 새로 시험하지 않았다.

## 수정할 때의 읽기 순서와 범위

1. State·Province·전략 지역·현지화 키 중 무엇을 바꾸는지 먼저 판별한다. 파일명·설명·숫자 일치만으로 대상을 고르지 않는다.
2. 해당 주 정의와 실제 Province 소속을 읽고 S10의 관련 소비자를 추적한다. 고정 ID와 동적 집합·iterator·매개변수를 함께 본다.
3. 진입·표시·가용·취소·완료·후속의 의도 대상과 실제 대상을 대응시킨다. 고정 보상 총량과 지역 범위는 따로 결정한다.
4. State ID·주 구성·완료 표식·사업 ID가 바뀌면 S11의 새 게임/기존 저장 경로를 분리한다. 자동 마이그레이션을 가정하지 않는다.
5. 슬롯·범주를 바꾸면 S12의 서로 다른 제한을 확인한다. 원본 값·외부 재정의·소스 확인·실제 엔진 관측을 구분한다.
6. 승인된 모드에서만 검증한다. 문서 작업이면 근거를 읽고 미확인을 기록하며 게임·테스트로 확장하지 않는다.

| 처리 | 최초 문서 작성의 범위 |
|---|---|
| 수정 | S10–S12와 근거·갱신 기준을 새 문서로 작성 |
| 의도적 유지 | 모든 지도·게임 코드·이력·표시·설정과 기존 ID·구 저장 분기 |
| 제외 | 전수 참조 감사, 실제 지도 이관·보상 조정·저장 마이그레이션·실행/렌더링·도구 제작 |
| 미확인 | 모든 활성 모드의 최종 상한, 전체 지역의 실제 건설 여력·진행·UI·저장 호환 |

[주 참조 스킬](../../../.agents/skills/hok-state-reference-review/SKILL.md) · [변경 영향 절차](../../HOK_CHANGE_COVERAGE_REVIEW.md) · [전체 다이어그램 갱신 안내](../maintenance.md) · [프로젝트 README](../../../README.md)
