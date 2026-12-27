<!-- doc:DESIGN:ko -->
[简体中文](../zh-Hans/DESIGN.md) · [繁體中文](../../../DESIGN.md) · [日本語](../ja/DESIGN.md) · **한국어** · [English](../en/DESIGN.md) · [Français](../fr/DESIGN.md) · **[6개 언어 대조](../../parallel/DESIGN.md)**

[이용 안내](README.md) · **설계** · [데이터 사전](DATA.md) · [이용 조건](RIGHTS.md) · [MIT 라이선스](MIT.md) · [영문 원본](../../../LICENSE)

<!-- content -->
# YoyoPop 고문헌 데이터베이스

## REQ-590 · 공개 서지와 판본 대조

서격 신·구 사이트의 공개 상세 페이지 대표 URL로 출처를 구별합니다. 출판 기록, 작품, 판본, 디지털 원본을 분리해 다룹니다. 제목만으로 합치지 않으며 미승인 원본은 공개하지 않습니다. 각 공개 서지를 사이트 목록, 시대 구분, 승인 원본과 대조하고 차이와 미확정 사항을 남깁니다. 공개 데이터와 도구는 별도 저장소에서 관리합니다.

## REQ-590 · 공개 범위 변경

당초 세 플랫폼에 공개하려던 계획을 변경해 YoyoPop은 GitHub와 Gitee에만 공개합니다. 내부 GitLab은 개발과 CI/CD에 계속 사용합니다.

GitHub의 `yoyopopculture/guji-catalog` 와 Gitee의 `YoyoPop/guji-catalog` 를 사용합니다. 배포 후 양쪽에서 로그인 없이 읽을 수 있고 `main` 이 같은 커밋을 가리키는지 확인합니다.

## REQ-598 · 두 사이트 자동 동기화와 검증

주 브랜치가 갱신되면 새 커밋마다 스냅샷 체크섬, 참조 무결성, 원본 공개 범위를 검증한 뒤 양쪽에 배포합니다. 기본 브랜치의 커밋 ID가 일치하고 해당 커밋을 양쪽에서 익명으로 읽을 수 있어야 완료됩니다. 네트워크 복구 후에는 뒤처진 쪽에만 다시 보냅니다. 이력이 갈라지면 배포를 멈추고 검토를 위해 기존 기록을 보존합니다.

아래 명령을 각각 실행해 첫 열의 커밋 ID를 비교할 수 있습니다.

```sh
git ls-remote https://github.com/yoyopopculture/guji-catalog.git HEAD refs/heads/main
git ls-remote https://gitee.com/YoyoPop/guji-catalog.git HEAD refs/heads/main
```

## REQ-599 · 배포 원본과 다국어 문서

HomeLab의 비공개 GitLab 저장소만 배포 원본으로 사용합니다. 보호된 `main` 에 병합하면 개인 컴퓨터를 켜지 않아도 GitLab CI/CD가 자동으로 검증하고 배포합니다. GitHub와 Gitee만 공개합니다. 문서는 6개 언어로 전환하고 문단별로 대조할 수 있습니다. 식별자, 인용문, 질의문, 데이터 값은 원문을 유지합니다.

## REQ-606　서지 설명 및 출처

서격 작성자와 전문 링크를 표시하고 중국어 설명 검색, 파일별 최초 승인 단계, 미공개 통계를 추가합니다. 공개 자료와 각 단계를 대조하고 저장된 페이지와 서지를 개별 확인합니다. 6개 언어의 안내는 같은 데이터를 사용합니다.

## REQ-608　추가 자료 및 출처

자료별 근거를 공개 색인과 대조하며 미공개 자료는 통계만 남깁니다.
