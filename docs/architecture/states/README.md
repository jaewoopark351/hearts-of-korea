# State 전용 구조도와 변경 안내

HOI4의 **주(State)**를 별도로 자세히 보는 문서 묶음이다. 프로그램의 상태 머신이라는 뜻의 state와 구분한다. 클래스 모양은 데이터·관계의 개념 표기이며 실제 엔진의 C++ 클래스를 복원한 것은 아니다.

기준: **2026-11-19 (Asia/Seoul)**, `feat/korean-focus-expansion-ai` / `0c19f58fa7a9ff898196dcdbe46edfd0ad5fdbbc`와 당시 미커밋 소스. 상태는 **현행 소스·유지 명세의 읽기 설명**이다. 최초 도표 작성에서는 지도·게임 코드·에셋·설정을 바꾸거나 게임·검사기·렌더러를 실행하지 않았다. 이번 후속의 파생 이미지 제공·렌더 확인은 아래에 별도 기록한다.

## 상세 도표 목차

| 질문 | 문서·도면 | 먼저 읽을 때 |
|---|---|---|
| State는 어떤 데이터를 가지고 무엇과 연결되는가 | [정의와 scope · S01–S03](definition-and-scope.md) | 주 파일 필드·건물·승점·수도·주 scope를 다룰 때 |
| Province와 State·전략 지역·보급망은 어떻게 연결되는가 | [지도와 한국 주 분할 · S04–S06](geography-and-splits.md) | 프로빈스 소속·지도 데이터·한국 15주 대응을 다룰 때 |
| 소유·통제·핵심주와 영토 이전은 어떻게 다른가 | [국가 관계와 이전 · S07–S09](ownership-and-transfer.md) | 통제 조건·이전·동적 생성국·원국 소멸을 다룰 때 |
| 어떤 코드를 함께 확인하고 구 저장·슬롯을 어떻게 구분하는가 | [변경 영향·저장·건설 공간 · S10–S12](change-impact.md) | 주 변경의 영향 범위·사업 완료 이력·건설 슬롯을 다룰 때 |

기존의 간단한 [지도 개요 D09/D10](../map-data.md), [도메인 D03/D04](../domain-model.md)는 전체 구조를 읽는 입구로 유지한다. 이 상세 묶음은 그 도표들을 삭제·재번호화하지 않고 연결한다. 개별 도표와 소스 링크는 위 문서 안에서 찾을 수 있다.

<a id="image-render-followup"></a>

## 이미지 미리보기와 전체 갤러리

[S01–S12 전체 이미지 갤러리 열기 · 다크 고정](images/index.html)

이 묶음의 **모든 문서 도표와 갤러리는 항상 다크로 표시한다.** Mermaid 원본과 PNG·SVG에 같은 정책을 적용하며 테마 선택이나 이전 브라우저 선택을 사용하지 않는다. 이미 열어 둔 예전 갤러리 탭은 새로고침한다. 현재 정책은 [항상 다크 적용 기록](../maintenance.md#always-dark-diagrams-20261119)을 따른다.

[다크 State 객체 관계도 PNG](images/S01.dark.png) · [다크 지리 소속도 SVG](images/S04.dark.svg)

각 다크 파일은 아래에서 열거나 저장할 수 있다. SVG는 확대해서 보기 좋고, PNG는 일반 이미지로 사용할 수 있다. 아래 표와 Markdown 미리보기·다운로드 링크도 모두 다크 파일을 연다.

| 도면·주제 | SVG | PNG |
|---|---|---|
| [S01 · 주 데이터와 관계](definition-and-scope.md#s01-state-concept) | [열기·받기](images/S01.dark.svg) | [열기·받기](images/S01.dark.png) |
| [S02 · 주 파일 중첩과 ID](definition-and-scope.md#s02-state-file-tree) | [열기·받기](images/S02.dark.svg) | [열기·받기](images/S02.dark.png) |
| [S03 · Country·State scope](definition-and-scope.md#s03-state-scope) | [열기·받기](images/S03.dark.svg) | [열기·받기](images/S03.dark.png) |
| [S04 · 프로빈스와 지리 소속](geography-and-splits.md#s04-province-state-region) | [열기·받기](images/S04.dark.svg) | [열기·받기](images/S04.dark.png) |
| [S05 · 한국 주 분할 대응](geography-and-splits.md#s05-korean-split-map) | [열기·받기](images/S05.dark.svg) | [열기·받기](images/S05.dark.png) |
| [S06 · 이관 영향](geography-and-splits.md#s06-reference-migration) | [열기·받기](images/S06.dark.svg) | [열기·받기](images/S06.dark.png) |
| [S07 · 소유·통제·핵심주 관계](ownership-and-transfer.md#s07-country-state-relations) | [열기·받기](images/S07.dark.svg) | [열기·받기](images/S07.dark.png) |
| [S08 · 이전 적격과 첫 거점](ownership-and-transfer.md#s08-transfer-eligibility) | [열기·받기](images/S08.dark.svg) | [열기·받기](images/S08.dark.png) |
| [S09 · 선택과 실제 이전](ownership-and-transfer.md#s09-selection-and-transfer) | [열기·받기](images/S09.dark.svg) | [열기·받기](images/S09.dark.png) |
| [S10 · State의 소비자](change-impact.md#s10-state-consumers) | [열기·받기](images/S10.dark.svg) | [열기·받기](images/S10.dark.png) |
| [S11 · 체계 버전과 저장](change-impact.md#s11-project-version-and-save) | [열기·받기](images/S11.dark.svg) | [열기·받기](images/S11.dark.png) |
| [S12 · 건설 공간과 상한](change-impact.md#s12-building-space) | [열기·받기](images/S12.dark.svg) | [열기·받기](images/S12.dark.png) |

PNG 미리보기를 누르면 확대하기 좋은 SVG를 연다. 아래는 S01의 주 데이터 관계와 S05의 한국 주 분할 대응이다. 나머지 그림도 각 주제 문서에서 바로 볼 수 있다.

[![S01 · 주 정의에 담긴 데이터와 실행 중 관계](images/S01.dark.png)](images/S01.dark.svg)

[![S05 · 확정된 한국 9주에서 15주 대응](images/S05.dark.png)](images/S05.dark.svg)

**편집 원본은 4개 주제 Markdown 안의 Mermaid 블록이다.** 각 그림 아래의 “Mermaid 편집 원본”을 펼쳐 수정한다. SVG·PNG와 `images/index.html`은 이 원본을 보여 주는 파생물이며 별도의 동등한 편집 원본으로 관리하지 않는다. Mermaid 관계·숫자를 바꾸면 관련 이미지를 다시 생성하고 갤러리와 연결도 함께 갱신한다.

최초 작성 당시의 “렌더러 미실행·렌더링 미확인”은 [최초 State 확장 기록](../maintenance.md#state-docs-20261119)의 이력이다. **앞선 이미지 제공 후속에서는 S01–S12의 SVG·PNG를 렌더링하고 한글·연결선·잘림을 시각 확인했다.** 갤러리에서도 PNG 12개가 외부 요청 없이 로드됐다. [이미지 manifest](images/manifest.json)에 원본 블록·이미지 해시와 도구 버전을, [이미지 제공 기록](../maintenance.md#state-preview-render-20261119)에 당시 재생성 경로와 확인 범위를 남겼다. 이후의 다크 고정 적용은 [별도 기록](../maintenance.md#always-dark-diagrams-20261119)으로 구분한다. 게임 코드·지도·에셋·런타임 설정은 바꾸지 않았으며 게임 동작 검증과는 별개다.

## 반드시 분리해서 읽을 관계

| 구분 | 주의할 점 |
|---|---|
| ID 공간 | State ID, Province ID, Strategic Region ID, 현지화 키는 별개다. 이름이나 숫자가 비슷해도 같은 대상이 아니다. |
| 소속 | 주와 전략 지역은 각각 프로빈스를 묶는다. `Province → State → Strategic Region`이라는 단일 계층으로 바꾸지 않는다. |
| 국가 관계 | 소유·주 통제·개별 프로빈스 통제·완전 통제·핵심주·영유권을 각각 확인한다. |
| 건물 | 주 단위 건물 레벨, 프로빈스별 건물 레벨, 지도상 모델 위치, 건설 슬롯·상한은 서로 다른 데이터다. |
| 수명주기 | `history/states/`의 시작·날짜 이력, 런타임 효과, 저장 복원은 같은 시점이 아니다. |
| 변경 종류 | 주의 구성 변경, 콘텐츠의 대상 정렬, 보상 증액, 기존 저장 마이그레이션은 각각 별도 작업이다. |

예를 들어 한국 주 분할 뒤 두 후속 주에 모두 핵심주를 주는 의도와, 양쪽에 기존 공장 보상을 각각 복제하는 의도는 같지 않다. 지역 범위가 넓어지는 것과 고정 보상 총량을 유지하는 것을 따로 판단해야 한다.

## 작업 전에 읽을 자료

- 권한·ID·지도 보존은 [AGENTS.md](../../../AGENTS.md)를 따른다. 이번 문서가 후속 코드·지도 수정이나 검증 실행을 승인하지 않는다.
- 지리 참조를 검토·수정할 때는 [주 참조 스킬](../../../.agents/skills/hok-state-reference-review/SKILL.md)과 [변경 영향 검토 절차](../../HOK_CHANGE_COVERAGE_REVIEW.md)를 읽는다.
- 현재 지도에 콘텐츠를 정렬할 때는 [현행 지도 참조 계획](../../HOK_STATE_REFERENCE_ALIGNMENT_PLAN.md), 한국 후속 주의 의도는 [한국 주 분할 계획](../../HOK_KOREAN_STATE_SPLIT_PLAN.md)과 [확정 대응표](../../data/HOK_KOREAN_STATE_SPLIT_MAPPING.json)를 읽는다.
- 이름·설명·조건/효과 표시가 연결되면 [현지화 검토 스킬](../../../.agents/skills/hok-localisation-review/SKILL.md)과 [표시 자산 구조](../presentation-assets.md)를 함께 읽는다.

이 문서들은 대표 소스와 명세를 설명한다. 모든 주·프로빈스의 경계·참조·실제 점령·보급 연결이나 기존 저장 호환성을 전수 검증한 결과는 아니다. 실제 실행 결과는 각각의 구현 기록을 따르며 새 도표의 검증으로 바꾸어 기록하지 않는다.

## 갱신 방식

주 변경 전에는 위 목차와 [상세 영향 표](change-impact.md)를 보고 관련 그림을 고른다. Mermaid 블록은 해당 Markdown 한 곳에서 직접 수정하고 SVG·PNG는 그 원본에서 다시 생성한다. 파생 이미지를 별도 편집 원본으로 관리하거나 옛 도면 ID를 재배열하지 않는다. 도면의 관계가 그대로면 유지 이유를 작업 기록에 남기고 날짜·수치만 일괄 갱신하지 않는다.

최초 5문서·12도표의 읽기 대조와 비문서 파일 보존 확인은 [State 확장 기록](../maintenance.md#state-docs-20261119)에 남겼다. 그때의 렌더링 미확인과 이번 이미지 후속의 최종 확인 기록은 구분한다.

[전체 구조도 목차](../README.md) · [다이어그램 갱신 안내](../maintenance.md) · [프로젝트 README](../../../README.md)
