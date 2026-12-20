---
id: zone_template
type: zone_template
status: draft
owner_scope: world
depends_on:
  - docs/registries/factions.md
  - docs/registries/enemies.md
events_emitted:
  - EventCompleted
events_consumed: []
---

# Шаблон зоны

## Паспорт зоны

- стабильный `id`: `TBD`;
- название: `TBD`;
- биом: `TBD`;
- фракции: `TBD`;
- враги: `TBD`;
- время существования: `TBD`;
- действие Пакта: `TBD`;
- добивание: `TBD`.

## Точки интереса

Задачи и объекты описываются в [poi.md](./poi.md). Фактические точки используют стабильные `id`.

## Локальные задания

Локальные задания и их переходы определяются в отдельном документе зоны или в форме `TBD`.

## Случайные ивенты

События описываются в [events.md](./events.md). Завершение испускает `EventCompleted`.
