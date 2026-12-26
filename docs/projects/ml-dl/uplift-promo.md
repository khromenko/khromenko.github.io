---
title: "Uplift-модель для промо: рост Qini на 30%, значимый эффект только на новых клиентах +11.6%"
---

# Uplift-модель для промо: рост Qini на 30%, значимый эффект только на новых клиентах +11.6%

**Период:** июнь — июль 2026. Проект курса «ML-инженер с опытом», Яндекс.Практикум.
**Что сделал:** EDA со статистической проверкой, baseline, три uplift-модели, CatBoost/XGBoost, autofeat, Optuna, MLflow, класс инференса.
**Результат:** uplift@30 — 0.0346 у R-learner против 0.0317 baseline; Qini +30.25% у uplift-дерева; значимый эффект только у новых клиентов +11.61%. Проект принят ревьюером.
**Стек:** Python, pandas, scikit-learn, sklift, causalml, CatBoost, XGBoost, autofeat, Optuna, MLflow, Docker.
**Ссылка:** https://github.com/khromenko/mle-uplift-final-project-2025
<figure class="shot"><img src="/images/Проект 6 - uplift -qini-curve.png" width="700" alt=""><figcaption>Qini- и uplift-кривые: сравнение модели с baseline.</figcaption></figure>

<figure class="shot"><img src="/images/Проект 6 - uplift - models-compare.png" width="500" alt=""><figcaption>Сравнение метрик на разных моделях</figcaption></figure>
