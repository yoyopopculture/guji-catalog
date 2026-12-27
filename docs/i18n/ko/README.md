<!-- doc:README:ko -->
[简体中文](../zh-Hans/README.md) · [繁體中文](../../../README.md) · [日本語](../ja/README.md) · **한국어** · [English](../en/README.md) · [Français](../fr/README.md) · **[6개 언어 대조](../../parallel/README.md)**

**이용 안내** · [설계](DESIGN.md) · [데이터 사전](DATA.md) · [이용 조건](RIGHTS.md) · [MIT 라이선스](MIT.md) · [영문 원본](../../../LICENSE)

<!-- content -->
# YoyoPop 고문헌 데이터베이스 · Guji Catalog

서지 한 건에서 판본별 제작 시기와 국가, 기록 근거를 비교하고 디지털 원본을 열람할 수 있습니다. 서격(書格)의 신·구 사이트 공개 서지를 바탕으로 고서, 원고와 필사본, 서화, 탁본, 지도, 사진을 수록했습니다.

[서격 새 자료 모음](https://www.shuge.org/collections/) · [서격 옛 목록](https://old.shuge.org/ebooks/) · [YoyoPop 온라인 열람](https://culture.yoyopop.net/guji/shuge/) · [데이터 사전과 검증 방법](DATA.md) · [데이터 이용 조건](RIGHTS.md)

## 공개 저장소

[GitHub](https://github.com/yoyopopculture/guji-catalog) 및 [Gitee](https://gitee.com/YoyoPop/guji-catalog) 에 같은 서지, 판본 대조 자료와 검색 도구를 공개합니다. 두 사이트의 `main` 최신 커밋 ID를 비교하세요. 데이터 기준일과 체크섬은 [snapshot.json](../../../snapshot.json) 에 있습니다.

## 2026년 12월 27일 스냅샷

| 구분 | 수량 | 집계 기준 |
| --- | ---: | --- |
| 목록 항목 | 2,246 | 새 목록 65쪽 774건과 옛 목록 165쪽 1,472건. 중복 포함 |
| 개별 서지 | 2,015 | 대표 URL로 중복 제거. 새 목록 774건과 옛 목록 1,464건 중 223건이 공통 |
| 원본 대조 완료 | 1,970 | 각 세트에 공개 승인 원본이 최소 1점. 나머지 45건은 공개 서지만 제공 |
| 기술 그룹 | 2,142 | 판본과 제작 정보에 따라 묶음. 제작지 또는 출판 기록 2,147건 포함 |
| 디지털 원본 | 6,589 | PDF 3,852점, JPEG 2,602점, TIFF 99점, PNG 36점 |

제목이 같아도 다른 서지일 수 있습니다. [《史記》](https://www.shuge.org/view/song_ben_shi_ji/) 의 저술 시기는 전한이지만 수록 판본은 남송 경원 연간에 간행되었습니다. [《毛詩品物圖考》](https://www.shuge.org/view/mao_shi_pin_wu_tu_kao/) 는 중국 청대와 일본 에도 시대의 두 그룹으로 나뉩니다. [《天龍山石窟》](https://www.shuge.org/view/tian_long_shan_shi_ku/) 는 석굴의 조성 시기와 촬영 시기, 사진집 발행 연도를 구분합니다.

## 사용 방법

[books.jsonl](../../../data/books.jsonl) 에서 한 줄에 한 건씩 UTF-8 JSON을 읽을 수 있습니다. Python 3.9 이상 표준 라이브러리만 사용합니다. 저장소 최상위 폴더에서 다음 명령을 실행하세요. 네트워크, 계정, 운영 데이터베이스가 필요 없습니다.

```bash
python3 scripts/catalog.py --search 医说
python3 scripts/catalog.py --out dist
python3 scripts/explorer.py
python3 -m unittest discover -s tests
```

`make build` 도 사용할 수 있습니다. `dist/index.html` 을 두 번 클릭하면 오프라인에서 검색하고 판본을 비교할 수 있습니다. 출처나 열람 링크를 열 때만 인터넷이 필요합니다. 스프레드시트에서 `dist/bibliography.csv` 를 불러올 때 앞자리 0이 유지되도록 ID를 텍스트로 지정하세요. SQLite에서는 `dist/guji.sqlite3` 을 엽니다.

### 같은 작품의 제작지 비교

```sql
SELECT b.title, b.work_period, p.country, p.period, p.evidence
FROM books b JOIN production p ON p.book_id=b.id
WHERE b.source_title='毛诗品物图考'
ORDER BY p.country;
```

### 파일 형식별 수량과 용량 집계

```sql
SELECT format, count(*) AS files, sum(bytes) AS total_bytes
FROM items GROUP BY format;
```

## 검증과 오류 제보

같은 날 저장한 공개 목록과 상세 페이지에서 모든 출처 URL과 제목을 확인하고 세트별로 열람 사이트와 대조했습니다. 각 파일의 승인 목록, 크기, 수정 시각, 형식 서명을 확인했습니다. 전 페이지를 검증하지는 않았습니다. 헤더 검사만으로 파일 무결성이나 낙장 여부를 판단할 수 없습니다. 공개 중단이나 권리 변경 시 소장 기관과 열람 사이트의 최신 안내를 따르세요.

정정할 서지 ID, 필드, 수정값, 확인 가능한 출처를 보내 주세요. 이슈나 커밋에 원본, 계정 정보, 내부 경로, 다운로드 인증 정보, 미공개 자료를 올리지 마세요.

## 이용 허락

편집 데이터에는 [CC BY 4.0](RIGHTS.md), 코드와 그 문서에는 [MIT](../../../LICENSE) 를 적용합니다. 이미지, 고서 원본, 웹 페이지 전체는 포함하지 않습니다. 소장 기관이 원본 전재를 허락한 것으로 볼 수 없습니다. YoyoPop은 서격과 독립적으로 이 프로젝트를 운영합니다.
