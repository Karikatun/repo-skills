# Карты и 3D

Скопируйте нужные папки целиком в .agents/skills/ вашего проекта или в ~/.codex/skills/ для всех проектов. В каждой папке есть SKILL.md. Сценарий проверки проёма использует Python 3 без дополнительных библиотек. Остальные инструкции можно применять с инструментами проекта.

## 12 навыков по задачам

| Задача | Навык | Пример запроса |
| --- | --- | --- |
| Стыки, повороты, маршруты | [map-module-fit](map-module-fit/SKILL.md) | $map-module-fit Проверь, где застревает тележка на пути к выходу при seed 42. |
| Компоновка и реквизит | [map-interior](map-interior/SKILL.md) | $map-interior Обставь диспетчерскую так, чтобы из входа читался пульт, а кресло не перекрывало проход. |
| Каталог и повторное использование | [3d-asset-library](3d-asset-library/SKILL.md) | $3d-asset-library Подбери стол под кресло и проверь ход ящика. |
| Разбор референса | [3d-reference-analysis](3d-reference-analysis/SKILL.md) | $3d-reference-analysis Оцени размеры прибора по фронтальному виду и отметь неизвестные. |
| Выбор инструмента и моделирование | [game-prop-modeling](game-prop-modeling/SKILL.md) | $game-prop-modeling Выбери способ изготовления корпуса со сменными панелями. |
| Параметрическая модель | [forma-modeling](forma-modeling/SKILL.md) | $forma-modeling Подготовь три варианта рамы с общей системой креплений. |
| Генерация по изображениям | [3d-ai-generation](3d-ai-generation/SKILL.md) | $3d-ai-generation Подготовь виды прибора для Hunyuan3D и проверь полученную сетку. |
| Размеры и движение | [3d-geometry-validation](3d-geometry-validation/SKILL.md) | $3d-geometry-validation Найди первое касание ручки и стены при открывании. |
| UV и PBR | [3d-material-workflow](3d-material-workflow/SKILL.md) | $3d-material-workflow Перенеси потёртости на карту нормалей и проверь швы. |
| Сравнение рендеров | [3d-visual-review](3d-visual-review/SKILL.md) | $3d-visual-review Сравни исходник и облегчённую модель с одинаковых ракурсов. |
| Экспорт FBX и GLB | [3d-game-export](3d-game-export/SKILL.md) | $3d-game-export Экспортируй дверь с петлями и проверь ось при повторном импорте. |
| Проверка в движке | [game-asset-review](game-asset-review/SKILL.md) | $game-asset-review Найди, почему после сборки стекло стало непрозрачным. |

Для новой комнаты сначала проверьте маршрут на блокинге. Расставьте крупные предметы и проверьте подвижные части. Смоделируйте недостающие детали, сравните материалы и повторите проход на собранной карте. Передайте следующему участнику seed, версии входов, позу камеры, действие, ожидаемый и фактический результат.

## Внешние навыки

- [game-designer](https://github.com/setcodes/gamedev-skills/tree/main/skills/game-designer) и [procedural-gen](https://github.com/gamedev-skills/awesome-gamedev-agent-skills/tree/main/skills/disciplines/procedural-gen) помогают определить игровые цели и правила генерации.
- [blender-modeler](https://github.com/calebrisc/blender-modeler/tree/c8f245982108e2627972768d4311cbe172b58137) и [blender-game-assets](https://github.com/setcodes/gamedev-skills/tree/096c224aa498a789fa99d476583029fcb9f538e1/skills/blender-game-assets) описывают моделирование по референсам и подготовку low-poly. Для Blender 4.5 можно применять этапы вручную или через Python. Для работы через MCP сверьте требования выбранного навыка.
- [Физика, NavMesh, профилирование и тесты Unity](../unity/README.md) и [парные проверки R.E.P.O.](../basic/repo-mod-coop-testing/SKILL.md) дополняют проверку готовой карты.

## Инструменты по задаче

| Этап | Выбор |
| --- | --- |
| Геометрия | [Forma](https://github.com/wrong-nebula/forma) для размерных вариантов, [Blender](https://www.blender.org/) и [Python API](https://docs.blender.org/api/current/) для сложной формы, UV, запекания и FBX |
| Генерация по изображениям | [Meshy](https://www.meshy.ai/) в облаке или [Hunyuan3D](https://github.com/Tencent-Hunyuan/Hunyuan3D-2) локально. Для 2MV проверка кодирования входных видов ещё не подтверждает качество сетки |
| Текстуры | [Poly Haven](https://polyhaven.com/) для PBR, [Pillow](https://github.com/python-pillow/Pillow) и [NumPy](https://github.com/numpy/numpy) для пакетной обработки карт |
| Импорт | [Unity](https://unity.com/) и [glTFast](https://docs.unity3d.com/Packages/com.unity.cloud.gltfast@6.20/manual/index.html) для GLB. В проектной пробе использовались Unity 6000.3.17f1, glTFast 6.20.0, Blender 4.5.14 и forma-3d 0.4.5 |

Кандидаты для отдельных проб — [Material Maker](https://github.com/RodZill4/material-maker) для графа материала, [meshoptimizer](https://github.com/zeux/meshoptimizer) для упрощения, [FastNoise2](https://github.com/Auburn/FastNoise2) для вариаций отделки и [Effekseer](https://github.com/effekseer/Effekseer) для эффектов. [Recast Navigation](https://github.com/recastnavigation/recastnavigation) пригодится как справочник по навигации. Перед внедрением сравните один и тот же объект или маршрут с исходным вариантом.
