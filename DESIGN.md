<!-- doc:DESIGN:zh-Hant -->
[简体中文](docs/i18n/zh-Hans/DESIGN.md) · **繁體中文** · [日本語](docs/i18n/ja/DESIGN.md) · [한국어](docs/i18n/ko/DESIGN.md) · [English](docs/i18n/en/DESIGN.md) · [Français](docs/i18n/fr/DESIGN.md) · **[六語對照](docs/parallel/DESIGN.md)**

[使用說明](README.md) · **設計** · [資料字典](docs/DATA.md) · [資料授權](data/LICENSE.md) · [MIT 授權](docs/MIT.md) · [授權原文](LICENSE)

<!-- content -->
# 悠遊泡泡古籍資料庫

## REQ-590　公開書目與版本對照

以書格新舊站公開詳情的規範網址區分來源記錄。出版記錄、作品、版本和數位原件分層處理。同名不能直接合併，未核准的原件不得公開。逐筆對照公開著錄、本站目錄、分期與已核准原件，保留差異與待考事項。公開資料與工具獨立建倉。

## REQ-590　開源發布範圍修訂

悠遊泡泡的開源專案僅發布至 GitHub 和 Gitee，取代原訂的三平台發布方式。內部 GitLab 繼續用於團隊開發及 CI/CD。

古籍資料庫在 GitHub 使用 `yoyopopculture/guji-catalog`，在 Gitee 使用 `YoyoPop/guji-catalog`。每次發布後，須確認兩站均可匿名讀取，且 `main` 指向同一筆 Git 提交。

## REQ-598　雙站自動同步與查核

公開書目主分支更新時，逐筆檢查新提交、快照摘要、關聯完整性與原件公開範圍。驗證通過後自動發布到兩站。兩站預設分支的提交編號一致，且可匿名讀取該提交，才視為同步完成。若網路中斷，恢復後只補發落後的一站。分支有衝突時停止發布，保留既有歷史供維護者核對。

讀者可分別執行下列指令，比對兩站的第一欄提交編號。

```sh
git ls-remote https://github.com/yoyopopculture/guji-catalog.git HEAD refs/heads/main
git ls-remote https://gitee.com/YoyoPop/guji-catalog.git HEAD refs/heads/main
```

## REQ-599　發布來源與多語文件

HomeLab 上的私有 GitLab 倉庫是唯一發布來源。合入受保護的 `main` 分支後，GitLab CI/CD 自動檢查並發布，無須啟動個人電腦。對外只提供 GitHub 和 Gitee 兩個入口。各說明文件均可切換六種語言並逐段對讀。識別碼、引文、查詢和資料值維持原文。

## REQ-606　書目提要與來源

按書格原頁標明撰稿人，保留完整介紹連結。新增可檢索的中文提要、逐件首次核准批次和未開放統計。以公開原件集合校驗各批次，逐條比對離線詳情快照。六語說明共用同一份資料。

## REQ-608　補件及來源

復核批次按逐件核准依據與線上索引對帳，保留未開放彙總。

## REQ-622　第七輪舊版與附件復核

舊版《御題棉花圖》的墨拓、藍拓與石刻拓並圖木刻印本各立一組，與繪本分列。《一個博物學家在華西》另收威爾遜相關文書 13 張。

## REQ-623　第八輪館藏附本核對

6 套書新增 31 件 PDF，共 9,720 頁。天津圖書館藏《古逸叢書》補入 25 件，《急就篇》已另立書目。附圖冊的 100 幅插圖逐幅對應正文。
