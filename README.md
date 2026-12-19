# R.E.P.O. Mod Skills

Навыки для Codex по созданию и проверке модов R.E.P.O. Практические примеры взяты из разработки Обручника, Boobees Valuables и Boobees Suits. Версии и числа в кейсах относятся к указанным сборкам. Для новой задачи сверяйте установленную игру и зависимости.

Скопируйте нужную папку навыка целиком в каталог навыков агента. Папка содержит `SKILL.md` и, где нужно, `references/`. В Codex можно вызвать установленный навык по имени, например `$repo-mod-new-monster`. Для набора конкретного проекта используйте `.agents/skills/<имя-навыка>/` в его рабочем дереве.

## Blender и Meshy

| Навык | Когда применять | Что проверить |
| --- | --- | --- |
| [blender-modeler](https://github.com/calebrisc/blender-modeler/tree/c8f245982108e2627972768d4311cbe172b58137) | Один проп по референсу с заданными габаритами, например шкаф или прибор. Согласуйте силуэт, пропорции и подвижные части, соберите черновую форму и сверьте её перед детализацией. | Размеры, стыки деталей и одинаковые ортографические и игровые ракурсы. Для дверцы проверьте ось вращения и свободный ход в Unity. |
| [blender-game-assets](https://github.com/setcodes/gamedev-skills/tree/096c224aa498a789fa99d476583029fcb9f538e1/skills/blender-game-assets) | Подготовка модели из Meshy к игре. Соберите лёгкую сетку по силуэту и габаритам исходника, перенесите мелкий рельеф и износ в текстуры. | Сравнение с исходником без текстур и с материалами. Проверьте UV-швы, нормали и читаемость после импорта в Unity. |

Оба навыка можно применять последовательно к одному пропу. Для `blender-modeler` доступен фоновый запуск Blender. Штатный режим `blender-game-assets` использует Blender Lab MCP и Blender 5.1+. При работе в Blender 4.5 используйте его порядок подготовки low-poly, UV и запекания через Blender Python. Сверяйте результат на одном ассете до обработки всей серии.

## Дизайн и карты

[Карты и 3D](maps-3d/README.md) — 12 навыков от разбора референсов и выбора инструмента до проверки игровых маршрутов и готовых моделей. В комплекте есть скрипт для расчёта общего просвета двух проёмов и подборка внешних инструментов.

| Навык | Когда применять |
| --- | --- |
| [game-designer](https://github.com/setcodes/gamedev-skills/tree/main/skills/game-designer) | Согласование механик, прогрессии, комнат и сценариев игрового теста до производства |
| [procedural-gen](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/blob/main/skills/disciplines/procedural-gen/SKILL.md) | Генерация комнат, раскладки и лута. Проверяйте воспроизводимость на одинаковых сидах, достижимость маршрутов и фактические габариты проходов. |
| `contour4-photon-coop` | Локальный навык «Контура-4» для диагностики синхронизации порталов и других механик карты. Дополняет общий навык парных тестов. |

## Наборы проектов

Общая часть включает навыки из раздела «Общие навыки», оба навыка Blender, `game-designer`, `unity-physics`, `unity-performance` и `unity-testing`.

| Проект | Что подключать дополнительно |
| --- | --- |
| Контур-4 | `procedural-gen`, `unity-navmesh`, `contour4-photon-coop` и раздел «Ценности» для мода предметов |
| Обручник | Навыки рабочего процесса из `repo-modding/process/skills/`, `unity-navmesh`, движение и кооператив монстра из этого каталога |
| Village of Fools Cosmetics | Раздел «Косметика» |
| Boobees Suits | Раздел «Косметика» |
| Boobees Valuables | Раздел «Ценности» |

Для одноимённых навыков рабочего процесса Обручника источником служит `repo-modding/process/skills/`. Правила генерации карты, габариты проходов и критерии для тележки и врагов храните в документации карты.

## Unity

[Навыки Unity](unity/README.md) включают руководства по физике, NavMesh, профилированию и Unity Test Framework.

## Монстры

| Навык | Когда применять |
| --- | --- |
| [repo-mod-new-monster](monsters/repo-mod-new-monster/SKILL.md) | Идея, исследование игры и выбор первого игрового сценария |
| [repo-mod-visual-design](monsters/repo-mod-visual-design/SKILL.md) | Концепт, референсы для 3D и подробный дизайн |
| [repo-mod-spec](monsters/repo-mod-spec/SKILL.md) | Наблюдаемые требования, критерии и задачи |
| [repo-mod-asset-production](monsters/repo-mod-asset-production/SKILL.md) | Модель, риг, анимация, звук, физические опоры и импорт |
| [repo-mod-implementation](monsters/repo-mod-implementation/SKILL.md) | Плагин, prefab, регистрация, спавн, здоровье и жизненный цикл |
| [repo-mod-monster-movement](monsters/repo-mod-monster-movement/SKILL.md) | Роуминг, погоня, двери, опоры, застревания и нагрузка |
| [repo-mod-monster-combat-coop](monsters/repo-mod-monster-combat-coop/SKILL.md) | Телеграф, контакты, урон, прерывания и синхронизация |
| [repo-mod-acceptance](monsters/repo-mod-acceptance/SKILL.md) | Тесты, проверка пакета в игре, приёмка и передача результата |

## Ценности (valuables)

| Навык | Когда применять |
| --- | --- |
| [repo-mod-valuable-design](valuables/repo-mod-valuable-design/SKILL.md) | Идея, штатный аналог, баланс и задание на модель |
| [repo-mod-valuable-prefab](valuables/repo-mod-valuable-prefab/SKILL.md) | Модель, физика, стоимость, габариты спавна и регистрация REPOLib |
| [repo-mod-valuable-interactions](valuables/repo-mod-valuable-interactions/SKILL.md) | Особые эффекты, производные предметы, цена и синхронизация в кооперативе |
| [repo-mod-valuable-verification](valuables/repo-mod-valuable-verification/SKILL.md) | Естественный спавн, штатный хват, повреждения, сдача и кооперативные проверки |

## Косметика (cosmetics)

| Навык | Когда применять |
| --- | --- |
| [repo-mod-cosmetic-fit](cosmetics/repo-mod-cosmetic-fit/SKILL.md) | Замеры семибота, посадка по ригу, 3D-модели и стыки в движении |
| [repo-mod-cosmetic-prefab](cosmetics/repo-mod-cosmetic-prefab/SKILL.md) | Слоты, Unity prefab, материалы, миниатюры и регистрация |
| [repo-mod-cosmetic-verification](cosmetics/repo-mod-cosmetic-verification/SKILL.md) | Проверка меню, анимаций, физики в кооперативе и архива |

## Общие навыки

| Навык | Когда применять |
| --- | --- |
| [repo-mod-toolchain](basic/repo-mod-toolchain/SKILL.md) | Проверка окружения, инструментов и локальных API |
| [repo-mod-workflow](basic/repo-mod-workflow/SKILL.md) | Планирование, состояние, передача и закрытие изменения |
| [repo-mod-test-isolation](basic/repo-mod-test-isolation/SKILL.md) | Изолированный игровой запуск и защита сохранений |
| [repo-mod-coop-testing](basic/repo-mod-coop-testing/SKILL.md) | Парные кооп-тесты без окон. Хост и гость в одной комнате Photon, проверка действий на обеих сторонах |
| [repo-mod-debugging](basic/repo-mod-debugging/SKILL.md) | Диагностика по логам, воспроизведение и проверка исправлений |
| [repo-mod-packaging](basic/repo-mod-packaging/SKILL.md) | Воспроизводимая сборка и проверка Thunderstore ZIP |

Пример запроса

> Используй `$repo-mod-new-monster`. Хочу врага, который вынуждает выбирать между укрытием и бегством. Определи первую игровую проверку и главный технический риск.
