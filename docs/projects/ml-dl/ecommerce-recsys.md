---
title: "Полный цикл рекомендательной системы для e-commerce: ALS + контентные кандидаты, CatBoost-ранжирование, FastAPI, Airflow, MLflow, мониторинг и quality gate"
---

# Полный цикл рекомендательной системы для e-commerce: ALS + контентные кандидаты, CatBoost-ранжирование, FastAPI, Airflow, MLflow, мониторинг и quality gate

**Период:** июль — август 2026. Финальный проект курса «ML-инженер с опытом», Яндекс.Практикум.
**Что сделал:** двухстадийная рекомендательная система: ALS + контентные + популярные кандидаты → CatBoost-ранжирование; FastAPI-сервис; Airflow-пайплайн; MLflow; Prometheus/Grafana; quality gate с автоматическим сравнением метрик перед релизом.
**Масштаб данных:** 1 669 категорий, 416 тыс. товаров, 20,7 млн характеристик, 2,7 млн событий взаимодействия.
**Результат:** ALS top-100 — NDCG@100 19.68%, coverage 7.26%; после ранжирования top-10 — precision 0.43%, recall 2.31%, coverage 49.97%. Проект принят ревьюером.
**Стек:** Python, pandas, polars, implicit/ALS, FAISS, CatBoost, Optuna, MLflow, Airflow, FastAPI, Docker, Prometheus, Grafana, pytest.
**Ссылка:** https://github.com/khromenko/mle-pr-final
<figure class="shot"><img src="/images/Проект 5 - recsys - grafana-dashboard.jpg" width="700" alt=""><figcaption>Мониторинг рекомендательного сервиса: успешные, пустые и ошибочные запросы.</figcaption></figure>

<figure class="shot"><img src="/images/Проект 5 - recsys - EDA - events-by-date.png" width="700" alt=""><figcaption>EDA - график динамики событий по датам</figcaption></figure>
