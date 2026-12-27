<!-- doc:README:ko -->
[简体中文](../zh-Hans/README.md) · [繁體中文](../../../README.md) · [日本語](../ja/README.md) · **한국어** · [English](../en/README.md) · [Français](../fr/README.md) · **[6개 언어 대조](../../parallel/README.md)**

**이용 안내** · [설계](DESIGN.md) · [데이터 사전](DATA.md) · [이용 조건](RIGHTS.md) · [MIT 라이선스](MIT.md) · [영문 원본](../../../LICENSE)

<!-- content -->
# YoyoPop 고문헌 데이터베이스 · Guji Catalog

서지 한 건에서 판본별 제작 시기와 국가, 기록 근거를 비교하고 디지털 원본을 열람할 수 있습니다. 서격(書格)의 신·구 사이트 공개 서지를 바탕으로 고서, 원고와 필사본, 서화, 탁본, 지도, 사진을 수록했습니다.

[서격 새 자료 모음](https://www.shuge.org/collections/) · [서격 옛 목록](https://old.shuge.org/ebooks/) · [YoyoPop 온라인 열람](https://culture.yoyopop.net/guji/shuge/) · [데이터 사전과 검증 방법](DATA.md) · [데이터 이용 조건](RIGHTS.md)

## 공개 저장소

[GitHub](https://github.com/yoyopopculture/guji-catalog) 및 [Gitee](https://gitee.com/YoyoPop/guji-catalog) 에 같은 서지, 판본 대조 자료와 검색 도구를 공개합니다. 두 사이트의 `main` 최신 커밋 ID를 비교하세요. 데이터 기준일과 체크섬은 [snapshot.json](../../../snapshot.json) 에 있습니다.

## 2026년 12월 28일 스냅샷

| 구분 | 수량 | 집계 기준 |
| --- | ---: | --- |
| 목록 항목 | 2,246 | 새 목록 65쪽 774건과 옛 목록 165쪽 1,472건. 중복 포함 |
| 개별 서지 | 2,015 | 대표 URL로 중복 제거. 새 목록 774건과 옛 목록 1,464건 중 223건이 공통 |
| 원본 대조 완료 | 1,970 | 각 세트에 공개 승인 원본이 최소 1점. 나머지 45건은 공개 서지만 제공 |
| 기술 그룹 | 2,153 | 판본과 제작 정보에 따라 묶음. 제작지 또는 출판 기록 2,158건 포함 |
| 디지털 원본 | 6,718 | PDF 3,865점, JPEG 2,718점, TIFF 99점, PNG 36점 |

제목이 같아도 다른 서지일 수 있습니다. [《史記》](https://www.shuge.org/view/song_ben_shi_ji/) 의 저술 시기는 전한이지만 수록 판본은 남송 경원 연간에 간행되었습니다. [《毛詩品物圖考》](https://www.shuge.org/view/mao_shi_pin_wu_tu_kao/) 는 중국 청대와 일본 에도 시대의 두 그룹으로 나뉩니다. [《天龍山石窟》](https://www.shuge.org/view/tian_long_shan_shi_ku/) 는 석굴의 조성 시기와 촬영 시기, 사진집 발행 연도를 구분합니다.

## 수록률과 검토 단계

### 1~3차 검토 기록

중복을 제거한 서격의 공개 서지 2,015건을 모두 수록했습니다. 1,970건(97.77%)에 승인된 자료가 연결되며 45건은 서지만 있습니다. 조사한 파일 13,490건 중 누적 승인 수는 1,034건(7.66%), 4,620건(34.25%), 6,589건(48.84%)입니다. 분모에는 파생본과 시스템 파일도 포함되므로 완질 여부를 나타내지 않습니다.

2차에서 3,586건을 추가했습니다. 보류된 310종 중 309종(1,692건), 옛 목록 1,197종(1,875건), 최초 수록분 보완 19건입니다. 3차에서는 기존 62종에 1,969건(JPEG 1,909건, PDF 54건, TIFF 6건)을 추가해 연결된 종수는 그대로입니다. 보류된 8,870건 중 6,901건이 남았습니다. 승인된 자료의 메타데이터만 배포합니다.

### 4차 개별 검토

2026-12-28에 1,055건을 검토해 기존 10종에 129건(JPEG 116건, PDF 13건)을 추가했습니다. 승인 자료는 13,490건 중 6,718건(49.80%)이며 서지는 1,970종으로 같습니다. 미공개 6,772건 중 판본 확인 대기는 895건입니다. 동일 도해 1건을 중복으로 옮겼습니다. ZIP 28건은 중앙 디렉터리만 확인했고 MP4 2건은 소장 정보만 있어 모두 보류했습니다.

베이징 시간 기준으로 items.review_batch의 initial, catalog, supplement는 2026-12-27에, recheck는 2026-12-28에 공개했습니다. 여러 분류에 속한 서지는 각 분류에 포함하며 전체 합계에서는 중복을 제외합니다. 기존 서지에 자료를 추가해도 서지 수는 늘지 않습니다.

| 분류 | 서지 수 | 추가 전 자료 수 | 추가 자료 수 | 관련 서지 수 | 현재 자료 수 | 최근 추가일 |
|---|---:|---:|---:|---:|---:|---|
| 고서 | 1200 | 2554 | 11 | 5 | 2565 | 2026-12-28 |
| 원고·필사본 | 50 | 345 | 0 | 0 | 345 | 2026-12-27 |
| 회화 | 437 | 2303 | 31 | 3 | 2334 | 2026-12-28 |
| 서예 | 143 | 229 | 1 | 1 | 230 | 2026-12-28 |
| 탁본 | 50 | 618 | 86 | 1 | 704 | 2026-12-28 |
| 지도 | 14 | 293 | 0 | 0 | 293 | 2026-12-27 |
| 사진 | 88 | 280 | 0 | 0 | 280 | 2026-12-27 |
| 전체 | 1970 | 6589 | 129 | 10 | 6718 | 2026-12-28 |

| 書格 원문 및 작성자 | 추가 건수 | 서지 |
|---|---:|---|
| [澄秋馆藏器拓](https://www.shuge.org/view/cheng_qiu_guan_cang_qi_ta/) · 未曾 | 86 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/12a95c58fb8772de) |
| [乾隆南巡驻跸图](https://old.shuge.org/ebook/qian-long-nan-xun-zhu-bi-tu/) · 未曾 | 23 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/6ab79554107903b0) |
| [耕织图系列](https://old.shuge.org/ebook/geng-zhi-tu/) · 未曾 | 7 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/f346c4167df5412d) |
| [自杭州行宫游西湖道里图说](https://old.shuge.org/ebook/zi-hangzhou-you-xihu/) · 未曾 | 5 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/62e27865894fccd1) |
| [北京老地图系列](https://old.shuge.org/ebook/map-of-beijing/) · 未曾 | 2 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/2391358f080bbabc) |
| [合乐图卷](https://old.shuge.org/ebook/he-yue-tu-juan/) · 未曾 | 2 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/2cd56af755f7d489) |
| [中国自然历史绘画](https://old.shuge.org/ebook/natural-history-of-china/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/d0454720aab81f04) |
| [新镌全像孙庞斗志演义](https://old.shuge.org/ebook/sun-pang-dou-zhi-yan-yi/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/9f2c49adc90c742f) |
| [西湖志纂](https://www.shuge.org/view/xi_hu_zhi_zuan/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/03720c21f0661c73) |
| [龙门二十品](https://old.shuge.org/ebook/longmen-er-shi-pin/) · 未曾 | 1 | [YoyoPop ↗](https://culture.yoyopop.net/guji/shuge/books/960405a63d3c0859) |

[미공개 자료](https://culture.yoyopop.net/guji/shuge/?info=restricted) · 파일마다 주된 사유를 하나씩 집계했습니다. 미발표 또는 제한 361건, 미분류 1,581건, 그 외 미공개 4,830건입니다. 마지막 그룹의 세부 사유는 다음과 같습니다.

| 사유 | 파일 수 | 검토 사항 |
| --- | ---: | --- |
| 관련 서지가 있으나 파일 또는 판본 미승인 | 895 | 판본, 권차, 이미지 순서, 규격 및 용량 우선 대조(PDF 202건, 이미지 693건) |
| 압축 파일과 영상 | 30 | ZIP 28건의 내용 및 MP4 2건의 출처와 권리 확인 |
| 미발표 목록과 같은 제목 | 1,375 | 판본과 소장처를 대조해 공개 여부 확인 |
| 버클리 탁본 | 1,415 | 이미지별 소장 번호, 공개 근거와 이용 조건 확인 |
| 흑백 및 모바일 파생본 | 1,046 | 출처와 허가가 명확한 경우에만 보조본으로 별도 표시 |
| 동일 사본 | 33 | 기존 기록에 연결하여 중복 집계 방지 |
| 시스템·색인·설명 파일 | 36 | 관리 자료로 보존 |

후보는 아직 승인되지 않았습니다. 미공개 자료는 통계만 제공하며 개별 목록이나 다운로드 링크는 공개하지 않습니다.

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

## 매주 원본 대조

매주 월요일 베이징 시간 기준으로 승인된 원본을 대조합니다. snapshot.json의 nas_check는 서지 수집일 및 최초 공개일과 별도로 기록합니다. checked_on은 대조 날짜이며 verified는 파일 크기와 수정 시각이 승인 기록과 일치한 건수입니다. changed와 missing에는 각각 변경된 원본과 찾을 수 없는 원본의 items.id를 나열합니다. 파일 전체의 해시 계산이나 페이지별 감정은 포함하지 않습니다. 새 파일과 교체본은 별도 승인이 필요합니다.
