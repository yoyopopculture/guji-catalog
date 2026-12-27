<!-- doc:DESIGN:ja -->
[简体中文](../zh-Hans/DESIGN.md) · [繁體中文](../../../DESIGN.md) · **日本語** · [한국어](../ko/DESIGN.md) · [English](../en/DESIGN.md) · [Français](../fr/DESIGN.md) · **[6言語対照](../../parallel/DESIGN.md)**

[利用案内](README.md) · **設計** · [データ辞書](DATA.md) · [利用条件](RIGHTS.md) · [MITライセンス](MIT.md) · [英語原文](../../../LICENSE)

<!-- content -->
# 悠遊泡泡（YoyoPop）古典籍データベース

## REQ-590 · 公開書誌と版の照合

書格の新旧サイトの各詳細ページを正規URLで識別し、出版記録、作品、版、デジタル資料を分けて扱います。書名だけでは統合せず、未承認資料は公開しません。公開書誌をサイト内の目録、時代区分、承認済み資料と照合し、相違点と未確定事項を残します。公開データとツールは独立したリポジトリで管理します。

## REQ-590 · 公開範囲の改訂

当初の3サイト公開計画を改め、YoyoPopの公開先をGitHubとGiteeに限定します。内部GitLabは開発とCI/CDに継続利用します。

GitHubでは `yoyopopculture/guji-catalog`、Giteeでは `YoyoPop/guji-catalog` を使用します。公開後は双方でログインせずに閲覧でき、`main` が同じコミットを指すことを確認します。

## REQ-598 · 二つの公開先の自動同期と検証

主ブランチの更新時に、新しい各コミット、スナップショットのチェックサム、参照関係、資料の公開範囲を検証し、合格後に両方へ公開します。既定ブランチのIDが一致し、双方で当該コミットを匿名で読めることが完了条件です。通信復旧後は遅れた側だけに再送します。履歴が分岐した場合は停止し、確認用に履歴を保持します。

次のコマンドを実行して第1列のコミットIDを比較できます。

```sh
git ls-remote https://github.com/yoyopopculture/guji-catalog.git HEAD refs/heads/main
git ls-remote https://gitee.com/YoyoPop/guji-catalog.git HEAD refs/heads/main
```

## REQ-599 · 公開元と多言語文書

HomeLabの非公開GitLabリポジトリが唯一の公開元です。保護された `main` にマージすると、個人のパソコンを起動しなくてもGitLab CI/CDが検証と公開を行います。公開先はGitHubとGiteeのみです。各文書は6言語で切り替え、段落ごとに対照できます。識別子、引用、クエリ、データ値は原文を保持します。

## REQ-606　書誌解説と出典

書格の筆者と全文へのリンクを記録し、中国語解説の検索、資料別の初回承認、未公開集計を追加します。公開資料と各回を照合し、書誌を保存済みのページと突き合わせます。6 言語の説明で同じデータを使います。

## REQ-608　追加資料と出典

資料ごとの根拠と公開索引を照合し、未公開分は集計のみとします。
