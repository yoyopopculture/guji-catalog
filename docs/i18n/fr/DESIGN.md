<!-- doc:DESIGN:fr -->
[简体中文](../zh-Hans/DESIGN.md) · [繁體中文](../../../DESIGN.md) · [日本語](../ja/DESIGN.md) · [한국어](../ko/DESIGN.md) · [English](../en/DESIGN.md) · **Français** · **[Comparer les six langues](../../parallel/DESIGN.md)**

[Guide](README.md) · **Conception** · [Dictionnaire](DATA.md) · [Licence des données](RIGHTS.md) · [Licence MIT](MIT.md) · [Licence originale](../../../LICENSE)

<!-- content -->
# Catalogue des livres anciens de YoyoPop

## REQ-590 · Notices publiques et rapprochement des éditions

L’URL canonique de chaque fiche publique de l’un ou l’autre site de Shuge identifie la source. Distinguer mentions de publication, œuvres, éditions et fichiers. Ne jamais fusionner sur le seul titre ni diffuser de fichiers non autorisés. Comparer chaque notice au catalogue local, aux périodes et aux fichiers autorisés. Conserver les écarts et les incertitudes. Gérer les données publiques et les outils dans un dépôt distinct.

## REQ-590 · Révision du périmètre de diffusion

YoyoPop publie uniquement sur GitHub et Gitee, en remplacement du projet initial à trois plateformes. GitLab reste interne pour le développement et la CI/CD.

Les dépôts sont `yoyopopculture/guji-catalog` sur GitHub et `YoyoPop/guji-catalog` sur Gitee. Après chaque publication, vérifier la lecture anonyme des deux dépôts et l’identité des commits de `main`.

## REQ-598 · Synchronisation et vérification automatiques

À chaque mise à jour de la branche principale, vérifier chaque nouveau commit, les sommes de contrôle, les relations et les autorisations de diffusion des fichiers avant publication. La synchronisation est terminée quand les branches par défaut désignent le même commit et que celui-ci est lisible sans compte sur les deux sites. Après une panne réseau, ne reprendre que sur le site en retard. En cas de divergence, arrêter la publication et conserver l’historique pour examen.

Exécutez les deux commandes et comparez les identifiants de commit dans la première colonne.

```sh
git ls-remote https://github.com/yoyopopculture/guji-catalog.git HEAD refs/heads/main
git ls-remote https://gitee.com/YoyoPop/guji-catalog.git HEAD refs/heads/main
```

## REQ-599 · Source de publication et documentation multilingue

Le dépôt GitLab privé de HomeLab est la seule source de publication. La fusion dans la branche protégée `main` déclenche les contrôles et la publication par GitLab CI/CD, même si les ordinateurs personnels sont éteints. Seuls GitHub et Gitee sont publics. Chaque document se lit en six langues avec une comparaison par paragraphe. Identifiants, citations, requêtes et valeurs conservent leur forme d’origine.

## REQ-606　Résumés et sources

Conserver la signature et le lien vers le texte intégral de Shuge. Ajouter les résumés chinois interrogeables, la première validation de chaque fichier et les exclusions agrégées. Comparer chaque lot aux fichiers publics et les notices aux pages archivées. Les six guides décrivent les mêmes données.

## REQ-608　Ajouts et sources

Comparer les justificatifs de chaque ajout avec l’index public et conserver les exclusions sous forme agrégée.

## REQ-622　Septième examen · Éditions anciennes et annexes

Les trois versions des illustrations du coton sont distinctes de la version peinte. On distingue les estampages noirs, les estampages bleus et les estampages avec gravures sur bois. Treize images des documents de Wilson complètent A Naturalist in Western China.

## REQ-623　Huitième examen · Exemplaires et annexes

Six titres gagnent 31 PDF, soit 9 720 pages. Les 25 fichiers de Gu Yi Cong Shu de la bibliothèque de Tianjin excluent Ji Jiu Pian, déjà catalogué séparément. Les 100 images du recueil illustré correspondent chacune à une image du texte.

## REQ-657　Notices communes et accès par fichier

Les trois projets utilisent les mêmes notices. Le catalogue source et son historique sont distincts des statistiques actuelles du site. Les dates, descriptions et droits sont vérifiés par fichier et peuvent varier selon les éditions. Les exports hors ligne contiennent les champs publics et les agrégats.
