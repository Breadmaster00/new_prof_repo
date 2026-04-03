# Preparsed Participant Bundle

Резервный конкурсный набор для участников, которые не выполняют HTML-парсинг модуля A.

В состав входят:

- `base_tables/` — тот же базовый слой, что и в финальном participant bundle;
- `stg_tables/` — готовый эталонный результат модуля A:
  - `stg_competency_html.csv`
  - `stg_competency_event_link.csv`
  - `stg_fact_results_enriched.csv`
- `docs/` — краткое описание структуры и ключей;
- `db/` — шаблон схемы `team_<ID>` и manifest загрузки.

Эта версия предназначена как стартовый набор для модулей B–E и как резервный датасет.
HTML-слой в набор не включён намеренно.
