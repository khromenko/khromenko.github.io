# Хроменко Алексей — персональный сайт (VitePress)

Сайт-портфолио: https://khromenko.github.io
Сборка — [VitePress](https://vitepress.dev/), деплой на GitHub Pages через GitHub Actions.

## Что на сайте

- `/` — главная: краткое портфолио (сборка под ИТ-трек) — кратко, компетенции, результаты, опыт работы и реестр проектов со ссылками на карточки.
- `/projects/...` — отдельные карточки проектов по разделам: Банковские проекты, AI/агенты, ML/DL-проекты, Pet-проект.
- Верхняя панель — контакты (Telegram, Email, GitHub); слева — меню из двух уровней (категория → карточка); справа — оглавление страницы.

## Как устроено

- `docs/` — контент сайта. `docs/index.md` и `docs/projects/` генерируются скриптом из Obsidian-хранилища и вручную не правятся.
- `scripts/sync_content.py` — синхронизация из папки «Портфолио» карьерного хранилища (`2 - Мои артефакты/Портфолио/1-ИТ-менеджер/`): сборка `в.N` → `docs/index.md`, карточки `01–09` → `docs/projects/<раздел>/<slug>.md`, картинки → `docs/public/images/`, меню → `docs/.vitepress/sidebar.json`.
- `docs/.vitepress/config.mts` — настройки VitePress: шапка с контактами, меню, тёмная тема по умолчанию, поиск.
- `docs/.vitepress/theme/custom.css` — оформление (тёмная палитра как в примере BERTopic, скриншоты с подписями).
- `.github/workflows/deploy.yml` — сборка и деплой на Pages при каждом push в `main`.
- `legacy/README_github-pages_2026.12.md` — прежняя страница на GitHub Pages (одна большая README), сохранена как история.
- `docs/public/images/` — картинки (перенесены из корня репозитория `images/`).

## Локальный цикл

```bash
python3 scripts/sync_content.py     # обновить docs/ из Obsidian-хранилища
npm install                         # один раз
npm run docs:dev                    # локальный просмотр http://localhost:5173
npm run docs:build && npm run docs:preview
```

Скрипт синхронизации рассчитан на структуру хранилища рядом с репозиторием (`../../Карьерный трек - ML-инженер - 2026/2 - Мои артефакты/Портфолио`); другой путь — `python3 scripts/sync_content.py --source "…/Портфолио"`.

## Публикация

Push в `main` → GitHub Actions собирает `docs/.vitepress/dist` и публикует на GitHub Pages (Settings → Pages → Source: GitHub Actions).
