<!-- doc:DESIGN:zh-Hans -->
**简体中文** · [繁體中文](../../../DESIGN.md) · [日本語](../ja/DESIGN.md) · [한국어](../ko/DESIGN.md) · [English](../en/DESIGN.md) · [Français](../fr/DESIGN.md) · **[六语对照](../../parallel/DESIGN.md)**

[使用说明](README.md) · **设计** · [数据字典](DATA.md) · [数据授权](RIGHTS.md) · [MIT 许可](MIT.md) · [许可原文](../../../LICENSE)

<!-- content -->
# 悠游泡泡古籍资料库

## REQ-590　公开书目与版本对照

以书格新旧站公开详情的规范网址区分来源记录。出版记录、作品、版本和数字原件分层处理。同名不能直接合并，未核准的原件不得公开。逐笔对照公开著录、本站目录、分期与已核准原件，保留差异与待考事项。公开资料与工具独立建仓。

## REQ-590　开源发布范围修订

悠游泡泡的开源项目仅发布至 GitHub 和 Gitee，取代原订的三平台发布方式。内部 GitLab 继续用于团队开发及 CI/CD。

古籍数据库在 GitHub 使用 `yoyopopculture/guji-catalog`，在 Gitee 使用 `YoyoPop/guji-catalog`。每次发布后，须确认两站均可匿名读取，且 `main` 指向同一笔 Git 提交。

## REQ-598　双站自动同步与查核

公开书目主分支更新时，逐笔检查新提交、快照摘要、关联完整性与原件公开范围。验证通过后自动发布到两站。两站默认分支的提交编号一致，且可匿名读取该提交，才视为同步完成。若网络中断，恢复后只补发落后的一站。分支有冲突时停止发布，保留既有历史供维护者核对。

读者可分别执行下列指令，比对两站的第一栏提交编号。

```sh
git ls-remote https://github.com/yoyopopculture/guji-catalog.git HEAD refs/heads/main
git ls-remote https://gitee.com/YoyoPop/guji-catalog.git HEAD refs/heads/main
```

## REQ-599　发布来源与多语文档

HomeLab 上的私有 GitLab 仓库是唯一发布来源。合入受保护的 `main` 分支后，GitLab CI/CD 自动检查并发布，无须启动个人电脑。对外只提供 GitHub 和 Gitee 两个入口。各说明文档均可切换六种语言并逐段对读。标识符、引文、查询和数据值维持原文。

## REQ-606　书目提要与来源

按书格原页标明撰稿人，保留完整介绍链接。新增可检索的中文提要、逐件首次核准批次和未开放统计。以公开原件集合校验各批次，逐条比对离线详情快照。六语说明共用同一份数据。

## REQ-608　补件及来源

复核批次按逐件核准依据与线上索引对账，保留未开放汇总。

## REQ-622　第七轮旧版与附件复核

旧版《御题棉花图》的墨拓、蓝拓与石刻拓并图木刻印本各立一组，与绘本分列。《一个博物学家在华西》另收威尔逊相关文书 13 张。
