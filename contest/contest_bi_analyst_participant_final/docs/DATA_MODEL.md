# Data Model

## Базовые таблицы

- `base_events.csv`: 1 строка = 1 событие, ключ `event_id`.
- `base_regions.csv`: 1 строка = 1 регион/организация, ключ `region_id`.
- `base_fact_results.csv`: 1 строка = 1 результат, ключ `result_id`, внешние ключи `event_id`, `comp_id`, `region_id`.
- `base_news_text.csv`: 1 строка = 1 news/summary, ключ `news_id`, внешний ключ `event_id`.
- `base_competency_text_full.csv`: полный текстовый слой по компетенциям, внешний ключ `comp_id`.
- `ref_stage_type.csv` / `ref_stage_type.xlsx`: справочник этапов, ключ `stage_type_code`.

## HTML-слой модуля A

- `module_a_html/competencies/registry.html`: реестр компетенций.
- `module_a_html/competencies/*.html`: карточки компетенций с минимальным набором HTML-атрибутов.

## Ожидаемый результат модуля A

- `stg_competency_html`: справочник компетенций, извлечённый из HTML.
- `stg_competency_event_link`: связи `компетенция -> событие` по HTML-ссылкам.
- `stg_fact_results_enriched`: факт результатов, обогащённый HTML-атрибутами компетенции.
