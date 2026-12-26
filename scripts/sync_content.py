#!/usr/bin/env python3
"""Синхронизация контента сайта из Obsidian-хранилища в docs/ VitePress.

Источник (по умолчанию — папка «Портфолио» карьерного хранилища рядом с репозиторием):
  * «тонкая» сборка под ИТ-трек: 1-ИТ-менеджер/Портфолио - ИТ-менеджер (в.3_2026.12.26).md
    → docs/index.md (главная страница сайта; реестр проектов — со ссылками на карточки)
  * карточки проектов в 1-ИТ-менеджер/<раздел>/*.md
    → docs/projects/<ключ раздела>/<slug>.md
  * картинки из images/ → docs/public/images/
  * docs/.vitepress/sidebar.json — меню из двух уровней: категория → карточка

Разметка Obsidian конвертируется:
  ![[Картинка.png|700]]  +  следующая строка *подпись*
      → <figure class="shot"><img ...><figcaption>…</figcaption></figure>
  [[Имя карточки]] / [[Имя карточки|подпись]] → [подпись](/projects/<раздел>/<slug>)
  раздел «## Содержание» в главной выбрасывается (оглавление справа даёт сам VitePress)

Запуск:
    python3 scripts/sync_content.py            # из корня репозитория
    python3 scripts/sync_content.py --source "…/2 - Мои артефакты/Портфолио"
"""
from __future__ import annotations

import argparse
import html
import json
import pathlib
import re
import shutil
import sys

REPO = pathlib.Path(__file__).resolve().parents[1]
DOCS = REPO / "docs"
DEFAULT_SOURCE = (
    REPO.parents[1] / "Карьерный трек - ML-инженер - 2026" / "2 - Мои артефакты" / "Портфолио"
)
BUILD_DIR = "1-ИТ-менеджер"
INDEX_NAME = "Портфолио - ИТ-менеджер (в.3_2026.12.26).md"

# раздел (папка в сборке) → (ключ URL, заголовок категории в меню)
SECTIONS = [
    ("Банковские проекты", "bank", "Банковские проекты"),
    ("AI", "ai", "AI/агенты"),
    ("ML-DL", "ml-dl", "ML/DL-проекты"),
    ("Pet-проект", "pet", "Pet-проект"),
]

# имя файла карточки (без .md) → (slug, подпись в меню)
CARDS = {
    "01 - Запуск white-label кошелька": ("white-label-wallet", "01 · Запуск white-label кошелька"),
    "02 - Партнёрские продажи кредитных карт": ("partner-credit-cards", "02 · Партнёрские продажи кредитных карт"),
    "03 - Стрим Кредитные карты": ("credit-cards-stream", "03 · Стрим «Кредитные карты»"),
    "04 - RAG ассистент руководителя проекта": ("rag-assistant", "04 · RAG-ассистент руководителя проекта"),
    "05 - Минимальный AI-агент с нуля (TinyAgent)": ("tiny-agent", "05 · Минимальный AI-агент (TinyAgent)"),
    "06 - Мультимодальная оценка калорийности": ("food-calories", "06 · Оценка калорийности блюд"),
    "07 - Рекомендательная система e-commerce": ("ecommerce-recsys", "07 · Рекомендательная система e-commerce"),
    "08 - Uplift-модель для промо": ("uplift-promo", "08 · Uplift-модель для промо"),
    "09 - Система эксплуатации коттеджных посёлков": ("estate-management", "09 · Эксплуатация коттеджных посёлков"),
}

IMG_EXT = {".png", ".jpg", ".jpeg", ".svg", ".webp"}
EMBED_RE = re.compile(r"^!\[\[([^|\]]+?)(?:\|(\d+))?\]\]$")
CAPTION_RE = re.compile(r"^\*([^*].*?)\*\s*$")
WIKILINK_RE = re.compile(r"(?<!!)\[\[([^\]]+?)\]\]")


def fail(msg: str) -> None:
    print(f"ОШИБКА: {msg}", file=sys.stderr)
    sys.exit(1)


def quote_title(title: str) -> str:
    return json.dumps(title, ensure_ascii=False)


def add_frontmatter(body: str) -> str:
    lines = body.split("\n")
    h1 = next((l for l in lines if l.startswith("# ")), None)
    if not h1:
        fail("в файле нет заголовка H1")
    title = h1[2:].strip()
    return f"---\ntitle: {quote_title(title)}\n---\n\n{body}"


def strip_toc(body: str) -> str:
    """Убрать раздел «## Содержание» вместе с его списком."""
    out, skip = [], False
    for line in body.split("\n"):
        if line.strip() == "## Содержание":
            skip = True
            continue
        if skip and line.startswith("## "):
            skip = False
        if not skip:
            out.append(line)
    return "\n".join(out).strip() + "\n"


def convert_embeds(text: str, images_dir: pathlib.Path, missing: list[str]) -> str:
    """![[файл|ширина]] + *подпись* → <figure class="shot">…</figure>."""
    lines = text.split("\n")
    out: list[str] = []
    i = 0
    while i < len(lines):
        m = EMBED_RE.match(lines[i].strip())
        if not m:
            out.append(lines[i])
            i += 1
            continue
        name, width = m.group(1).strip(), m.group(2) or "700"
        if not (images_dir / name).is_file():
            missing.append(name)
        caption, j = None, i + 1
        if j < len(lines):
            cm = CAPTION_RE.match(lines[j].strip())
            if cm:
                caption = cm.group(1).strip()
                j += 1
        fig = f'<figure class="shot"><img src="/images/{html.escape(name, quote=True)}" width="{width}" alt="">'
        if caption:
            fig += f"<figcaption>{html.escape(caption, quote=False)}</figcaption>"
        fig += "</figure>"
        out.append(fig)
        # проглотить пустые строки после figure, чтобы не плодить разрывы
        while j < len(lines) and lines[j].strip() == "":
            j += 1
        if j < len(lines):
            out.append("")
        i = j
    return "\n".join(out)


def convert_wikilinks(text: str, routes: dict[str, str], unresolved: list[str]) -> str:
    def repl(m: re.Match) -> str:
        raw = m.group(1).strip()
        target, _, alias = raw.partition("|")
        target, alias = target.strip(), alias.strip()
        if target in routes:
            label = alias or target
            return f"[{label}]({routes[target]})"
        unresolved.append(raw)
        return m.group(0)

    return WIKILINK_RE.sub(repl, text)


def convert_markdown(
    text: str,
    images_dir: pathlib.Path,
    source_name: str,
    is_index: bool,
    routes: dict[str, str],
) -> str:
    missing, unresolved = [], []
    text = text.replace("\r\n", "\n")
    if is_index:
        text = strip_toc(text)
    text = convert_embeds(text, images_dir, missing)
    text = convert_wikilinks(text, routes, unresolved)
    if missing:
        fail(f"{source_name}: не найдены файлы картинок: {', '.join(missing)}")
    if unresolved:
        fail(f"{source_name}: ссылки не на карточки (добавьте их в CARDS или уберите): {unresolved}")
    return add_frontmatter(text.strip() + "\n")


def collect_cards(build: pathlib.Path) -> tuple[dict[str, str], list[tuple[str, str, list[tuple[pathlib.Path, str, str]]]]]:
    """Собрать карточки по разделам. Возвращает маршруты (stem → /projects/…) и разделы для меню."""
    routes: dict[str, str] = {}
    sections: list[tuple[str, str, list[tuple[pathlib.Path, str, str]]]] = []
    for folder, key, label in SECTIONS:
        section_dir = build / folder
        if not section_dir.is_dir():
            fail(f"нет папки раздела: {section_dir}")
        cards = []
        for card in sorted(section_dir.glob("*.md")):
            stem = card.stem
            if stem not in CARDS:
                fail(f"новая карточка «{stem}» — добавьте её в CARDS скрипта sync_content.py")
            slug, menu_label = CARDS[stem]
            routes[stem] = f"/projects/{key}/{slug}"
            cards.append((card, slug, menu_label))
        sections.append((key, label, cards))
    return routes, sections


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    ap.add_argument("--source", default=str(DEFAULT_SOURCE), help="папка «Портфолио» в хранилище")
    args = ap.parse_args()

    source = pathlib.Path(args.source)
    build = source / BUILD_DIR
    images_dir = source / "images"
    if not (build / INDEX_NAME).is_file():
        fail(f"нет файла сборки: {build / INDEX_NAME}")
    if not images_dir.is_dir():
        fail(f"нет папки с картинками: {images_dir}")

    routes, sections = collect_cards(build)
    index_md = convert_markdown(
        (build / INDEX_NAME).read_text(encoding="utf-8"), images_dir, INDEX_NAME, True, routes
    )
    pages: dict[str, str] = {}
    sidebar: list[dict] = [{"text": "Портфолио", "items": [{"text": "Главная — краткое портфолио", "link": "/"}]}]

    for key, label, cards in sections:
        items = []
        for card, slug, menu_label in cards:
            body = convert_markdown(card.read_text(encoding="utf-8"), images_dir, card.stem, False, routes)
            pages[f"projects/{key}/{slug}.md"] = body
            items.append({"text": menu_label, "link": f"/projects/{key}/{slug}"})
        sidebar.append({"text": label, "collapsed": False, "items": items})

    # docs/projects — генерируемая зона: чистим целиком
    projects = DOCS / "projects"
    if projects.exists():
        shutil.rmtree(projects)
    for rel, body in pages.items():
        p = DOCS / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(body, encoding="utf-8")
    (DOCS / "index.md").write_text(index_md, encoding="utf-8")

    # картинки
    pub_images = DOCS / "public" / "images"
    if pub_images.exists():
        shutil.rmtree(pub_images)
    pub_images.mkdir(parents=True, exist_ok=True)
    copied = 0
    for img in sorted(images_dir.iterdir()):
        if img.is_file() and img.suffix.lower() in IMG_EXT:
            shutil.copy2(img, pub_images / img.name)
            copied += 1

    (DOCS / ".vitepress" / "sidebar.json").write_text(
        json.dumps(sidebar, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )
    print(f"Готово: index.md + {len(pages)} карточек, картинок скопировано: {copied}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
