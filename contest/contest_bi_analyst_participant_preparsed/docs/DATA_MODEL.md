# Data Model

## Базовые таблицы

- `base_events.csv`: 1 строка = 1 событие, ключ `event_id`.
- `base_regions.csv`: 1 строка = 1 регион/организация, ключ `region_id`.
- `base_fact_results.csv`: 1 строка = 1 результат, ключ `result_id`, внешние ключи `event_id`, `comp_id`, `region_id`.
- `base_news_text.csv`: 1 строка = 1 news/summary, ключ `news_id`, внешний ключ `event_id`.
- `base_competency_text_full.csv`: полный текстовый слой по компетенциям, внешний ключ `comp_id`.
- `ref_stage_type.csv` / `ref_stage_type.xlsx`: справочник этапов, ключ `stage_type_code`.

## Готовый результат модуля A

- `stg_tables/stg_competency_html.csv`: эталонный справочник компетенций из HTML.
- `stg_tables/stg_competency_event_link.csv`: эталонные связи `компетенция -> событие`.
- `stg_tables/stg_fact_results_enriched.csv`: эталонно обогащённый факт результатов.
