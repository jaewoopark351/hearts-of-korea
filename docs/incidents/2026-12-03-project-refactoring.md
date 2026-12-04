# 프로젝트 전체 책임별 소스 분리 구현 기록

2026-12-03. [전체 리팩토링 계획](../HOK_PROJECT_REFACTORING_PLAN.md)에 대한 사용자의 구현 요청으로 게임 소스를 분리했다. 독립 정책·조건·적용·초기화·정리·표시의 책임을 구분하고, 엔진의 개별 등록과 고정 경로의 바이트 조립을 함께 사용한다. 게임 규칙·수치·지도 개편·새 콘텐츠 추가는 이 작업의 목적이 아니다.

**상태는 소스 구현 및 정적 검사 완료, 엔진 초기 로드 로그 비교 수행, 실제 UI·효과·정상 진행·저장 검증 대기다.** 화면 제어 도구의 Node runtime 오류 때문에 실제 화면 조작은 수행하지 못했다. 조용한 로그를 UI·게임플레이 통과로 대신하지 않는다.

## 기준과 원본의 역할

| 항목 | 기준 |
|---|---|
| 작업 저장소 | `C:\hoi\hearts_of_korea` |
| 브랜치와 HEAD | `feat/korean-focus-expansion-ai` / `ede3a97ffac2cbae289caa3578506d639994ea87` |
| 작업 전 변경 | 이전 요청의 README·architecture README 안내와 전체 리팩토링 계획 문서 3개. 그 변경을 보존하고 이어서 구현 |
| 구현 전 런타임 | 1,597파일·190,977,517바이트. 외부 `source-before/`와 `baseline.json`에 경로·바이트·SHA-256 보존 |
| 설치본 | `Operation Postern v1.20.1.0.0fd1`, build time `Nov 25 2026 12:46:36`. launcher rawVersion `1.20.1.0` |
| 선언과 실제 버전 | descriptor의 `supported_version="1.19.*"`는 유지. 실제 검사는 위 설치본을 기준으로 하며 선언 변경으로 호환을 주장하지 않음 |
| 검사 구성 | HOK → 외부 English Translation, DLC 38개, `language="l_korean"`. 실제 선택과 각 실행의 system.log를 구분해 기록 |
| 실제 사용자 데이터 | `C:\Users\jaewo\OneDrive\문서\Paradox Interactive\Hearts of Iron IV\` |
| 외부 작업 자료 | `C:\hoi\test\project-refactor-20261203\` |

최종 미커밋 런타임·편집 조각·조립 도구·경로 메타데이터 15,565파일의 지문은 외부 `source-final-manifest.json`에 기록했다. 목록 지문의 SHA-256은 `c48d827f270ad041fa72d2d6660e02238f060317e0f35d0c72000bcf92790448`이다. 이 지문은 기록한 작업 트리를 식별하며 게임 동작 검증을 대신하지 않는다.

설치본 `C:\Program Files (x86)\Steam\steamapps\common\Hearts of Iron IV\`는 대상 버전의 문법·등록 예제이고, 원작 Workshop `C:\Program Files (x86)\Steam\steamapps\workshop\content\394360\2898629778\`는 원작자 출처다. 두 경로는 수정하지 않았다. 저장소 descriptor와 기존 successor identity도 변경하지 않았으며 커밋·푸시·패키징·업로드는 수행하지 않았다.

## 편집 위치와 런타임 위치

수정 전에는 [편집 원본 안내](../HOK_RUNTIME_SOURCE_LAYOUT.md)를 읽는다. [소스 이관 인덱스](../data/HOK_RUNTIME_SOURCE_INDEX.json)는 기존 텍스트 363개를 각각 한 행으로 기록하며, 생성 원본 168개·개별 정의로 이관한 원본 78개·단일 책임으로 유지한 원본 117개를 구분한다. 이는 편집 위치와 책임의 조사이며 모든 게임 상태의 의미 검증 완료율이 아니다.

| 방식 | 현재 경로와 역할 | 이전 위치와의 관계 |
|---|---|---|
| 엔진의 개별 정의 등록 | 기존 `common/`, `events/`, `interface/` 안의 기능·정책·사건·조건·적용별 파일 | ID와 내부 명령 순서를 보존. 기존 경로는 첫 정의 또는 등록 껍데기로 남고 새 정의 위치를 인덱스에 연결 |
| 고정 경로 출력 | [runtime manifest](../../src/runtime_manifest.json)의 174개 `path` | 바닐라 덮어쓰기·단일 트리·국가/주 이력·현지화 경로를 유지 |
| 책임별 편집 원본 | `src/runtime/common/`, `src/runtime/core/`, `src/runtime/presentation/`의 고유 `.part` 12,618개 | 원문 바이트를 나눈 유지 소스. 부분 문법을 포함할 수 있으며 단독 게임 파일이 아님 |
| 조립 도구 | `tools/build_runtime.py`, `tools/runtime_sources/{paths,manifest,assembler}.py` | CLI 조정·경로 검사·manifest 검증·바이트 결합을 분리. 표준 라이브러리만 사용하고 기본 모드는 읽기 전용 검사 |
| Git의 줄끝 처리 | `.gitattributes`의 `.part -text`, 생성 출력 174개 및 추가 LF 파일 26개의 명시 규칙 | 전역 `core.autocrlf=true`에서도 소스 조각의 바이트와 출력 줄끝을 재현. 기존 정확한 바이트 보존 규칙은 유지 |
| 시험·진단 자료 | 위 외부 작업 경로의 `focus/`, `logic/`, `presentation/`, `build-tests/`, `diagrams/`, runtime 로그 폴더 | 저장소의 유지 소스와 다른 역할. 저장소·업로드 파일로 복사하지 않음 |

조립은 순서대로 바이트를 연결한다. 일반 파서로 재직렬화하거나 반복 키를 정렬·중복 제거하지 않는다. 서로 다른 출력의 동일 본문 공유는 허용하고, 같은 출력의 조각 중복·누락·비정규/이탈 경로·symlink/junction은 거부한다. 출력은 저장소에 남아 있어 게임 실행 자체에 Python이 필요하지 않다.

실제 명령은 다음과 같다. `--write`는 모든 입력을 먼저 읽고 검사한 뒤 달라진 출력만 쓰며 여러 파일의 OS 쓰기 실패를 일괄 되돌리는 기능은 아니다.

```powershell
python -B tools/build_runtime.py --check
python -B tools/build_runtime.py --write
```

이번 최종 조립에서는 174개 출력 모두 원본 조각과 같아 `--write`의 실제 갱신은 0개, `--check`의 stale도 0개였다.

## 영역별 적용과 유지

| 영역 | 적용한 책임 분리 | 보존 계약 |
|---|---|---|
| 중점 | 4개 파일의 21중점에서 실질 처리 24개를 전용 helper로 추출. 현재 중점 1,032개는 각각 등록·선행·가용·보상·AI 등 역할별 원본으로 분리 | 5개 파일의 1,033 중점 정의 후보의 ID·종류·순서, 선행·배타·배치·AI·hidden/custom tooltip 경계 보존. 별도 저장 호환 책임인 legacy 정의 1개 유지 |
| 결정·사건 | 결정/사건별 등록과 조건·적용·취소·선택지 처리 분리. 범주와 namespace 등록 순서 유지 | 비용·기간·수치·선택지·이벤트 ID·기존 저장 버전 분기 보존. GUI 결제와 엔진 결정 비용 경로를 구분 |
| 공유 처리·초기화 | 시민사회 월간 갱신·정책/영향 보정·legacy 처리, 중국 정부 출범 단계, 소양강 표식/시설 피해/정리, 연구·미군 배치·시작 시나리오 책임 분리 | scope 전환·event target·임시/저장 변수·guard·실행 순서·콜백 주기 보존. 일본 내전 생성 안의 한국 개입 정책도 별도 처리 |
| 공통 정의 | AI 정책·인물·국민정신·MIO·세력·특성 등의 독립 정의를 엔진 경로 내 파일로 이관. 원본 29개와 이관 중간 범주 6개를 분리 | 원본 29개에서 최종 독립 정의 297개의 ID·원시 블록·순서를 대조. 원본과 같은 경로나 file-local constant가 필요한 형식은 조립 사용 |
| 이력·바닐라 덮어쓰기 | 국가/주/일반 이력·부대 편성의 독립 초기 상태, 원본과 같은 일본 결정·사건·후크·이름/색상/MIO 등의 개발 원본 분리 | 런타임 history 42개 바이트 유지. 같은 국가 이력이나 동일 트리 ID의 엔진 병합을 새로 가정하지 않음 |
| 현지화 | 37쌍을 책임별 원본으로 분리. 그중 본문이 같은 35쌍은 공통 조각 공유, 2쌍은 기존 실제 영문 본문 별도 유지. 나머지 14쌍 직접 유지 | 102개 런타임 파일 바이트·경로·BOM·키·치환 토큰 유지. 외부 번역의 동일 상대 경로 보존. 실제 영문 예외는 civic UI·소양강 |
| GFX·모델·초상화·소리 | GFX 6개를 20개 국가/군종 파일로 분리. 복수 정책/모델군·초상화·음성 등록은 바이트 동일 조립 원본으로 분리 | 전체 sprite 1,311개의 이름·원시 블록·파일명순 선언 스트림 보존. 같은 모델의 부품·애니메이션 상태는 한 자산 계약으로 유지 |
| 지도·바이너리·음원 | 각 전역 공간/정의/철도/보급 테이블, 단일 모델·lookup·재생 정책은 해당 책임으로 유지 | `map/` 7개, 이미지·모델 바이너리·음원 파일 보존. 도시 재배치·바닐라 지도 전환·재압축·unused 자산 삭제는 수행하지 않음 |

원본 런타임 1,597개 중 기존 경로를 삭제한 파일은 없다. 최종 런타임 파일은 2,939개이고, 새 scripted effect/trigger helper는 714개다. 파일 수 증가에 따른 탐색은 인덱스와 의미 있는 책임 이름으로 연결한다. 이 수량은 성능 향상이나 게임플레이 호환의 증거가 아니다.

## 실제 소스 검사

다음 결과는 서로 다른 분모를 가진 검사이므로 합산하지 않는다. 외부 자료는 이 절의 작업 경로를 기준으로 한다.

| 검사 | 최종 결과 | 근거와 한계 |
|---|---|---|
| 조립 도구 외부 fixture | 49 PASS, 0 FAIL, 파일 symlink 6개 SKIP | `build-tests/modular-final.json`. 실제 junction 4건의 이탈/alias 거부 확인. 파일 symlink 생성은 Windows 권한 부족으로 미실행 |
| 중점 추출 | 233 PASS, 0 FAIL | `focus/validation.json`. 새 helper를 확장한 5파일 전체 ordered token과 보상 밖 바이트 대조. 실제 툴팁/지급은 별도 |
| 공통 정의 이관 | 원본/중간 파일 35개 토큰 대조 일치 | `common-native-validation.json`. 중간 범주 포함 366 record이며 아래 독립 정의 수와 다름 |
| 공통 정의 독립 검토 | 452 PASS, 0 FAIL | `presentation/common-native-independent-review.json`. 원본 29개·독립 정의 297개의 원시 블록과 wrapper scalar 보존 |
| 표시 영역 | 233 PASS, 0 FAIL | `presentation/verification.json`. 생성 출력 103개·고유 조각 532개 및 전체 sprite 순서 대조. 표시 관측을 대신하지 않음 |
| 결정·사건·공유 처리 | 4,277 PASS, 0 FAIL | `logic/validation-006.json`, `logic/revision-003/production-validation.json`. 최종 1,056파일 SHA 바인딩, 원본 43경로 줄끝 일치 |
| 전체 보존·등록 ID/호출·경로 | 5,419 PASS, 0 FAIL | `final-source-validation.json`. 기존 경로·BOM/개행·바이너리/지도/이력/현지화 바이트, helper 정의/호출 및 설치 원본/활성 번역 충돌 후보 확인 |
| 편집 위치 대장 | 기존 텍스트 363행, 경로 미분류 0 | 유지 인덱스. 생성 원본 168·개별 정의 78·명시 유지 117을 구분하며 의미·실행 검증 결과는 넣지 않음 |
| 중점 편집 원본의 역할 분리 | 1,032개 정의의 역할 조각 9,796개, 런타임 바이트 변경 0 | `focus-source-roles.json`. 모든 중점 보상을 helper 하나씩으로 감싸는 대신, 등록·조건·보상·AI 편집 위치를 원본 단계에서 분리하고 기존 출력으로 결합 |
| Git 줄끝 규칙 | 12,618개 원본 조각·174개 출력의 실제 attribute 대조, 실패 0 | `source-git-attributes-validation.json`. 표본 원본의 clean filter hash도 원시 바이트 hash와 동일. `check-attr`와 `hash-object`는 읽기로만 사용했고 stage/commit은 수행하지 않음 |
| 다이어그램 | D01·D05 다크 렌더·시각 확인 | `diagrams/rendered.json`, 외부 SVG/PNG. Mermaid는 Markdown이 원본이며 새 그림을 런타임이나 저장소 시험 자산으로 추가하지 않음 |
| 유지 문서 | 로컬 파일/anchor 링크 147개 누락 0 | `doc-review/local-links.json`. 현재 수치·실행 한계·최초/후속 기록의 구분을 독립 읽기로 대조하고 교정한 incident 직결 링크 2개도 다시 확인 |

초기 후보의 실패와 교정도 보존했다. 사건 namespace 누락은 logic의 최초 검사·교정 이력에, 원래 LF였던 5파일의 줄끝 변환은 `final-source-validation-before-eol-repair.json`에 남기고 최종 LF 복원 후 재검사했다. 두 현지화 채널 본문이 전부 같다는 초기 검사 가정의 2실패는 `presentation/verification-initial-contract-assumption.json`에 보존하고 기존 실제 영문 예외로 구분했다. 과거 실패를 최종 통과로 덮어쓰지 않는다.

중점 편집 원본의 역할 분리 중 열린 등록 조각을 완결 블록으로 읽으려던 초기 시도는 중단했다. 중간 조각이 manifest에 연결되지 않은 상태에서는 조립기의 orphan 검사도 실패했다. 부분 등록 조각을 구분하고 이미 만든 역할 조각을 재결합해 원래 출력과 대조한 뒤 이관을 완료했다. 이 과정의 런타임 바이트 변경은 0이며 `focus-source-role-history.json`에 초기 실패와 최종 174출력·12,618조각·0 stale을 구분했다.

## 실제 엔진 로드와 남은 실행 확인

원본 스냅샷과 수정본을 같은 두 모드·38 DLC·한국어 구성으로 전체 프로세스 재시작했다. 시험의 HOK launcher pointer는 기준 실행 때만 외부 `source-before/`를 가리켰으며 수정본 실행은 실제 작업 저장소를 가리킨다. 원래 pointer와 선택·설정은 외부 `runtime-config-before/`에 보존했다.

`runtime-baseline/`는 원본 PID 8880의 로그, `runtime-patched-1/`는 교정 전 수정본 PID 4784의 로그, `runtime-patched-final/`는 최종본 PID 21608의 로그다. `runtime-final-verification.json`에 버전·로그 차이·설정/저장 보존·종료 근거를 구분한다.

| 실행 | 관측한 버전과 checksum | 구성 |
|---|---|---|
| 원본 스냅샷 | `v1.20.1.0.0fd1 (970f)` | HOK 원본 사본 + 동일 English Translation, 38 DLC |
| 최초 수정본 | `v1.20.1.0.0fd1 (de48)` | 작업 저장소 + 동일 번역, 38 DLC |
| 최종 수정본 | `v1.20.1.0.0fd1 (60a7)` | 최종 런타임 소스 + 동일 번역, 38 DLC |

원본과 최종본의 timestamp를 제외한 오류/invalid/unknown 등 진단 메시지는 **각 19개, 새 메시지 0개**였다. `map/buildings.txt` 66858행의 인수 개수 경고, Romanian medals trigger 경고, 기존 모드 descriptor와 현지화 충돌 경고도 양쪽에 남는다. 원본에서 재현된 경고를 바닐라 단독 결함이나 HOK와 무관한 문제라고 확정하지 않는다. checksum은 실제로 달라졌으며 기존 빌드와의 멀티플레이 혼용을 검증한 결과가 아니다.

화면 자동화는 `mcp__node_repl`과 `mcp__cua_repl` 양쪽 모두 `Node runtime not found; install Node or set NODE_REPL_NODE_PATH`로 연결되지 않았다. 지정된 Computer Use 스킬 경로의 버전이 바뀌어 설치된 skill을 찾아 읽었지만 runtime 오류는 남았다. 외부 설치나 임의의 native 입력 우회로 검증을 대신하지 않았다.

따라서 **실제 UI에서 중점·결정·선택지·해금 안내·GFX를 확인하는 것, 대표 효과의 비용/대상/순서, 정상 진행, 새 저장 재시작과 기존 저장 호환은 미검증**이다. source 확장 동등성과 초기 로드를 이 항목들의 통과로 해석하지 않는다. 멀티플레이 동기화·성능·장기 AI·모든 DLC/서브모드 조합도 주장하지 않는다.

시험에 사용한 게임 3개와 각 게임이 만든 debug Notepad 자식 프로세스를 종료했다. 최종 PID 21608은 Steam 로그에서 `exit code 0`과 `Remove 394360 from running list`를 확인했다. 기존 사용자 앱은 유지했다. 원래 `settings.txt`, `pdx_settings.txt`, `gameplaysettings.txt`, `continue_game.temp`, `dlc_load.json`, HOK launcher `.mod` 6개를 바이트 동일하게 복원했고 기존 저장 205개의 크기·수정 시각 변경은 0개였다. 실제 저장 로드 검증을 수행했다는 뜻은 아니다.

## 유지 문서와 정리 상태

D01에 편집 원본→manifest/조립기→엔진 출력 관계, D05에 등록부→적용 helper와 월간/영토 이전의 처리 연결을 반영했다. D18 본문은 지도자 처리의 현재 파일 위치를 연결했다. 중점 선행·배치·국가/주/인물 관계·State 도표는 기존 ID·지리·처리 순서가 유지되어 의도적으로 유지한다. State 이미지·갤러리는 변경하지 않았다.

기존 `docs/assets/korean-fascist-mobilization-validation-20260923/`의 시험 PNG 4개·815,391바이트는 정리 미결로 남겨두었다. 이번 요청은 별도 과거 시험 자료 정리를 수행한 기록이 아니다. 새 검사·로그·그림·원본 사본은 위 외부 작업 폴더에만 두었다.
