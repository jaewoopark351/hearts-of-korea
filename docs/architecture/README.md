# Hearts of Korea 코드 구조와 다이어그램

이 문서는 **어느 파일이 어떤 기능과 연결되는지 찾는 입구**다. 편집 원본은 각 주제 문서의 Mermaid 코드 블록이다. **[State 도표 12개는 다크 고정 그림 갤러리](states/images/index.html)와 [PNG/SVG 목록](states/README.md#image-render-followup)으로도 제공한다.** State 미리보기는 원본에서 생성한 파생물이므로 해당 Mermaid를 수정한 뒤 관련 그림을 다시 생성한다. 나머지 D 도표는 Mermaid를 지원하는 Markdown 뷰어에서 볼 수 있다.

기준: **2026-11-19**, 작업 저장소 `C:\hoi\hearts_of_korea`, branch `feat/korean-focus-expansion-ai`, HEAD `0c19f58fa7a9ff898196dcdbe46edfd0ad5fdbbc`와 당시의 미커밋 소스. **현행 소스 설명을 작성한 문서 작업**이다. 최초 작성은 게임·렌더러·검사 스크립트를 실행하지 않은 기록이며, 이후 State 이미지 렌더링·시각 확인은 [후속 기록](maintenance.md#state-preview-render-20261119)으로 구분한다. 과거 게임 실행 결과는 해당 사건 기록으로 연결한다. 설치본·실제 플레이셋·원본과의 관계는 [로드와 수명주기](load-and-lifecycle.md)에서 구분한다.

## 항상 다크 표시

이 묶음의 모든 문서 도표와 갤러리는 **항상 다크로 표시한다.** Mermaid 원본은 각 블록 첫머리 `config`의 `theme: dark`로 뷰어의 라이트 설정과 관계없이 다크를 지정한다. State의 PNG·SVG·갤러리도 다크 파일을 사용한다. 예전 갤러리를 열어 둔 탭은 새로고침한다.

도표를 작성·갱신·미리보기·내보내기 전에는 [HOK 아키텍처 다이어그램 스킬](../../.agents/skills/hok-architecture-diagrams/SKILL.md)을 읽는다. 현재 정책과 이전 렌더링 이력의 구분은 [항상 다크 적용 기록](maintenance.md#always-dark-diagrams-20261119)을 따른다.

## 어디부터 볼까

| 알고 싶은 내용 | 문서 | 코드 변경 뒤 확인할 때 |
|---|---|---|
| 전체 폴더와 기능 묶음 | [전체 구성](overview.md) | 새 기능군·디렉터리·공유 모듈을 추가하거나 옮길 때 |
| 전체 프로젝트의 책임 분리와 폴더화 계획 | [리팩토링 계획과 영향](../HOK_PROJECT_REFACTORING_PLAN.md) | 책임별 분리·파일 이동을 검토하거나 구현하기 전. 현행 구조 설명과 향후 계획을 구분 |
| 리팩토링 후 실제 편집할 원본 찾기 | [편집 원본 안내](../HOK_RUNTIME_SOURCE_LAYOUT.md) · [이전 경로와 현재 정의 인덱스](../data/HOK_RUNTIME_SOURCE_INDEX.json) | 생성 출력·개별 정의·공유 조각을 수정하기 전 |
| 객체지향 그림처럼 국가·인물·콘텐츠의 관계 보기 | [도메인과 scope](domain-model.md) | ID 참조 대상·소속·역할·scope가 바뀔 때 |
| 어떤 콘텐츠가 어떤 공용 코드를 부르는지 | [콘텐츠 호출·중점 연결](content-flow.md) | 중점·결정·이벤트·on_action의 호출·선행·배치가 바뀔 때 |
| 지도 데이터가 서로 연결되는 방식 | [지도 데이터](map-data.md) | 주·프로빈스·전략 지역·소유/통제·보급 참조를 바꿀 때 |
| State를 별도로 자세히 보기 | [State 전용 도표 S01–S12](states/README.md) | 주 정의·scope·한국 분할·영토 이전·저장 표식·건설 공간을 다룰 때 |
| 화면 이름·툴팁·초상화·이미지 찾기 | [현지화와 표시 자산](presentation-assets.md) | 이름 키·GFX·texture·언어/번역 경로가 바뀔 때 |
| 어느 모드 사본을 읽고 언제 코드가 실행되는지 | [로드와 수명주기](load-and-lifecycle.md) | descriptor·의존성·이력 초기화·실행/저장 경로가 바뀔 때 |
| 실제 기능 하나를 여러 관점에서 보기 | [산둥 자유 공화국 사례](shandong-government.md) | 산둥의 출범·귀순·지도자 연결을 바꿀 때 |
| 어떤 그림을 어떻게 갱신할지 | [유지·갱신 안내](maintenance.md) | 코드와 문서의 구조 관계를 변경하기 전·후 |

<a id="d00-navigation"></a>

## D00 · 문서를 읽는 경로

아래 화살표는 **읽기 경로**이며 게임 실행 순서가 아니다.

```mermaid
---
config:
  theme: dark
---
flowchart TD
    Entry["코드 구조를 찾거나 변경하기"] --> Overview["overview.md · 전체 구성"]
    Overview --> Domain["domain-model.md · 객체와 scope"]
    Overview --> Content["content-flow.md · 호출과 중점"]
    Overview --> Map["map-data.md · 지도 참조"]
    Map --> States["states/ · State 상세 도표 S01–S12"]
    Overview --> Display["presentation-assets.md · 표시 자산"]
    Overview --> Load["load-and-lifecycle.md · 로드와 실행 시점"]
    Domain --> Example["shandong-government.md · 실제 기능 사례"]
    Content --> Example
    Display --> Example
    Load --> Example
    Example --> Maintain["maintenance.md · 영향받은 그림만 갱신"]
    States --> Maintain
```

## 그림의 읽기 규칙

- **클래스 모양은 개념도다.** HOI4에 해당 이름의 객체지향 클래스·상속·메서드가 구현돼 있다는 뜻이 아니다. 실제 소스의 정의·ID·소속·참조를 표현한다.
- 각 그림의 캡션·화살표 라벨을 먼저 읽는다. **호출, ID 참조, 평가 조건, 초기화, 화면 배치**를 같은 의미로 해석하지 않는다. 실선/점선의 의미도 해당 그림의 범례를 따른다.
- 디렉터리 관계도는 파일의 로드 순서가 아니다. 중점 선행 조건은 `relative_position_id` 배치 기준과 별개다. 프로빈스의 주 소속과 전략 지역 소속도 별개 참조다.
- 그림은 대표 관계를 요약한다. 모든 ID·좌표·수치·조건은 소스와 기존 명세에서 확인한다. 기존 명세를 그림마다 복제하지 않는다.
- `D00`, State 상세의 `S01` 같은 도면 ID와 명시 anchor는 유지한다. 도면이 추가돼도 기존 번호를 일괄 재배열하지 않는다. 페이지 단위 링크와 소스 상대 경로를 기본으로 쓰며 이동하기 쉬운 행 번호를 문서의 주 연결점으로 삼지 않는다.

이번 묶음은 전체 모드의 완전한 호출 그래프·지리 정합성 감사·실행 보증이 아니다. 범위를 추가할 때는 [갱신 안내의 작성 틀](maintenance.md#diagram-template)을 사용해 대표 그림을 상세화한다.

## 공통 근거와 역할 분담

- 작업 권한과 보존 규칙은 [AGENTS.md](../../AGENTS.md)를 따른다. 이 도표를 읽거나 갱신하는 것은 게임·검사·업로드를 추가로 승인하지 않는다.
- 현지화·표식 표시·지리 참조의 실제 변경은 [변경 영향 검토 절차](../HOK_CHANGE_COVERAGE_REVIEW.md)와 해당 스킬을 따른다. 이 묶음은 그 절차의 대체 문서가 아니다.
- 구현 의도·수치는 각 기능 명세, 좌표는 좌표 명세, 실제 실행은 사건 기록이 맡는다. 도표는 그 자료와 코드 사이의 연결을 맡는다.
- 기존 `docs/assets/korean-fascist-mobilization-validation-20260923/`의 시험 PNG 4개·815,391바이트는 정리 미결 자료다. 이번 문서 작업에서 이동·삭제하지 않는다. State의 최종 문서 그림과 외부 렌더링 보조 자료의 위치·역할은 [후속 기록](maintenance.md#state-preview-render-20261119)에 구분한다.

[루트 README](../../README.md) · [갱신 안내](maintenance.md)
