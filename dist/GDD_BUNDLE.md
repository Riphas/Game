# GDD Bundle

Scope: `all`

## Содержание

- [AGENTS.md](#file-agents-md) — 28 строк
- [data/death_messages.json](#file-data-death-messages-json) — 17 строк
- [data/faction_relations.json](#file-data-faction-relations-json) — 136 строк
- [data/loot_tiers.json](#file-data-loot-tiers-json) — 29 строк
- [docs/00_vision.md](#file-docs-00-vision-md) — 42 строк
- [docs/01_architecture.md](#file-docs-01-architecture-md) — 35 строк
- [docs/decisions.md](#file-docs-decisions-md) — 21 строк
- [docs/lore/intro_quest.md](#file-docs-lore-intro-quest-md) — 19 строк
- [docs/lore/world_and_factions.md](#file-docs-lore-world-and-factions-md) — 31 строк
- [docs/mechanics/account_persistence.md](#file-docs-mechanics-account-persistence-md) — 48 строк
- [docs/mechanics/ai_factions.md](#file-docs-mechanics-ai-factions-md) — 41 строк
- [docs/mechanics/combat_core.md](#file-docs-mechanics-combat-core-md) — 41 строк
- [docs/mechanics/crafting_and_gathering.md](#file-docs-mechanics-crafting-and-gathering-md) — 44 строк
- [docs/mechanics/death_and_revive.md](#file-docs-mechanics-death-and-revive-md) — 49 строк
- [docs/mechanics/loot_and_economy.md](#file-docs-mechanics-loot-and-economy-md) — 45 строк
- [docs/mechanics/pact_and_pvp.md](#file-docs-mechanics-pact-and-pvp-md) — 45 строк
- [docs/mechanics/progression.md](#file-docs-mechanics-progression-md) — 46 строк
- [docs/mechanics/world_events.md](#file-docs-mechanics-world-events-md) — 44 строк
- [docs/open_questions.md](#file-docs-open-questions-md) — 18 строк
- [docs/registries/enemies.md](#file-docs-registries-enemies-md) — 19 строк
- [docs/registries/factions.md](#file-docs-registries-factions-md) — 19 строк
- [docs/registries/items_and_skills.md](#file-docs-registries-items-and-skills-md) — 32 строк
- [docs/world/hubs/anarchist_capital.md](#file-docs-world-hubs-anarchist-capital-md) — 21 строк
- [docs/world/hubs/common_hub.md](#file-docs-world-hubs-common-hub-md) — 21 строк
- [docs/world/hubs/imperial_capital.md](#file-docs-world-hubs-imperial-capital-md) — 21 строк
- [docs/world/hubs/trade_capital.md](#file-docs-world-hubs-trade-capital-md) — 21 строк
- [docs/world/zones/_template/events.md](#file-docs-world-zones--template-events-md) — 19 строк
- [docs/world/zones/_template/poi.md](#file-docs-world-zones--template-poi-md) — 18 строк
- [docs/world/zones/_template/zone.md](#file-docs-world-zones--template-zone-md) — 37 строк

---

<!-- FILE: AGENTS.md -->
## FILE: AGENTS.md

# AGENTS.md

## Карта проекта

- `docs/` — модульное проектирование игры: видение, архитектура, решения, механики, мир и лор.
- `docs/registries/` — канонические реестры сущностей с стабильными `id`.
- `docs/mechanics/` — формальные правила систем.
- `docs/world/` — хабы, столицы и шаблоны зон.
- `docs/lore/` — художественный лор, не являющийся приоритетом над формальными правилами.
- `data/*.json` — числовые таблицы, матрицы и словари.
- `scripts/build_bundle.py` — сборщик документации.
- `dist/GDD_BUNDLE.md` — сгенерированный пакет документации.

## Правила модульности

Не смешивайте художественный лор с формальными правилами в механических файлах. Новая система должна описывать цель, границы, входы, состояния, краевые случаи и критерии приёмки. Связывайте системы через события из реестра архитектуры. Сущности во всех документах и данных указывайте только по стабильным `id` из соответствующих реестров: например, `imperial_union`, `bandits` или `gray`.

Используйте только стандартные относительные Markdown-ссылки вида `[название](./файл.md)`. Не используйте wiki-ссылки, canvas-файлы и Dataview-запросы. Неизвестные числа, формулы, тайминги и спорные решения обозначайте `TBD` и фиксируйте в `docs/open_questions.md`.

## Ограничения

Не редактируйте или не удаляйте содержимое `.obsidian/`; оно локальное и не является частью документации проекта. Не редактируйте `dist/GDD_BUNDLE.md` вручную.

После любых правок в `docs/` или `data/` пересобирайте пакет:

```bash
python scripts/build_bundle.py
```

---

<!-- FILE: data/death_messages.json -->
## FILE: data/death_messages.json

```json
{
  "early_death": [
    "Путь окончился раньше, чем успел начаться."
  ],
  "heroic": [
    "Падение было эпично. Последствия — нет."
  ],
  "absurd_physics": [
    "Это было предсказуемо, пока не стало физикой."
  ],
  "sacrifice": [
    "Ценой одного стала возможность многих."
  ],
  "coward": [
    "Даже трус успел добавить истории смешную репризу."
  ]
}
```

---

<!-- FILE: data/faction_relations.json -->
## FILE: data/faction_relations.json

```json
{
  "ids": [
    "imperial_union",
    "trade_alliance",
    "free_anarchists",
    "church_of_humanity",
    "survivors",
    "bandits",
    "robots",
    "mutants",
    "former",
    "black_mass"
  ],
  "relations": {
    "imperial_union": {
      "imperial_union": "TBD",
      "trade_alliance": "TBD",
      "free_anarchists": "TBD",
      "church_of_humanity": "TBD",
      "survivors": "TBD",
      "bandits": "TBD",
      "robots": "TBD",
      "mutants": "TBD",
      "former": "TBD",
      "black_mass": "TBD"
    },
    "trade_alliance": {
      "imperial_union": "TBD",
      "trade_alliance": "TBD",
      "free_anarchists": "TBD",
      "church_of_humanity": "TBD",
      "survivors": "TBD",
      "bandits": "TBD",
      "robots": "TBD",
      "mutants": "TBD",
      "former": "TBD",
      "black_mass": "TBD"
    },
    "free_anarchists": {
      "imperial_union": "TBD",
      "trade_alliance": "TBD",
      "free_anarchists": "TBD",
      "church_of_humanity": "TBD",
      "survivors": "TBD",
      "bandits": "TBD",
      "robots": "TBD",
      "mutants": "TBD",
      "former": "TBD",
      "black_mass": "TBD"
    },
    "church_of_humanity": {
      "imperial_union": "TBD",
      "trade_alliance": "TBD",
      "free_anarchists": "TBD",
      "church_of_humanity": "TBD",
      "survivors": "TBD",
      "bandits": "TBD",
      "robots": "TBD",
      "mutants": "TBD",
      "former": "TBD",
      "black_mass": "TBD"
    },
    "survivors": {
      "imperial_union": "TBD",
      "trade_alliance": "TBD",
      "free_anarchists": "TBD",
      "church_of_humanity": "TBD",
      "survivors": "TBD",
      "bandits": "TBD",
      "robots": "TBD",
      "mutants": "TBD",
      "former": "TBD",
      "black_mass": "TBD"
    },
    "bandits": {
      "imperial_union": "TBD",
      "trade_alliance": "TBD",
      "free_anarchists": "TBD",
      "church_of_humanity": "TBD",
      "survivors": "TBD",
      "bandits": "TBD",
      "robots": "TBD",
      "mutants": "TBD",
      "former": "TBD",
      "black_mass": "TBD"
    },
    "robots": {
      "imperial_union": "TBD",
      "trade_alliance": "TBD",
      "free_anarchists": "TBD",
      "church_of_humanity": "TBD",
      "survivors": "TBD",
      "bandits": "TBD",
      "robots": "TBD",
      "mutants": "TBD",
      "former": "TBD",
      "black_mass": "TBD"
    },
    "mutants": {
      "imperial_union": "TBD",
      "trade_alliance": "TBD",
      "free_anarchists": "TBD",
      "church_of_humanity": "TBD",
      "survivors": "TBD",
      "bandits": "TBD",
      "robots": "TBD",
      "mutants": "TBD",
      "former": "TBD",
      "black_mass": "TBD"
    },
    "former": {
      "imperial_union": "TBD",
      "trade_alliance": "TBD",
      "free_anarchists": "TBD",
      "church_of_humanity": "TBD",
      "survivors": "TBD",
      "bandits": "TBD",
      "robots": "TBD",
      "mutants": "TBD",
      "former": "TBD",
      "black_mass": "TBD"
    },
    "black_mass": {
      "imperial_union": "TBD",
      "trade_alliance": "TBD",
      "free_anarchists": "TBD",
      "church_of_humanity": "TBD",
      "survivors": "TBD",
      "bandits": "TBD",
      "robots": "TBD",
      "mutants": "TBD",
      "former": "TBD",
      "black_mass": "TBD"
    }
  }
}
```

---

<!-- FILE: data/loot_tiers.json -->
## FILE: data/loot_tiers.json

```json
{
  "tiers": [
    {
      "id": "gray",
      "name": "Gray",
      "numeric": "TBD"
    },
    {
      "id": "green",
      "name": "Green",
      "numeric": "TBD"
    },
    {
      "id": "blue",
      "name": "Blue",
      "numeric": "TBD"
    },
    {
      "id": "epic",
      "name": "Epic",
      "numeric": "TBD"
    },
    {
      "id": "legendary",
      "name": "Legendary",
      "numeric": "TBD"
    }
  ]
}
```

---

<!-- FILE: docs/00_vision.md -->
## FILE: docs/00_vision.md

---
id: vision
type: vision
status: draft
owner_scope: world
depends_on: []
events_emitted: []
events_consumed: []
---

# Видение проекта

## Концепция

Проект — постапокалиптическая фэнтези-MMORPG от третьего лица. Основное вдохновение: Warhammer, Аллоды Онлайн, Guild Wars 2 и Destiny 2. Бой нонтаргет с прицеливанием и уклонением.

## Игровой цикл

- сюжетная линия;
- точки интереса;
- локальные задания;
- случайные мировые события;
- крупные исследуемые зоны;
- общий хаб;
- три столицы фракций.

## Организация мира

Локации должны поддерживать независимое расширение и сочетать точечный сюжетный контент с динамическими событиями. Карта разделена на крупные зоны с собственными биомами, фракциями и врагами.

## Границы первой версии

- размер мира: `TBD`;
- число зон: `TBD`;
- число игроков на сервере: `TBD`;
- пределы подземелий: `TBD`;
- минимальный комплект стартовых механик: `TBD`.

## Связанные документы

- [Архитектура](./01_architecture.md)
- [Открытые вопросы](./open_questions.md)

---

<!-- FILE: docs/01_architecture.md -->
## FILE: docs/01_architecture.md

---
id: architecture
type: architecture
status: draft
owner_scope: core
depends_on: []
events_emitted: []
events_consumed: []
---

# Архитектура документации и модулей

## Границы модулей

Каждая механика описывается автономным документом в `docs/mechanics/`. Мир ссылается на механики и реестры, но не переписывает их формулы. Художественный лор отделён от поведения систем. Статические справочники находятся в `data/`.

## Связи между модулями

Модули взаимодействуют через единый реестр событий. Публикующий модуль не должен обращаться к внутреннему состоянию потребителя. Сущности ссылаются только на стабильные `id`.

## Единый реестр событий

| Событие | Назначение |
|---|---|
| `PlayerDowned` | Игрок переходит в состояние раненного и может быть добит или поднят |
| `PlayerExecuted` | Игрок добит другим участником с применением правил Пакта и PvP |
| `PlayerRevived` | Игрок поднят или воскрешён другим игроком или системой |
| `WeaponXpGained` | Начислен опыт владения оружием за успешное использование |
| `EventCompleted` | Динамическое или локальное событие завершено |

## Правила ссылок

- реестры фракций: [Фракции](./registries/factions.md);
- реестры врагов: [Враги](./registries/enemies.md);
- предметы и навыки: [Предметы и навыки](./registries/items_and_skills.md).

---

<!-- FILE: docs/decisions.md -->
## FILE: docs/decisions.md

---
id: decisions
type: decisions
status: accepted
owner_scope: core
depends_on: []
events_emitted: []
events_consumed: []
---

# Принятые решения

| Решение | Статус |
|---|---|
| В мире используется одна раса — люди | Принято |
| На аккаунт доступен один персонаж | Принято |
| У персонажа нет уровней и классов | Принято |
| Лут персональный: предметы и золото не передаются напрямую | Принято |
| Пакт защищает человечество от фракционного вмешательства в течение 500 лет | Принято |

Персональный лут не исключает отдельный аукцион с ограниченным перечнем товаров, который требует отдельного решения. Обмен напрямую предметами и золотом запрещён. См. [Открытые вопросы](./open_questions.md).

---

<!-- FILE: docs/lore/intro_quest.md -->
## FILE: docs/lore/intro_quest.md

---
id: lore_intro_quest
type: lore
status: draft
owner_scope: intro
depends_on:
  - docs/registries/factions.md
events_emitted:
  - EventCompleted
events_consumed: []
---

# Вводная сцена

Игрок видит деревню, сожжённую бандитами. Герой спасён торговым корпусом фракции `imperial_union`; офицер Александр принимает решение сохранить ему жизнь и предоставить место под защитой Империи.

Условие спасения состоит в подчинении офицеру и структуре корпуса. Отказ ведёт к мгновенной смерти. Подробная подача, реплики и возможность пропуска остаются `TBD`.

После спасения начинается ночной лагерь торгового корпуса. В лагере персонажа обучают собирать припасы и добывать мясо. Обучение должно проходить без уровней и классов и служить практическим вводом в [добычу и ремесло](../mechanics/crafting_and_gathering.md).

---

<!-- FILE: docs/lore/world_and_factions.md -->
## FILE: docs/lore/world_and_factions.md

---
id: lore_world_factions
type: lore
status: draft
owner_scope: lore
depends_on:
  - docs/registries/factions.md
  - docs/registries/enemies.md
events_emitted: []
events_consumed: []
---

# Мир и фракции

После забытой катастрофы мир сохранил лишь фрагменты прежней цивилизации. Три крупные столицы доминируют в структуре человеческого выживания. За пределами этих центров живут независимые общины и одиночки.

## Фракции

- `imperial_union` — Имперский союз хранит тоталитарный порядок и опирается на жёсткую иерархию.
- `trade_alliance` — Торговый Альянс управляется советом семи богатейших.
- `free_anarchists` — Вольные Анархисты признают власть силы и хрупкие договоры.

Непримыкающая к трём столицам организация `church_of_humanity` является светским культом выживания вида. Она объединяет науку и медицину. `survivors` обозначают людей вне столиц и постоянных фракционных структур.

## Пакт о защите человечества

Пакт действует 500 лет и запрещает вмешиваться во дела других фракций. В практическом смысле он должен ограничивать полномочия капитальных органов фракций вне оговорённых правил Пакта. Подробности применения к PvP и добиванию остаются `TBD`.

## Группы врагов

В мирном и военном равновесии сталкиваются `bandits`, `robots`, `mutants`, `former` и `black_mass`. Эти группы не образуют единого лагеря: они способны вступать во взаимные стычки по матрице отношений.

---

<!-- FILE: docs/mechanics/account_persistence.md -->
## FILE: docs/mechanics/account_persistence.md

---
id: mechanic_account_persistence
type: mechanic
status: draft
owner_scope: persistence
depends_on: []
events_emitted: []
events_consumed: []
---

# Привязка данных к аккаунту

## Цель и границы

Определить владельцев данных при существовании одного персонажа на аккаунт.

## Вход и предусловия

Аккаунт аутентифицирован, а запрошенная операция выполняется в допустимой локации или интерфейсе.

## Состояния и переходы

Аккаунт владеет персонажем и связанными хранилищами. Персонаж может быть переименован и визуально изменён в столице. Удаление персонажа переводит данные в сохранённое или удалённое состояние согласно таблице владельцев.

## Формулы и ссылки на data

| Данные | Владелец | Правило |
|---|---|---|
| персонаж | `account` | Один персонаж на аккаунт |
| инвентарь | `account` | Сохраняется после удаления персонажа |
| банк | `account` | Сохраняется после удаления персонажа |
| достижения | `account` | Сохраняются после удаления персонажа |
| репутации | `account` | Сохраняются после удаления персонажа |
| внешний вид | `character` | Смена пола и внешности доступна в столице |
| имя | `character` | Смена раз в месяц |

Таймер смены имени: один раз в месяц. Возможные условия ограничения смены пола и внешности: `TBD`.

## Краевые случаи

Удаление персонажа должно сохранять учётные данные, но не допускать восстановление старого персонажа под другим `id` без явной политики. Конфликт смены имени проверяется валидатором централизованно.

## Критерии приёмки

- аккаунт может иметь только одного активного персонажа;
- смена пола и внешности доступна в столице;
- смена имени не чаще одного раза в 30-дневный период (`TBD`, календарный месяц или точная длительность);
- удаление персонажа сохраняет инвентарь, банк, достижения и репутации.

---

<!-- FILE: docs/mechanics/ai_factions.md -->
## FILE: docs/mechanics/ai_factions.md

---
id: mechanic_ai_factions
type: mechanic
status: draft
owner_scope: ai
depends_on:
  - docs/registries/factions.md
  - docs/registries/enemies.md
  - data/faction_relations.json
events_emitted: []
events_consumed: []
---

# ИИ фракций

## Цель и границы

Определить взаимные стычки фракций и врагов через единую матрицу отношений.

## Вход и предусловия

Для актора известны стабильный `id`, текущее отношение и локальные цели. Матрица загружается из [faction_relations.json](../../data/faction_relations.json).

## Состояния и переходы

Актор оценивает соседей по матрице, выбирает союзную, нейтральную или враждебную реакцию, затем переходит к патрулированию, стычке или отступлению.

## Формулы и ссылки на data

Матрица содержит отношения между всеми `id` фракций и врагов. Ячейки со значением `TBD` не должны считаться нейтральными молча.

## Краевые случаи

Неизвестный `id` приводит к отказу решения или безопасному нейтральному поведению только при явной реализации. Конфликтный приоритет Пакта может перекрывать матрицу только с формальным решением.

## Критерии приёмки

- все акторы идентифицируются по реестровым `id`;
- отсутствующая матрица не вызывает случайной агрессии;
- стычки генерируются по валидным ячейкам отношений;
- спорные ячейки остаются `TBD`.

---

<!-- FILE: docs/mechanics/combat_core.md -->
## FILE: docs/mechanics/combat_core.md

---
id: mechanic_combat_core
type: mechanic
status: draft
owner_scope: combat
depends_on: []
events_emitted: []
events_consumed: []
---

# Боевая основа

## Цель и границы

Обеспечить нонтаргет-комбат от третьего лица с активным прицеливанием, уклонением и прерыванием атак. Модуль не описывает конкретный баланса оружия или тайминги кадров.

## Вход и предусловия

Персонаж находится в боеспособном состоянии, оружие разрешено контекстом локации и у действий есть необходимые ресурсы.

## Состояния и переходы

Состояния: `idle`, `aiming`, `attacking`, `dodging`, `interrupted`, `downed`. Атака запускается при прицеливании и подтверждённом вводе; уклонение переводит персонажа в защищённое состояние на время `TBD`; прерывание переводит персонажа в `interrupted`.

## Формулы и ссылки на data

- числовые параметры урона: `TBD`;
- длительность уклонения: `TBD`;
- окно прерывания: `TBD`;
- сведения о тирах оружия: [loot_tiers.json](../../data/loot_tiers.json).

## Краевые случаи

Одновременные команды уклонения и атаки разрешаются приоритетами `TBD`. Ввод во время невалидной анимации должен отбрасываться или буферизироваться согласно решению `TBD`.

## Критерии приёмки

- персонаж управляется от третьего лица без автоматического выбора цели;
- прицеливание влияет на направление атаки;
- уклонение имеет явно различимое состояние и снимается после таймаута;
- прерывание останавливает активную атаку и переводит персонажа в допустимое состояние.

---

<!-- FILE: docs/mechanics/crafting_and_gathering.md -->
## FILE: docs/mechanics/crafting_and_gathering.md

---
id: mechanic_crafting_gathering
type: mechanic
status: draft
owner_scope: crafting
depends_on:
  - docs/mechanics/progression.md
  - docs/mechanics/loot_and_economy.md
events_emitted: []
events_consumed: []
---

# Сбор и ремесло

## Цель и границы

Описать добычу ресурсов, изготовление предметов и связь с долгими профессиями.

## Вход и предусловия

Персонаж находится в допустимой зоне сбора, имеет необходимый инструмент или возможность профессии и не нарушает правила персонального лута.

## Состояния и переходы

Ресурс доступен -> персонаж собирает -> ресурс идёт в персональный инвентарь -> профессия проверяет рецепт -> предмет создаётся с валидным `id` тира.

## Формулы и ссылки на data

- виды ресурсов: `TBD`;
- инструменты: `TBD`;
- рецепты: `TBD`;
- формулы качества и времени: `TBD`;
- связь с долгими профессиями: `TBD`.

## Краевые случаи

Одновременный сбор несколькими игроками требует недвусмысленной распределительной политики `TBD`. Полный инвентарь не должен создавать неразрешённый предмет в общем луте.

## Критерии приёмки

- ресурс собирается и учитывается по стабильному `id`;
- изготовленный предмет имеет допустимый тир;
- результат привязан к персонажу;
- процесс не обходит запрет прямого обмена предметами.

---

<!-- FILE: docs/mechanics/death_and_revive.md -->
## FILE: docs/mechanics/death_and_revive.md

---
id: mechanic_death_and_revive
type: mechanic
status: draft
owner_scope: combat
depends_on:
  - docs/01_architecture.md
  - data/death_messages.json
events_emitted:
  - PlayerDowned
  - PlayerExecuted
  - PlayerRevived
events_consumed: []
---

# Смерть и воскрешение

## Цель и границы

Определить переход раненного игрока к добиванию, подъёму или воскрешению в безопасной точке или начале подземелья.

## Вход и предусловия

Игрок получает критическое состояние после урона, а команда поднимающего находится рядом и не нарушает правила [Пакта](./pact_and_pvp.md).

## Состояния и переходы

Переходы: боеспособен -> ранен (`PlayerDowned`) -> поднят (`PlayerRevived`) или добит (`PlayerExecuted`) -> воскрешение в безопасной точке или начале подземелья.

Воскрешение в безопасной точке происходит после подтверждённого выбора игрока. В начале подземелья восстановление привязано к точке входа. Таймаут раненного состояния: `TBD`.

Экран смерти выбирает случайную фразу из [data/death_messages.json](../../data/death_messages.json) по контексту `early_death`, `heroic`, `absurd_physics`, `sacrifice` или `coward`.

## Формулы и ссылки на data

- таймаут раненного состояния: `TBD`;
- условия доступности поднятия: `TBD`;
- наказания за добивание: см. [Пакт и PvP](./pact_and_pvp.md).

## Краевые случаи

Одновременный добивающий и воскрешающий игроки требуют детерминированного разрешения. Воскрешение в месте с недоступной навигацией запрещено. Случайная фраза не должна повторяться подряд при отсутствии пулла альтернатив.

## Критерии приёмки

- все переходы испускают соответствующие события;
- поднятие выполняется только допустимым игроком;
- добивание не вызывает воскрешение помимо явно разрешённого правила;
- безопасная точка и начало подземелья имеют валидную точку появления.

---

<!-- FILE: docs/mechanics/loot_and_economy.md -->
## FILE: docs/mechanics/loot_and_economy.md

---
id: mechanic_loot_economy
type: mechanic
status: draft
owner_scope: economy
depends_on:
  - docs/registries/items_and_skills.md
  - data/loot_tiers.json
events_emitted: []
events_consumed:
  - EventCompleted
---

# Лут и экономика

## Цель и границы

Реализовать персональный лут, запрет прямого обмена предметами и золотом и частично доступный аукцион.

## Вход и предусловия

Награда доступна после завершения источника лута и проверяется по редкости и правилам персональной выдачи.

## Состояния и переходы

Предмет создаётся с тировым `id`, назначается конкретному получателю, проверяется на персональную доступность и помещается в его инвентарь или очередь аукциона.

## Формулы и ссылки на data

- `gray`, `green`, `blue`, `epic`, `legendary` описаны в [loot_tiers.json](../../data/loot_tiers.json);
- шансы выпадения: `TBD`;
- формула распределения персонального лута: `TBD`;
- перечень товаров аукциона: `TBD`;
- комиссия и лимиты аукциона: `TBD`.

## Краевые случаи

Прямой обмен предметами и золотом запрещён во всех интерфейсах. Несовместимый слот или переполненный инвентарь не должен увеличивать видимость предмета для другого игрока.

## Критерии приёмки

- лут выдаётся персонально;
- предмет или золото нельзя передать напрямую другому персонажу;
- аукцион допускает только перечисленные решениями товары;
- редкость предмета соответствует одному из стабильных `id`.

---

<!-- FILE: docs/mechanics/pact_and_pvp.md -->
## FILE: docs/mechanics/pact_and_pvp.md

---
id: mechanic_pact_and_pvp
type: mechanic
status: draft
owner_scope: world_pvp
depends_on:
  - docs/lore/world_and_factions.md
  - docs/mechanics/death_and_revive.md
events_emitted:
  - PlayerExecuted
events_consumed:
  - PlayerDowned
---

# Пакт и PvP

## Цель и границы

Определить допустимость добивания раненых игроков в контексте Пакта и безопасных зон. Конкретные санкции остаются `TBD`.

## Вход и предусловия

Запрос добивания принимается только для игрока в состоянии `PlayerDowned`. Фракция добивающего и Пакт локации проверяются до применения результата.

## Состояния и переходы

Раненый игрок находится в разрешённом либо запрещённом контексте Пакта. В разрешённом контексте PvP-акт может создать `PlayerExecuted`. В безопасной зоне добивание запрещено и не должно изменять состояние жертвы.

## Формулы и ссылки на data

- продолжительность Пакта: 500 лет по [решениям](../decisions.md);
- матрица отношений фракций: [faction_relations.json](../../data/faction_relations.json);
- санкции за нарушение Пакта: `TBD`;
- границы зон PvP: `TBD`.

## Краевые случаи

Совместимость добивания с Пактом противоречива и помечена `TBD`. Неизвестные сценарии должны запретить действие fail-safe или обработать отдельно только после принятия решения.

## Критерии приёмки

- в безопасной зоне добивание невозможно;
- игроки вне разрешённых зон не получают скрытое право добивания;
- `PlayerExecuted` испускается только после полного одобрения контекста;
- решение фракционных властей не переопределяет штатные правила локальной зоны без явной конфигурации.

---

<!-- FILE: docs/mechanics/progression.md -->
## FILE: docs/mechanics/progression.md

---
id: mechanic_progression
type: mechanic
status: draft
owner_scope: progression
depends_on:
  - docs/registries/items_and_skills.md
  - docs/01_architecture.md
events_emitted:
  - WeaponXpGained
events_consumed: []
---

# Прогрессия

## Цель и границы

Создать развитие персонажа без уровней и классов через очки развития, таланты человека и владение оружием.

## Вход и предусловия

Существуют очки развития и доступный набор талантов. Прокачка оружия учитывает успешное использование и не должна зависеть от случайной передачи предмета.

## Состояния и переходы

Персонаж распределяет очки развития по применимым талантам; владение оружием растёт при `WeaponXpGained`; профессии развиваются только по отдельным правилам долгой профессии `TBD`.

## Формулы и ссылки на data

- источник очков развития: `TBD`;
- стоимость и пределы талантов: `TBD`;
- формула владения оружием: `TBD`;
- перечень видов оружия: `TBD`;
- перечень и скорость долгих профессий: `TBD`.

## Краевые случаи

Класс или пресет не создаётся как скрытая категория. Сброс талантов и миграция очков требуют отдельного решения. Долгие профессии не должны обходить запрет прямого обмена предметами.

## Критерии приёмки

- нет числового уровня персонажа;
- нет фиксированных классов;
- очки развития расходуются на подтверждённые таланты;
- опыт оружия получается только при допустимом использовании;
- каждое оружие и профессия имеет стабильный `id`.

---

<!-- FILE: docs/mechanics/world_events.md -->
## FILE: docs/mechanics/world_events.md

---
id: mechanic_world_events
type: mechanic
status: draft
owner_scope: world_events
depends_on:
  - docs/01_architecture.md
events_emitted:
  - EventCompleted
events_consumed: []
---

# Мировые события

## Цель и границы

Описать динамические события на карте с масштабированием, таймерами и наградами.

## Вход и предусловия

Событие привязано к зоне, доступной для активации, и имеет допустимое состояние участников.

## Состояния и переходы

Событие проходит состояния `inactive`, `announced`, `active`, `completed`, `failed`. Завершение испускает `EventCompleted`; награды выдаются после финального расчёта.

## Формулы и ссылки на data

- масштабирование по числу игроков: `TBD`;
- длительность предупреждения: `TBD`;
- длительность активности: `TBD`;
- формула награды: `TBD`;
- временные окна повторения: `TBD`.

## Краевые случаи

Потеря части участников не должна ломать состояние события. При переполнении зоны применить политику `TBD`. Событие вне зоны завершения считается только отменённым или проваленным после явного правила.

## Критерии приёмки

- событие имеет детерминированные состояния;
- таймеры имеют объявленную границу;
- награда выдаётся один раз;
- завершение испускает `EventCompleted`.

---

<!-- FILE: docs/open_questions.md -->
## FILE: docs/open_questions.md

---
id: open_questions
type: open_questions
status: draft
owner_scope: core
depends_on: []
events_emitted: []
events_consumed: []
---

# Открытые вопросы

| ID | Вопрос / противоречие | Статус |
|---|---|---|
| pact_pvp | Совместимость добивания игроков с Пактом: когда добивание допустимо, кто считается нарушителем и какие действия следуют за нарушением | `TBD` |
| long_professions | Какую роль имеют долгие профессии при запрете прямого обмена предметами и золотом | `TBD` |
| intro_bandit | Как подавать стартовую сцену с бандитом: сценарный контроль камеры, выбор реплик, пропуск и последствия | `TBD` |
| auction_goods | Перечень товаров и правил вывода ценностей через частичный аукцион | `TBD` |

---

<!-- FILE: docs/registries/enemies.md -->
## FILE: docs/registries/enemies.md

---
id: enemy_registry
type: registry
status: draft
owner_scope: enemies
depends_on: []
events_emitted: []
events_consumed: []
---

# Реестр врагов

| id | Название | Описание |
|---|---|---|
| `bandits` | Бандиты | Люди и вооружённые отряды вне закона |
| `robots` | Роботы | Автономные и полуавтономные машины |
| `mutants` | Мутанты | Существа и виды с изменённой физиологией |
| `former` | Прежние | Сущности бывшего человечества |
| `black_mass` | Чёрная масса | Коллективная или расплывчатая враждебная форма |

---

<!-- FILE: docs/registries/factions.md -->
## FILE: docs/registries/factions.md

---
id: faction_registry
type: registry
status: draft
owner_scope: factions
depends_on: []
events_emitted: []
events_consumed: []
---

# Реестр фракций

| id | Название | Описание |
|---|---|---|
| `imperial_union` | Имперский союз | Тоталитарный порядок и жёсткая иерархия |
| `trade_alliance` | Торговый Альянс | Совет семи богатейших |
| `free_anarchists` | Вольные Анархисты | Власть силы и хрупкий договор |
| `church_of_humanity` | Церковь человечества | Светский культ выживания вида, науки и медицины |
| `survivors` | Выжившие | Люди вне столиц и постоянных фракционных структур |

---

<!-- FILE: docs/registries/items_and_skills.md -->
## FILE: docs/registries/items_and_skills.md

---
id: item_skill_registry
type: registry
status: draft
owner_scope: items_skills
depends_on:
  - data/loot_tiers.json
events_emitted: []
events_consumed: []
---

# Реестр предметов и навыков

## Тиры лута

| id | Назначение |
|---|---|
| `gray` | Серый, базовый или низкий ранг |
| `green` | Зелёный, обычный улучшенный ранг |
| `blue` | Синий, редкий ранг |
| `epic` | Эпический ранг |
| `legendary` | Легендарный ранг |

Числовые характеристики тиров находятся в [loot_tiers.json](../../data/loot_tiers.json).

## Виды оружия

Перечень стабильных `id` видов оружия: `TBD`. Обратный синхрон с таблицами навыков должен быть выполнен до наполнения мира предметами.

## Профессии

Перечень стабильных `id` долгих профессий: `TBD`. Ограничения и формулы прокачки описаны в [Прогрессии](../mechanics/progression.md).

---

<!-- FILE: docs/world/hubs/anarchist_capital.md -->
## FILE: docs/world/hubs/anarchist_capital.md

---
id: anarchist_capital
type: world
status: draft
owner_scope: world
depends_on:
  - docs/registries/factions.md
events_emitted: []
events_consumed: []
---

# Столица Вольных Анархистов

## Паспорта

- фракция: `free_anarchists`;
- визуальный стиль: фортификация силы и хрупкие договорные зоны, `TBD`;
- доступные сервисы: `TBD`;
- безопасная зона: `TBD`;
- точка смены внешности: `TBD`;
- аукцион: `TBD`.

---

<!-- FILE: docs/world/hubs/common_hub.md -->
## FILE: docs/world/hubs/common_hub.md

---
id: world_common_hub
type: world
status: draft
owner_scope: world
depends_on: []
events_emitted: []
events_consumed: []
---

# Общий хаб

## Паспорта

- визуальный стиль: `TBD`;
- доступные сервисы: `TBD`;
- безопасная зона: `TBD`;
- связь с Пактом: `TBD`;
- точки появления: `TBD`.

Общий хаб должен служить нейтральной точкой встречи крупных зон. Конкретная география, сервисный набор и ограничения Пакта требуют решения.

---

<!-- FILE: docs/world/hubs/imperial_capital.md -->
## FILE: docs/world/hubs/imperial_capital.md

---
id: imperial_capital
type: world
status: draft
owner_scope: world
depends_on:
  - docs/registries/factions.md
events_emitted: []
events_consumed: []
---

# Столица Имперского союза

## Паспорта

- фракция: `imperial_union`;
- визуальный стиль: тоталитарная иерархия, строгая архитектура, `TBD`;
- доступные сервисы: `TBD`;
- безопасная зона: `TBD`;
- точка смены внешности: `TBD`;
- аукцион: `TBD`.

---

<!-- FILE: docs/world/hubs/trade_capital.md -->
## FILE: docs/world/hubs/trade_capital.md

---
id: trade_capital
type: world
status: draft
owner_scope: world
depends_on:
  - docs/registries/factions.md
events_emitted: []
events_consumed: []
---

# Столица Торгового Альянса

## Паспорта

- фракция: `trade_alliance`;
- визуальный стиль: торговая роскошь и оформление совета семи богатейших, `TBD`;
- доступные сервисы: `TBD`;
- безопасная зона: `TBD`;
- точка смены внешности: `TBD`;
- аукцион: `TBD`.

---

<!-- FILE: docs/world/zones/_template/events.md -->
## FILE: docs/world/zones/_template/events.md

---
id: zone_events_template
type: events_template
status: draft
owner_scope: world
depends_on:
  - docs/mechanics/world_events.md
events_emitted:
  - EventCompleted
events_consumed: []
---

# Шаблон зональных событий

| `id` события | Триггер | Масштабирование | Таймеры | Награды |
|---|---|---|---|---|
| `TBD` | `TBD` | `TBD` | `TBD` | `TBD` |

Любое завершение испускает `EventCompleted`. Формальные правила расположены в [world_events.md](../../../mechanics/world_events.md).

---

<!-- FILE: docs/world/zones/_template/poi.md -->
## FILE: docs/world/zones/_template/poi.md

---
id: poi_template
type: poi_template
status: draft
owner_scope: world
depends_on:
  - docs/world/zones/_template/zone.md
events_emitted: []
events_consumed: []
---

# Шаблон точек интереса

| `id` точки | Тип | Фракция / враги | Описание | Состояние Пакта |
|---|---|---|---|---|
| `TBD` | `TBD` | `TBD` | `TBD` | `TBD` |

Точка интереса должна ссылаться только на уже существующие стабильные `id` фракций и врагов.

---

<!-- FILE: docs/world/zones/_template/zone.md -->
## FILE: docs/world/zones/_template/zone.md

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

---
