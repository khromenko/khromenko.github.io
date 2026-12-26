---
title: "Мультимодальная нейросеть оценки калорийности: BERT + MobileNet, cross-attention, MAE 34.3 ккал при цели < 50"
---

# Мультимодальная нейросеть оценки калорийности: BERT + MobileNet, cross-attention, MAE 34.3 ккал при цели < 50

**Период:** ноябрь 2026. Проект курса «Инженер по глубокому обучению нейросетей», Яндекс.Практикум.
**Что сделал:** мультимодальная модель BERT + MobileNet, cross-attention текста и изображения, головы для ингредиентов, массы и калорийности; анализ ошибок.
**Результат:** MAE 34.29 ккал при цели < 50. Проект принят ревьюером.
**Стек:** PyTorch, transformers (BERT), torchvision (MobileNet), pandas, numpy, matplotlib.
**Ссылка:** https://github.com/khromenko/dle-project-sprint-4-food-calrories

<figure class="shot"><img src="/images/Проект 7 - калорийность - learning curve.png" width="700" alt=""><figcaption>График обучения</figcaption></figure>

<figure class="shot"><img src="/images/Проект 7 - калорийность - примеры.png" width="1050" alt=""><figcaption>Примеры предсказаний: фото блюда, состав и оценка калорийности.</figcaption></figure>
