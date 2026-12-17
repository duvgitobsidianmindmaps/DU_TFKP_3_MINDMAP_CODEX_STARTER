<!-- Сборка из registry/*.jsonl и реализованных заметок. python -m scripts.course --write -->
# Карта зависимостей

[Сводка и обозначения](../reports/COURSE.md)

## Реализованный граф

Заметок — 132, прямых рёбер YAML — 385. Число компонент слабой связности — 1. Вершин в каждой — 132. Направление опускается только при обходе. План, ссылки в тексте и автоматические выводы исключены.

Прямые связи между пилотом и последующими заметками, включая связи внутри разделов (35)

| Откуда | Связь | Куда |
| --- | --- | --- |
| [1](../registry/02.md#tfkp-demo-0001) Аналитическая функция | is_a | [128](../registry/01.md#tfkp-course-0128) Однозначная функция |
| [2](../registry/02.md#tfkp-demo-0002) Целая функция | requires | [102](../registry/01.md#tfkp-course-0102) Комплексная плоскость |
| [4](../registry/02.md#tfkp-demo-0004) Непрерывность | requires | [103](../registry/01.md#tfkp-course-0103) Модуль комплексного числа |
| [4](../registry/02.md#tfkp-demo-0004) Непрерывность | requires | [121](../registry/01.md#tfkp-course-0121) Окрестность точки |
| [4](../registry/02.md#tfkp-demo-0004) Непрерывность | requires | [128](../registry/01.md#tfkp-course-0128) Однозначная функция |
| [5](../registry/02.md#tfkp-demo-0005) Ограниченность на плоскости | requires | [102](../registry/01.md#tfkp-course-0102) Комплексная плоскость |
| [5](../registry/02.md#tfkp-demo-0005) Ограниченность на плоскости | requires | [103](../registry/01.md#tfkp-course-0103) Модуль комплексного числа |
| [5](../registry/02.md#tfkp-demo-0005) Ограниченность на плоскости | requires | [128](../registry/01.md#tfkp-course-0128) Однозначная функция |
| [6](../registry/02.md#tfkp-demo-0006) Постоянство функции | requires | [102](../registry/01.md#tfkp-course-0102) Комплексная плоскость |
| [6](../registry/02.md#tfkp-demo-0006) Постоянство функции | requires | [128](../registry/01.md#tfkp-course-0128) Однозначная функция |
| [9](../registry/01.md#tfkp-pilot-0009) Область | has_property | [126](../registry/01.md#tfkp-course-0126) Открытость множества |
| [9](../registry/01.md#tfkp-pilot-0009) Область | requires | [102](../registry/01.md#tfkp-course-0102) Комплексная плоскость |
| [11](../registry/02.md#tfkp-pilot-0011) Комплексная дифференцируемость в точке | requires | [121](../registry/01.md#tfkp-course-0121) Окрестность точки |
| [11](../registry/02.md#tfkp-pilot-0011) Комплексная дифференцируемость в точке | requires | [122](../registry/01.md#tfkp-course-0122) Проколотая окрестность |
| [11](../registry/02.md#tfkp-pilot-0011) Комплексная дифференцируемость в точке | requires | [128](../registry/01.md#tfkp-course-0128) Однозначная функция |
| [14](../registry/02.md#tfkp-pilot-0014) Критерий комплексной дифференцируемости | requires | [121](../registry/01.md#tfkp-course-0121) Окрестность точки |
| [17](../registry/03.md#tfkp-pilot-0017) Оценка модуля интеграла по кривой | uses_in_proof | [110](../registry/01.md#tfkp-course-0110) Неравенства треугольника |
| [20](../registry/03.md#tfkp-pilot-0020) Интегральная формула Коши | requires | [124](../registry/01.md#tfkp-course-0124) Граница множества |
| [20](../registry/03.md#tfkp-pilot-0020) Интегральная формула Коши | requires | [141](../registry/01.md#tfkp-course-0141) Внутренняя точка |
| [23](../registry/03.md#tfkp-pilot-0023) Формула Коши для производных | requires | [124](../registry/01.md#tfkp-course-0124) Граница множества |
| [23](../registry/03.md#tfkp-pilot-0023) Формула Коши для производных | requires | [141](../registry/01.md#tfkp-course-0141) Внутренняя точка |
| [29](../registry/01.md#tfkp-pilot-0029) Ограниченная область | has_property | [143](../registry/01.md#tfkp-course-0143) Ограниченность множества |
| [29](../registry/01.md#tfkp-pilot-0029) Ограниченная область | requires | [103](../registry/01.md#tfkp-course-0103) Модуль комплексного числа |
| [30](../registry/01.md#tfkp-pilot-0030) Открытый круг | requires | [103](../registry/01.md#tfkp-course-0103) Модуль комплексного числа |
| [36](../registry/03.md#tfkp-pilot-0036) Интеграл типа Коши | requires | [157](../registry/01.md#tfkp-course-0157) Компактность множества |
| [37](../registry/03.md#tfkp-pilot-0037) Дифференцирование интеграла по комплексному параметру | requires | [157](../registry/01.md#tfkp-course-0157) Компактность множества |
| [38](../registry/03.md#tfkp-pilot-0038) Аналитичность интеграла типа Коши | requires | [157](../registry/01.md#tfkp-course-0157) Компактность множества |
| [47](../registry/03.md#tfkp-pilot-0047) Теорема Коши для полной границы | requires | [124](../registry/01.md#tfkp-course-0124) Граница множества |
| [49](../registry/03.md#tfkp-pilot-0049) Теорема Коши для границы односвязной области | requires | [124](../registry/01.md#tfkp-course-0124) Граница множества |
| [52](../registry/02.md#tfkp-pilot-0052) Непрерывность функции на замыкании | requires | [125](../registry/01.md#tfkp-course-0125) Замыкание множества |
| [121](../registry/01.md#tfkp-course-0121) Окрестность точки | requires | [30](../registry/01.md#tfkp-pilot-0030) Открытый круг |
| [132](../registry/01.md#tfkp-course-0132) Ветвь многозначной функции | has_property | [4](../registry/02.md#tfkp-demo-0004) Непрерывность |
| [132](../registry/01.md#tfkp-course-0132) Ветвь многозначной функции | requires | [9](../registry/01.md#tfkp-pilot-0009) Область |
| [143](../registry/01.md#tfkp-course-0143) Ограниченность множества | requires | [30](../registry/01.md#tfkp-pilot-0030) Открытый круг |
| [148](../registry/01.md#tfkp-course-0148) Тождественное отображение | example_of | [3](../registry/02.md#tfkp-demo-0003) Аффинная функция на плоскости |

## Межраздельные связи с учётом плана

Вне своего раздела заканчиваются 491 прямых рёбер. Строка — исходный раздел, столбец — целевой. Направление задано смыслом отношения. Симметричная эквивалентность записана один раз.

| Из / в | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | · | 2 | 1 | · | · | · | · | 1 | · | · |
| 2 | 39 | · | 1 | 2 | 1 | · | · | · | · | · |
| 3 | 41 | 59 | · | · | · | · | · | · | · | · |
| 4 | 15 | 28 | 11 | · | 1 | · | · | · | · | · |
| 5 | 26 | 13 | 5 | 14 | · | · | · | · | · | · |
| 6 | 11 | 7 | 4 | 9 | 4 | · | · | · | · | · |
| 7 | 7 | 2 | 28 | 3 | 14 | 20 | · | · | · | · |
| 8 | 35 | 35 | 5 | 3 | 6 | · | 3 | · | · | · |
| 9 | 3 | 3 | 3 | 3 | 3 | 2 | 7 | · | · | · |
| 10 | 4 | 2 | 3 | 1 | 1 | · | · | · | · | · |

## Что проверять на стыках

1. В №14 нужны одновременно №12 и №13 в точке. В №46 участвует также №51 во всей области. В №19 и №49 различаются положение контура и продолжение до края. №50 нельзя подставлять в доказательства.

2. В №411 сравнить интегралы частичных сумм по №410 с формулой №23. В №421 контролировать меньшую окружность и перестановку ряда с интегралом. Для №419 не переносить путь через №411 на EXK II.5.8.

3. №440 обосновывает согласование элементов в №503. №512 и №513 связывают радиус с невозможностью продолжения, в отличие от сходимости в отдельной точке.

4. В №606 внутренний и внешний контуры имеют разные ориентации. №614, 616, 618 различают нулевую, конечную ненулевую и бесконечную главные части. Для №701 нужен лишь коэффициент с индексом −1. Его нуль сам по себе не определяет тип.

5. Из №705 получить действительный интеграл можно после оценки дуги. Сопоставить №718, 720–723, 737 и скачок ветви в №734. Для №712 дополнительно проверить кратности.

6. Сравнить локальный критерий №809 с глобальной инъективностью в №810. Для №811 нужен также контроль границы, для переноса задачи Дирихле — №830, 833, 834.

7. Аналитичность №911 использует конечные интегралы №37 и ряд №411. В №939 выбор между №722 и №723 зависит от знака времени. №930 и №935 имеют разные входные данные.

8. Переход от №1008 к №1022 требует допустимой деформации №307, выделения седла и учёта множителя направления. Преобразование Лапласа №901 не является условием метода №1011.

## 1 → 2

| Откуда | Связь | Куда | Этап |
| --- | --- | --- | --- |
| [132](../registry/01.md#tfkp-course-0132) Ветвь многозначной функции | has_property | [4](../registry/02.md#tfkp-demo-0004) Непрерывность | реализовано |
| [148](../registry/01.md#tfkp-course-0148) Тождественное отображение | example_of | [3](../registry/02.md#tfkp-demo-0003) Аффинная функция на плоскости | реализовано |

## 1 → 3

| Откуда | Связь | Куда | Этап |
| --- | --- | --- | --- |
| [28](../registry/01.md#tfkp-pilot-0028) Односвязность | requires | [10](../registry/03.md#tfkp-pilot-0010) Замкнутый контур | пилот |

## 1 → 8

| Откуда | Связь | Куда | Этап |
| --- | --- | --- | --- |
| [148](../registry/01.md#tfkp-course-0148) Тождественное отображение | example_of | [801](../registry/08.md#tfkp-course-0801) Локальная однолистность | реализовано |

## 2 → 1

| Откуда | Связь | Куда | Этап |
| --- | --- | --- | --- |
| [1](../registry/02.md#tfkp-demo-0001) Аналитическая функция | is_a | [128](../registry/01.md#tfkp-course-0128) Однозначная функция | реализовано |
| [1](../registry/02.md#tfkp-demo-0001) Аналитическая функция | requires | [9](../registry/01.md#tfkp-pilot-0009) Область | пилот |
| [2](../registry/02.md#tfkp-demo-0002) Целая функция | requires | [102](../registry/01.md#tfkp-course-0102) Комплексная плоскость | реализовано |
| [4](../registry/02.md#tfkp-demo-0004) Непрерывность | requires | [103](../registry/01.md#tfkp-course-0103) Модуль комплексного числа | реализовано |
| [4](../registry/02.md#tfkp-demo-0004) Непрерывность | requires | [121](../registry/01.md#tfkp-course-0121) Окрестность точки | реализовано |
| [4](../registry/02.md#tfkp-demo-0004) Непрерывность | requires | [128](../registry/01.md#tfkp-course-0128) Однозначная функция | реализовано |
| [5](../registry/02.md#tfkp-demo-0005) Ограниченность на плоскости | requires | [102](../registry/01.md#tfkp-course-0102) Комплексная плоскость | реализовано |
| [5](../registry/02.md#tfkp-demo-0005) Ограниченность на плоскости | requires | [103](../registry/01.md#tfkp-course-0103) Модуль комплексного числа | реализовано |
| [5](../registry/02.md#tfkp-demo-0005) Ограниченность на плоскости | requires | [128](../registry/01.md#tfkp-course-0128) Однозначная функция | реализовано |
| [6](../registry/02.md#tfkp-demo-0006) Постоянство функции | requires | [102](../registry/01.md#tfkp-course-0102) Комплексная плоскость | реализовано |
| [6](../registry/02.md#tfkp-demo-0006) Постоянство функции | requires | [128](../registry/01.md#tfkp-course-0128) Однозначная функция | реализовано |
| [11](../registry/02.md#tfkp-pilot-0011) Комплексная дифференцируемость в точке | requires | [121](../registry/01.md#tfkp-course-0121) Окрестность точки | реализовано |
| [11](../registry/02.md#tfkp-pilot-0011) Комплексная дифференцируемость в точке | requires | [122](../registry/01.md#tfkp-course-0122) Проколотая окрестность | реализовано |
| [11](../registry/02.md#tfkp-pilot-0011) Комплексная дифференцируемость в точке | requires | [128](../registry/01.md#tfkp-course-0128) Однозначная функция | реализовано |
| [14](../registry/02.md#tfkp-pilot-0014) Критерий комплексной дифференцируемости | requires | [121](../registry/01.md#tfkp-course-0121) Окрестность точки | реализовано |
| [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | requires | [9](../registry/01.md#tfkp-pilot-0009) Область | пилот |
| [51](../registry/02.md#tfkp-pilot-0051) Непрерывность комплексной производной | requires | [9](../registry/01.md#tfkp-pilot-0009) Область | пилот |
| [52](../registry/02.md#tfkp-pilot-0052) Непрерывность функции на замыкании | requires | [125](../registry/01.md#tfkp-course-0125) Замыкание множества | реализовано |
| [52](../registry/02.md#tfkp-pilot-0052) Непрерывность функции на замыкании | requires | [9](../registry/01.md#tfkp-pilot-0009) Область | пилот |
| [59](../registry/02.md#tfkp-pilot-0059) Отсутствие нулей в области | requires | [9](../registry/01.md#tfkp-pilot-0009) Область | пилот |
| [201](../registry/02.md#tfkp-course-0201) Предел функции комплексной переменной | requires | [127](../registry/01.md#tfkp-course-0127) Функция комплексной переменной | проект |
| [201](../registry/02.md#tfkp-course-0201) Предел функции комплексной переменной | requires | [123](../registry/01.md#tfkp-course-0123) Предельная точка множества | проект |
| [202](../registry/02.md#tfkp-course-0202) Критерий непрерывности по компонентам | requires | [128](../registry/01.md#tfkp-course-0128) Однозначная функция | проект |
| [202](../registry/02.md#tfkp-course-0202) Критерий непрерывности по компонентам | uses_in_proof | [116](../registry/01.md#tfkp-course-0116) Покомпонентная сходимость | проект |
| [203](../registry/02.md#tfkp-course-0203) Равномерная непрерывность | requires | [128](../registry/01.md#tfkp-course-0128) Однозначная функция | проект |
| [204](../registry/02.md#tfkp-course-0204) Теорема Кантора для замыкания области | requires | [29](../registry/01.md#tfkp-pilot-0029) Ограниченная область | проект |
| [206](../registry/02.md#tfkp-course-0206) Аналитичность в конечной точке | requires | [121](../registry/01.md#tfkp-course-0121) Окрестность точки | проект |
| [207](../registry/02.md#tfkp-course-0207) Аналитичность в бесконечности | requires | [120](../registry/01.md#tfkp-course-0120) Расширенная комплексная плоскость | проект |
| [209](../registry/02.md#tfkp-course-0209) Непрерывность первых частных производных компонент | requires | [9](../registry/01.md#tfkp-pilot-0009) Область | проект |
| [216](../registry/02.md#tfkp-course-0216) Гармоническая функция | requires | [9](../registry/01.md#tfkp-pilot-0009) Область | проект |
| [217](../registry/02.md#tfkp-course-0217) Гармоничность | requires | [9](../registry/01.md#tfkp-pilot-0009) Область | проект |
| [220](../registry/02.md#tfkp-course-0220) Существование гармонически сопряжённой функции | requires | [26](../registry/01.md#tfkp-pilot-0026) Односвязная область | проект |
| [221](../registry/02.md#tfkp-course-0221) Проверка комплексной дифференцируемости | requires | [128](../registry/01.md#tfkp-course-0128) Однозначная функция | проект |
| [226](../registry/02.md#tfkp-course-0226) Постоянство при тождественно нулевой производной | requires | [9](../registry/01.md#tfkp-pilot-0009) Область | проект |
| [234](../registry/02.md#tfkp-course-0234) Локальная ограниченность функции | requires | [127](../registry/01.md#tfkp-course-0127) Функция комплексной переменной | проект |
| [235](../registry/02.md#tfkp-course-0235) Непрерывный образ компакта | requires | [157](../registry/01.md#tfkp-course-0157) Компактность множества | проект |
| [236](../registry/02.md#tfkp-course-0236) Проверка предела и непрерывности | uses_result | [110](../registry/01.md#tfkp-course-0110) Неравенства треугольника | проект |
| [240](../registry/02.md#tfkp-course-0240) Непостоянство функции | requires | [128](../registry/01.md#tfkp-course-0128) Однозначная функция | проект |
| [241](../registry/02.md#tfkp-course-0241) Отличие от тождественного нуля | requires | [128](../registry/01.md#tfkp-course-0128) Однозначная функция | проект |

## 2 → 3

| Откуда | Связь | Куда | Этап |
| --- | --- | --- | --- |
| [219](../registry/02.md#tfkp-course-0219) Гармоничность компонент аналитической функции | uses_in_proof | [23](../registry/03.md#tfkp-pilot-0023) Формула Коши для производных | проект |

## 2 → 4

| Откуда | Связь | Куда | Этап |
| --- | --- | --- | --- |
| [230](../registry/02.md#tfkp-course-0230) Кратность отображения в критической точке | uses_in_proof | [421](../registry/04.md#tfkp-course-0421) Теорема Тейлора | проект |
| [230](../registry/02.md#tfkp-course-0230) Кратность отображения в критической точке | uses_in_proof | [437](../registry/04.md#tfkp-course-0437) Локальное разложение в окрестности нуля | проект |

## 2 → 5

| Откуда | Связь | Куда | Этап |
| --- | --- | --- | --- |
| [1125](../registry/02.md#tfkp-course-1125) Гармоничность модуля, логарифма модуля и аргумента | solves_with | [547](../registry/05.md#tfkp-course-0547) Существование аналитического логарифма | проект |

## 3 → 1

| Откуда | Связь | Куда | Этап |
| --- | --- | --- | --- |
| [17](../registry/03.md#tfkp-pilot-0017) Оценка модуля интеграла по кривой | uses_in_proof | [110](../registry/01.md#tfkp-course-0110) Неравенства треугольника | реализовано |
| [19](../registry/03.md#tfkp-pilot-0019) Интегральная теорема Коши | requires | [26](../registry/01.md#tfkp-pilot-0026) Односвязная область | пилот |
| [19](../registry/03.md#tfkp-pilot-0019) Интегральная теорема Коши | requires | [28](../registry/01.md#tfkp-pilot-0028) Односвязность | пилот |
| [20](../registry/03.md#tfkp-pilot-0020) Интегральная формула Коши | requires | [124](../registry/01.md#tfkp-course-0124) Граница множества | реализовано |
| [20](../registry/03.md#tfkp-pilot-0020) Интегральная формула Коши | requires | [141](../registry/01.md#tfkp-course-0141) Внутренняя точка | реализовано |
| [20](../registry/03.md#tfkp-pilot-0020) Интегральная формула Коши | requires | [26](../registry/01.md#tfkp-pilot-0026) Односвязная область | пилот |
| [20](../registry/03.md#tfkp-pilot-0020) Интегральная формула Коши | requires | [29](../registry/01.md#tfkp-pilot-0029) Ограниченная область | пилот |
| [21](../registry/03.md#tfkp-pilot-0021) Формула среднего значения | requires | [30](../registry/01.md#tfkp-pilot-0030) Открытый круг | пилот |
| [22](../registry/03.md#tfkp-pilot-0022) Принцип максимума модуля | requires | [29](../registry/01.md#tfkp-pilot-0029) Ограниченная область | пилот |
| [23](../registry/03.md#tfkp-pilot-0023) Формула Коши для производных | requires | [124](../registry/01.md#tfkp-course-0124) Граница множества | реализовано |
| [23](../registry/03.md#tfkp-pilot-0023) Формула Коши для производных | requires | [141](../registry/01.md#tfkp-course-0141) Внутренняя точка | реализовано |
| [23](../registry/03.md#tfkp-pilot-0023) Формула Коши для производных | requires | [26](../registry/01.md#tfkp-pilot-0026) Односвязная область | пилот |
| [23](../registry/03.md#tfkp-pilot-0023) Формула Коши для производных | requires | [29](../registry/01.md#tfkp-pilot-0029) Ограниченная область | пилот |
| [24](../registry/03.md#tfkp-pilot-0024) Неравенства Коши | requires | [30](../registry/01.md#tfkp-pilot-0030) Открытый круг | пилот |
| [25](../registry/03.md#tfkp-pilot-0025) Теорема Морера | requires | [26](../registry/01.md#tfkp-pilot-0026) Односвязная область | пилот |
| [33](../registry/03.md#tfkp-pilot-0033) Первообразная | requires | [9](../registry/01.md#tfkp-pilot-0009) Область | пилот |
| [34](../registry/03.md#tfkp-pilot-0034) Независимость интеграла от пути | requires | [9](../registry/01.md#tfkp-pilot-0009) Область | пилот |
| [35](../registry/03.md#tfkp-pilot-0035) Равенство нулю интегралов по замкнутым путям | requires | [9](../registry/01.md#tfkp-pilot-0009) Область | пилот |
| [36](../registry/03.md#tfkp-pilot-0036) Интеграл типа Коши | requires | [157](../registry/01.md#tfkp-course-0157) Компактность множества | реализовано |
| [37](../registry/03.md#tfkp-pilot-0037) Дифференцирование интеграла по комплексному параметру | requires | [157](../registry/01.md#tfkp-course-0157) Компактность множества | реализовано |
| [38](../registry/03.md#tfkp-pilot-0038) Аналитичность интеграла типа Коши | requires | [157](../registry/01.md#tfkp-course-0157) Компактность множества | реализовано |
| [39](../registry/03.md#tfkp-pilot-0039) Интеграл с переменным верхним пределом | requires | [26](../registry/01.md#tfkp-pilot-0026) Односвязная область | пилот |
| [40](../registry/03.md#tfkp-pilot-0040) Формула Ньютона — Лейбница | requires | [26](../registry/01.md#tfkp-pilot-0026) Односвязная область | пилот |
| [41](../registry/03.md#tfkp-pilot-0041) Принцип минимума модуля | requires | [29](../registry/01.md#tfkp-pilot-0029) Ограниченная область | пилот |
| [47](../registry/03.md#tfkp-pilot-0047) Теорема Коши для полной границы | requires | [124](../registry/01.md#tfkp-course-0124) Граница множества | реализовано |
| [47](../registry/03.md#tfkp-pilot-0047) Теорема Коши для полной границы | requires | [27](../registry/01.md#tfkp-pilot-0027) Многосвязная область | пилот |
| [47](../registry/03.md#tfkp-pilot-0047) Теорема Коши для полной границы | requires | [29](../registry/01.md#tfkp-pilot-0029) Ограниченная область | пилот |
| [47](../registry/03.md#tfkp-pilot-0047) Теорема Коши для полной границы | applies_to | [27](../registry/01.md#tfkp-pilot-0027) Многосвязная область | пилот |
| [48](../registry/03.md#tfkp-pilot-0048) Опровержение существования первообразной замкнутым интегралом | requires | [9](../registry/01.md#tfkp-pilot-0009) Область | пилот |
| [49](../registry/03.md#tfkp-pilot-0049) Теорема Коши для границы односвязной области | requires | [124](../registry/01.md#tfkp-course-0124) Граница множества | реализовано |
| [49](../registry/03.md#tfkp-pilot-0049) Теорема Коши для границы односвязной области | requires | [26](../registry/01.md#tfkp-pilot-0026) Односвязная область | пилот |
| [49](../registry/03.md#tfkp-pilot-0049) Теорема Коши для границы односвязной области | requires | [29](../registry/01.md#tfkp-pilot-0029) Ограниченная область | пилот |
| [50](../registry/03.md#tfkp-pilot-0050) Теорема Коши — Гурса | requires | [26](../registry/01.md#tfkp-pilot-0026) Односвязная область | пилот |
| [50](../registry/03.md#tfkp-pilot-0050) Теорема Коши — Гурса | requires | [28](../registry/01.md#tfkp-pilot-0028) Односвязность | пилот |
| [55](../registry/03.md#tfkp-pilot-0055) Аналитичность ядра по параметру | requires | [9](../registry/01.md#tfkp-pilot-0009) Область | пилот |
| [57](../registry/03.md#tfkp-pilot-0057) Формула Ньютона — Лейбница при известной первообразной | requires | [9](../registry/01.md#tfkp-pilot-0009) Область | пилот |
| [58](../registry/03.md#tfkp-pilot-0058) Нулевые интегралы по простым замкнутым контурам | requires | [9](../registry/01.md#tfkp-pilot-0009) Область | пилот |
| [301](../registry/03.md#tfkp-course-0301) Кусочно-гладкий путь | requires | [102](../registry/01.md#tfkp-course-0102) Комплексная плоскость | проект |
| [309](../registry/03.md#tfkp-course-0309) Интегральная формула Коши для полной границы | requires | [27](../registry/01.md#tfkp-pilot-0027) Многосвязная область | проект |
| [309](../registry/03.md#tfkp-course-0309) Интегральная формула Коши для полной границы | requires | [29](../registry/01.md#tfkp-pilot-0029) Ограниченная область | проект |
| [325](../registry/03.md#tfkp-course-0325) Нулевой интеграл по составному замкнутому пути | requires | [26](../registry/01.md#tfkp-pilot-0026) Односвязная область | проект |

## 3 → 2

| Откуда | Связь | Куда | Этап |
| --- | --- | --- | --- |
| [7](../registry/03.md#tfkp-demo-0007) Теорема Лиувилля | requires | [2](../registry/02.md#tfkp-demo-0002) Целая функция | пилот |
| [7](../registry/03.md#tfkp-demo-0007) Теорема Лиувилля | requires | [5](../registry/02.md#tfkp-demo-0005) Ограниченность на плоскости | пилот |
| [7](../registry/03.md#tfkp-demo-0007) Теорема Лиувилля | applies_to | [2](../registry/02.md#tfkp-demo-0002) Целая функция | пилот |
| [7](../registry/03.md#tfkp-demo-0007) Теорема Лиувилля | concludes | [6](../registry/02.md#tfkp-demo-0006) Постоянство функции | пилот |
| [19](../registry/03.md#tfkp-pilot-0019) Интегральная теорема Коши | requires | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | пилот |
| [19](../registry/03.md#tfkp-pilot-0019) Интегральная теорема Коши | requires | [51](../registry/02.md#tfkp-pilot-0051) Непрерывность комплексной производной | пилот |
| [19](../registry/03.md#tfkp-pilot-0019) Интегральная теорема Коши | applies_to | [1](../registry/02.md#tfkp-demo-0001) Аналитическая функция | пилот |
| [19](../registry/03.md#tfkp-pilot-0019) Интегральная теорема Коши | uses_in_proof | [14](../registry/02.md#tfkp-pilot-0014) Критерий комплексной дифференцируемости | пилот |
| [20](../registry/03.md#tfkp-pilot-0020) Интегральная формула Коши | requires | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | пилот |
| [20](../registry/03.md#tfkp-pilot-0020) Интегральная формула Коши | requires | [52](../registry/02.md#tfkp-pilot-0052) Непрерывность функции на замыкании | пилот |
| [20](../registry/03.md#tfkp-pilot-0020) Интегральная формула Коши | applies_to | [1](../registry/02.md#tfkp-demo-0001) Аналитическая функция | пилот |
| [21](../registry/03.md#tfkp-pilot-0021) Формула среднего значения | requires | [1](../registry/02.md#tfkp-demo-0001) Аналитическая функция | пилот |
| [21](../registry/03.md#tfkp-pilot-0021) Формула среднего значения | applies_to | [1](../registry/02.md#tfkp-demo-0001) Аналитическая функция | пилот |
| [22](../registry/03.md#tfkp-pilot-0022) Принцип максимума модуля | requires | [1](../registry/02.md#tfkp-demo-0001) Аналитическая функция | пилот |
| [22](../registry/03.md#tfkp-pilot-0022) Принцип максимума модуля | requires | [52](../registry/02.md#tfkp-pilot-0052) Непрерывность функции на замыкании | пилот |
| [22](../registry/03.md#tfkp-pilot-0022) Принцип максимума модуля | applies_to | [1](../registry/02.md#tfkp-demo-0001) Аналитическая функция | пилот |
| [23](../registry/03.md#tfkp-pilot-0023) Формула Коши для производных | requires | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | пилот |
| [23](../registry/03.md#tfkp-pilot-0023) Формула Коши для производных | requires | [52](../registry/02.md#tfkp-pilot-0052) Непрерывность функции на замыкании | пилот |
| [23](../registry/03.md#tfkp-pilot-0023) Формула Коши для производных | applies_to | [1](../registry/02.md#tfkp-demo-0001) Аналитическая функция | пилот |
| [23](../registry/03.md#tfkp-pilot-0023) Формула Коши для производных | concludes | [56](../registry/02.md#tfkp-pilot-0056) Аналитичность производных всех порядков | пилот |
| [24](../registry/03.md#tfkp-pilot-0024) Неравенства Коши | requires | [1](../registry/02.md#tfkp-demo-0001) Аналитическая функция | пилот |
| [24](../registry/03.md#tfkp-pilot-0024) Неравенства Коши | requires | [52](../registry/02.md#tfkp-pilot-0052) Непрерывность функции на замыкании | пилот |
| [24](../registry/03.md#tfkp-pilot-0024) Неравенства Коши | applies_to | [1](../registry/02.md#tfkp-demo-0001) Аналитическая функция | пилот |
| [25](../registry/03.md#tfkp-pilot-0025) Теорема Морера | requires | [4](../registry/02.md#tfkp-demo-0004) Непрерывность | пилот |
| [25](../registry/03.md#tfkp-pilot-0025) Теорема Морера | concludes | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | пилот |
| [33](../registry/03.md#tfkp-pilot-0033) Первообразная | has_property | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | пилот |
| [33](../registry/03.md#tfkp-pilot-0033) Первообразная | requires | [4](../registry/02.md#tfkp-demo-0004) Непрерывность | пилот |
| [34](../registry/03.md#tfkp-pilot-0034) Независимость интеграла от пути | requires | [4](../registry/02.md#tfkp-demo-0004) Непрерывность | пилот |
| [35](../registry/03.md#tfkp-pilot-0035) Равенство нулю интегралов по замкнутым путям | requires | [4](../registry/02.md#tfkp-demo-0004) Непрерывность | пилот |
| [37](../registry/03.md#tfkp-pilot-0037) Дифференцирование интеграла по комплексному параметру | concludes | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | пилот |
| [37](../registry/03.md#tfkp-pilot-0037) Дифференцирование интеграла по комплексному параметру | uses_in_proof | [14](../registry/02.md#tfkp-pilot-0014) Критерий комплексной дифференцируемости | пилот |
| [38](../registry/03.md#tfkp-pilot-0038) Аналитичность интеграла типа Коши | concludes | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | пилот |
| [39](../registry/03.md#tfkp-pilot-0039) Интеграл с переменным верхним пределом | requires | [4](../registry/02.md#tfkp-demo-0004) Непрерывность | пилот |
| [39](../registry/03.md#tfkp-pilot-0039) Интеграл с переменным верхним пределом | concludes | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | пилот |
| [40](../registry/03.md#tfkp-pilot-0040) Формула Ньютона — Лейбница | requires | [4](../registry/02.md#tfkp-demo-0004) Непрерывность | пилот |
| [41](../registry/03.md#tfkp-pilot-0041) Принцип минимума модуля | requires | [1](../registry/02.md#tfkp-demo-0001) Аналитическая функция | пилот |
| [41](../registry/03.md#tfkp-pilot-0041) Принцип минимума модуля | requires | [52](../registry/02.md#tfkp-pilot-0052) Непрерывность функции на замыкании | пилот |
| [41](../registry/03.md#tfkp-pilot-0041) Принцип минимума модуля | requires | [59](../registry/02.md#tfkp-pilot-0059) Отсутствие нулей в области | пилот |
| [41](../registry/03.md#tfkp-pilot-0041) Принцип минимума модуля | applies_to | [1](../registry/02.md#tfkp-demo-0001) Аналитическая функция | пилот |
| [42](../registry/03.md#tfkp-pilot-0042) Вычисление интегралов по формуле Коши | requires | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | пилот |
| [42](../registry/03.md#tfkp-pilot-0042) Вычисление интегралов по формуле Коши | requires | [52](../registry/02.md#tfkp-pilot-0052) Непрерывность функции на замыкании | пилот |
| [47](../registry/03.md#tfkp-pilot-0047) Теорема Коши для полной границы | requires | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | пилот |
| [47](../registry/03.md#tfkp-pilot-0047) Теорема Коши для полной границы | requires | [52](../registry/02.md#tfkp-pilot-0052) Непрерывность функции на замыкании | пилот |
| [48](../registry/03.md#tfkp-pilot-0048) Опровержение существования первообразной замкнутым интегралом | requires | [4](../registry/02.md#tfkp-demo-0004) Непрерывность | пилот |
| [49](../registry/03.md#tfkp-pilot-0049) Теорема Коши для границы односвязной области | requires | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | пилот |
| [49](../registry/03.md#tfkp-pilot-0049) Теорема Коши для границы односвязной области | requires | [52](../registry/02.md#tfkp-pilot-0052) Непрерывность функции на замыкании | пилот |
| [49](../registry/03.md#tfkp-pilot-0049) Теорема Коши для границы односвязной области | applies_to | [1](../registry/02.md#tfkp-demo-0001) Аналитическая функция | пилот |
| [49](../registry/03.md#tfkp-pilot-0049) Теорема Коши для границы односвязной области | uses_in_proof | [14](../registry/02.md#tfkp-pilot-0014) Критерий комплексной дифференцируемости | пилот |
| [50](../registry/03.md#tfkp-pilot-0050) Теорема Коши — Гурса | requires | [11](../registry/02.md#tfkp-pilot-0011) Комплексная дифференцируемость в точке | пилот |
| [58](../registry/03.md#tfkp-pilot-0058) Нулевые интегралы по простым замкнутым контурам | requires | [4](../registry/02.md#tfkp-demo-0004) Непрерывность | пилот |
| [307](../registry/03.md#tfkp-course-0307) Деформация контура в области аналитичности | requires | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | проект |
| [309](../registry/03.md#tfkp-course-0309) Интегральная формула Коши для полной границы | requires | [52](../registry/02.md#tfkp-pilot-0052) Непрерывность функции на замыкании | проект |
| [309](../registry/03.md#tfkp-course-0309) Интегральная формула Коши для полной границы | requires | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | проект |
| [313](../registry/03.md#tfkp-course-0313) Метод экстремальных оценок | applies_to | [1](../registry/02.md#tfkp-demo-0001) Аналитическая функция | проект |
| [314](../registry/03.md#tfkp-course-0314) Деформация пути интегрирования | requires | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | проект |
| [315](../registry/03.md#tfkp-course-0315) Ошибка о нуле интеграла по любой петле области аналитичности | requires | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | проект |
| [319](../registry/03.md#tfkp-course-0319) Непрерывность интеграла по параметру | concludes | [4](../registry/02.md#tfkp-demo-0004) Непрерывность | проект |
| [321](../registry/03.md#tfkp-course-0321) Обобщённая формула Коши с индексом | requires | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | проект |
| [325](../registry/03.md#tfkp-course-0325) Нулевой интеграл по составному замкнутому пути | requires | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | проект |

## 4 → 1

| Откуда | Связь | Куда | Этап |
| --- | --- | --- | --- |
| [401](../registry/04.md#tfkp-course-0401) Числовой комплексный ряд | requires | [115](../registry/01.md#tfkp-course-0115) Предел комплексной последовательности | проект |
| [403](../registry/04.md#tfkp-course-0403) Функциональный ряд | requires | [127](../registry/01.md#tfkp-course-0127) Функция комплексной переменной | проект |
| [406](../registry/04.md#tfkp-course-0406) Локально равномерная сходимость | requires | [9](../registry/01.md#tfkp-pilot-0009) Область | проект |
| [407](../registry/04.md#tfkp-course-0407) Равномерный критерий Коши | uses_in_proof | [118](../registry/01.md#tfkp-course-0118) Критерий Коши для последовательностей | проект |
| [412](../registry/04.md#tfkp-course-0412) Вторая теорема Вейерштрасса | requires | [29](../registry/01.md#tfkp-pilot-0029) Ограниченная область | проект |
| [413](../registry/04.md#tfkp-course-0413) Равномерная сходимость на границе | requires | [124](../registry/01.md#tfkp-course-0124) Граница множества | проект |
| [421](../registry/04.md#tfkp-course-0421) Теорема Тейлора | requires | [30](../registry/01.md#tfkp-pilot-0030) Открытый круг | проект |
| [427](../registry/04.md#tfkp-course-0427) Равномерная сходимость несобственного интеграла | requires | [127](../registry/01.md#tfkp-course-0127) Функция комплексной переменной | проект |
| [431](../registry/04.md#tfkp-course-0431) Разложение в ряд Тейлора | uses_result | [138](../registry/01.md#tfkp-course-0138) Сумма геометрической прогрессии | проект |
| [438](../registry/04.md#tfkp-course-0438) Теорема о нулях аналитической функции | requires | [9](../registry/01.md#tfkp-pilot-0009) Область | проект |
| [440](../registry/04.md#tfkp-course-0440) Теорема единственности | requires | [123](../registry/01.md#tfkp-course-0123) Предельная точка множества | проект |
| [440](../registry/04.md#tfkp-course-0440) Теорема единственности | requires | [9](../registry/01.md#tfkp-pilot-0009) Область | проект |
| [441](../registry/04.md#tfkp-course-0441) Восстановление по последовательности значений | requires | [123](../registry/01.md#tfkp-course-0123) Предельная точка множества | проект |
| [445](../registry/04.md#tfkp-course-0445) Конечность числа нулей на компакте | uses_in_proof | [119](../registry/01.md#tfkp-course-0119) Теорема Больцано — Вейерштрасса на плоскости | проект |
| [449](../registry/04.md#tfkp-course-0449) Последовательность функций | requires | [127](../registry/01.md#tfkp-course-0127) Функция комплексной переменной | проект |

## 4 → 2

| Откуда | Связь | Куда | Этап |
| --- | --- | --- | --- |
| [409](../registry/04.md#tfkp-course-0409) Непрерывность суммы равномерно сходящегося ряда | requires | [4](../registry/02.md#tfkp-demo-0004) Непрерывность | проект |
| [409](../registry/04.md#tfkp-course-0409) Непрерывность суммы равномерно сходящегося ряда | concludes | [4](../registry/02.md#tfkp-demo-0004) Непрерывность | проект |
| [411](../registry/04.md#tfkp-course-0411) Первая теорема Вейерштрасса | requires | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | проект |
| [411](../registry/04.md#tfkp-course-0411) Первая теорема Вейерштрасса | concludes | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | проект |
| [412](../registry/04.md#tfkp-course-0412) Вторая теорема Вейерштрасса | requires | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | проект |
| [412](../registry/04.md#tfkp-course-0412) Вторая теорема Вейерштрасса | requires | [52](../registry/02.md#tfkp-pilot-0052) Непрерывность функции на замыкании | проект |
| [419](../registry/04.md#tfkp-course-0419) Аналитичность суммы степенного ряда | concludes | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | проект |
| [421](../registry/04.md#tfkp-course-0421) Теорема Тейлора | applies_to | [1](../registry/02.md#tfkp-demo-0001) Аналитическая функция | проект |
| [421](../registry/04.md#tfkp-course-0421) Теорема Тейлора | requires | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | проект |
| [425](../registry/04.md#tfkp-course-0425) Ошибка о дифференцировании вплоть до края | requires | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | проект |
| [428](../registry/04.md#tfkp-course-0428) Аналитичность несобственного интеграла по параметру | concludes | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | проект |
| [431](../registry/04.md#tfkp-course-0431) Разложение в ряд Тейлора | applies_to | [1](../registry/02.md#tfkp-demo-0001) Аналитическая функция | проект |
| [431](../registry/04.md#tfkp-course-0431) Разложение в ряд Тейлора | requires | [206](../registry/02.md#tfkp-course-0206) Аналитичность в конечной точке | проект |
| [432](../registry/04.md#tfkp-course-0432) Деление и композиция локальных рядов | applies_to | [1](../registry/02.md#tfkp-demo-0001) Аналитическая функция | проект |
| [432](../registry/04.md#tfkp-course-0432) Деление и композиция локальных рядов | requires | [206](../registry/02.md#tfkp-course-0206) Аналитичность в конечной точке | проект |
| [435](../registry/04.md#tfkp-course-0435) Нуль аналитической функции | requires | [206](../registry/02.md#tfkp-course-0206) Аналитичность в конечной точке | проект |
| [437](../registry/04.md#tfkp-course-0437) Локальное разложение в окрестности нуля | requires | [206](../registry/02.md#tfkp-course-0206) Аналитичность в конечной точке | проект |
| [438](../registry/04.md#tfkp-course-0438) Теорема о нулях аналитической функции | requires | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | проект |
| [438](../registry/04.md#tfkp-course-0438) Теорема о нулях аналитической функции | requires | [241](../registry/02.md#tfkp-course-0241) Отличие от тождественного нуля | проект |
| [438](../registry/04.md#tfkp-course-0438) Теорема о нулях аналитической функции | applies_to | [1](../registry/02.md#tfkp-demo-0001) Аналитическая функция | проект |
| [440](../registry/04.md#tfkp-course-0440) Теорема единственности | requires | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | проект |
| [440](../registry/04.md#tfkp-course-0440) Теорема единственности | uses_in_proof | [211](../registry/02.md#tfkp-course-0211) Алгебра аналитических функций | проект |
| [441](../registry/04.md#tfkp-course-0441) Восстановление по последовательности значений | applies_to | [1](../registry/02.md#tfkp-demo-0001) Аналитическая функция | проект |
| [442](../registry/04.md#tfkp-course-0442) Аналитичность локально равномерного предела последовательности | requires | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | проект |
| [442](../registry/04.md#tfkp-course-0442) Аналитичность локально равномерного предела последовательности | concludes | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | проект |
| [445](../registry/04.md#tfkp-course-0445) Конечность числа нулей на компакте | requires | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | проект |
| [445](../registry/04.md#tfkp-course-0445) Конечность числа нулей на компакте | requires | [241](../registry/02.md#tfkp-course-0241) Отличие от тождественного нуля | проект |
| [446](../registry/04.md#tfkp-course-0446) Тождественный нуль по производным | requires | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | проект |

## 4 → 3

| Откуда | Связь | Куда | Этап |
| --- | --- | --- | --- |
| [410](../registry/04.md#tfkp-course-0410) Почленное интегрирование функционального ряда | requires | [53](../registry/03.md#tfkp-pilot-0053) Непрерывность на кривой | проект |
| [410](../registry/04.md#tfkp-course-0410) Почленное интегрирование функционального ряда | requires | [301](../registry/03.md#tfkp-course-0301) Кусочно-гладкий путь | проект |
| [410](../registry/04.md#tfkp-course-0410) Почленное интегрирование функционального ряда | uses_in_proof | [17](../registry/03.md#tfkp-pilot-0017) Оценка модуля интеграла по кривой | проект |
| [410](../registry/04.md#tfkp-course-0410) Почленное интегрирование функционального ряда | uses_in_proof | [304](../registry/03.md#tfkp-course-0304) Линейность контурного интеграла | проект |
| [411](../registry/04.md#tfkp-course-0411) Первая теорема Вейерштрасса | uses_in_proof | [23](../registry/03.md#tfkp-pilot-0023) Формула Коши для производных | проект |
| [411](../registry/04.md#tfkp-course-0411) Первая теорема Вейерштрасса | uses_in_proof | [17](../registry/03.md#tfkp-pilot-0017) Оценка модуля интеграла по кривой | проект |
| [412](../registry/04.md#tfkp-course-0412) Вторая теорема Вейерштрасса | uses_in_proof | [22](../registry/03.md#tfkp-pilot-0022) Принцип максимума модуля | проект |
| [421](../registry/04.md#tfkp-course-0421) Теорема Тейлора | uses_in_proof | [20](../registry/03.md#tfkp-pilot-0020) Интегральная формула Коши | проект |
| [428](../registry/04.md#tfkp-course-0428) Аналитичность несобственного интеграла по параметру | requires | [55](../registry/03.md#tfkp-pilot-0055) Аналитичность ядра по параметру | проект |
| [428](../registry/04.md#tfkp-course-0428) Аналитичность несобственного интеграла по параметру | requires | [54](../registry/03.md#tfkp-pilot-0054) Совместная непрерывность ядра и его производной | проект |
| [428](../registry/04.md#tfkp-course-0428) Аналитичность несобственного интеграла по параметру | uses_in_proof | [37](../registry/03.md#tfkp-pilot-0037) Дифференцирование интеграла по комплексному параметру | проект |

## 4 → 5

| Откуда | Связь | Куда | Этап |
| --- | --- | --- | --- |
| [1140](../registry/04.md#tfkp-course-1140) Ряды Тейлора с указанными центрами | solves_with | [539](../registry/05.md#tfkp-course-0539) Выбор ветви по начальному значению | проект |

## 5 → 1

| Откуда | Связь | Куда | Этап |
| --- | --- | --- | --- |
| [503](../registry/05.md#tfkp-course-0503) Принцип аналитического продолжения | requires | [9](../registry/01.md#tfkp-pilot-0009) Область | проект |
| [508](../registry/05.md#tfkp-course-0508) Риманова поверхность | requires | [132](../registry/01.md#tfkp-course-0132) Ветвь многозначной функции | проект |
| [509](../registry/05.md#tfkp-course-0509) Точка ветвления | requires | [129](../registry/01.md#tfkp-course-0129) Многозначная функция | проект |
| [521](../registry/05.md#tfkp-course-0521) Комплексный синус | requires | [127](../registry/01.md#tfkp-course-0127) Функция комплексной переменной | проект |
| [522](../registry/05.md#tfkp-course-0522) Комплексный косинус | requires | [127](../registry/01.md#tfkp-course-0127) Функция комплексной переменной | проект |
| [525](../registry/05.md#tfkp-course-0525) Гиперболический синус | requires | [127](../registry/01.md#tfkp-course-0127) Функция комплексной переменной | проект |
| [526](../registry/05.md#tfkp-course-0526) Гиперболический косинус | requires | [127](../registry/01.md#tfkp-course-0127) Функция комплексной переменной | проект |
| [529](../registry/05.md#tfkp-course-0529) Комплексный логарифм | is_a | [129](../registry/01.md#tfkp-course-0129) Многозначная функция | проект |
| [529](../registry/05.md#tfkp-course-0529) Комплексный логарифм | requires | [104](../registry/01.md#tfkp-course-0104) Аргумент комплексного числа | проект |
| [530](../registry/05.md#tfkp-course-0530) Аналитическая ветвь логарифма | is_a | [132](../registry/01.md#tfkp-course-0132) Ветвь многозначной функции | проект |
| [530](../registry/05.md#tfkp-course-0530) Аналитическая ветвь логарифма | requires | [140](../registry/01.md#tfkp-course-0140) Ветвь аргумента | проект |
| [532](../registry/05.md#tfkp-course-0532) Аналитическая ветвь корня | is_a | [132](../registry/01.md#tfkp-course-0132) Ветвь многозначной функции | проект |
| [536](../registry/05.md#tfkp-course-0536) Выделение компонент элементарной функции | requires | [127](../registry/01.md#tfkp-course-0127) Функция комплексной переменной | проект |
| [536](../registry/05.md#tfkp-course-0536) Выделение компонент элементарной функции | uses_result | [113](../registry/01.md#tfkp-course-0113) Формула Эйлера | проект |
| [537](../registry/05.md#tfkp-course-0537) Вычисление всех значений логарифма и степени | uses_result | [107](../registry/01.md#tfkp-course-0107) Полярные формы числа | проект |
| [538](../registry/05.md#tfkp-course-0538) Решение уравнений заменой экспоненты | requires | [127](../registry/01.md#tfkp-course-0127) Функция комплексной переменной | проект |
| [538](../registry/05.md#tfkp-course-0538) Решение уравнений заменой экспоненты | uses_result | [112](../registry/01.md#tfkp-course-0112) Формула корней комплексного числа | проект |
| [538](../registry/05.md#tfkp-course-0538) Решение уравнений заменой экспоненты | uses_result | [113](../registry/01.md#tfkp-course-0113) Формула Эйлера | проект |
| [539](../registry/05.md#tfkp-course-0539) Выбор ветви по начальному значению | requires | [132](../registry/01.md#tfkp-course-0132) Ветвь многозначной функции | проект |
| [539](../registry/05.md#tfkp-course-0539) Выбор ветви по начальному значению | uses_result | [107](../registry/01.md#tfkp-course-0107) Полярные формы числа | проект |
| [547](../registry/05.md#tfkp-course-0547) Существование аналитического логарифма | requires | [26](../registry/01.md#tfkp-pilot-0026) Односвязная область | проект |
| [551](../registry/05.md#tfkp-course-0551) Лист римановой поверхности | requires | [129](../registry/01.md#tfkp-course-0129) Многозначная функция | проект |
| [555](../registry/05.md#tfkp-course-0555) Обратные тригонометрические функции как соответствия | requires | [127](../registry/01.md#tfkp-course-0127) Функция комплексной переменной | проект |
| [1111](../registry/05.md#tfkp-course-1111) Все значения элементарных выражений | solves_with | [134](../registry/01.md#tfkp-course-0134) Алгебраические преобразования комплексных выражений | проект |
| [1112](../registry/05.md#tfkp-course-1112) Все решения элементарных уравнений | solves_with | [134](../registry/01.md#tfkp-course-0134) Алгебраические преобразования комплексных выражений | проект |
| [1112](../registry/05.md#tfkp-course-1112) Все решения элементарных уравнений | solves_with | [135](../registry/01.md#tfkp-course-0135) Вычисления в полярных координатах | проект |

## 5 → 2

| Откуда | Связь | Куда | Этап |
| --- | --- | --- | --- |
| [8](../registry/05.md#tfkp-demo-0008) Комплексная экспонента | example_of | [2](../registry/02.md#tfkp-demo-0002) Целая функция | пилот |
| [501](../registry/05.md#tfkp-course-0501) Аналитическое продолжение | requires | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | проект |
| [503](../registry/05.md#tfkp-course-0503) Принцип аналитического продолжения | requires | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | проект |
| [504](../registry/05.md#tfkp-course-0504) Продолжение через общую дугу границы | requires | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | проект |
| [504](../registry/05.md#tfkp-course-0504) Продолжение через общую дугу границы | requires | [52](../registry/02.md#tfkp-pilot-0052) Непрерывность функции на замыкании | проект |
| [504](../registry/05.md#tfkp-course-0504) Продолжение через общую дугу границы | concludes | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | проект |
| [519](../registry/05.md#tfkp-course-0519) Продолжение аналитических тождеств | requires | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | проект |
| [520](../registry/05.md#tfkp-course-0520) Свойства экспоненты | requires | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | проект |
| [542](../registry/05.md#tfkp-course-0542) Многочлен комплексного переменного | is_a | [2](../registry/02.md#tfkp-demo-0002) Целая функция | проект |
| [545](../registry/05.md#tfkp-course-0545) Неограниченность как препятствие продолжению | uses_in_proof | [235](../registry/02.md#tfkp-course-0235) Непрерывный образ компакта | проект |
| [547](../registry/05.md#tfkp-course-0547) Существование аналитического логарифма | requires | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | проект |
| [547](../registry/05.md#tfkp-course-0547) Существование аналитического логарифма | requires | [59](../registry/02.md#tfkp-pilot-0059) Отсутствие нулей в области | проект |
| [1123](../registry/05.md#tfkp-course-1123) Производная выбранного корня | solves_with | [14](../registry/02.md#tfkp-pilot-0014) Критерий комплексной дифференцируемости | проект |

## 5 → 3

| Откуда | Связь | Куда | Этап |
| --- | --- | --- | --- |
| [504](../registry/05.md#tfkp-course-0504) Продолжение через общую дугу границы | requires | [301](../registry/03.md#tfkp-course-0301) Кусочно-гладкий путь | проект |
| [504](../registry/05.md#tfkp-course-0504) Продолжение через общую дугу границы | uses_in_proof | [20](../registry/03.md#tfkp-pilot-0020) Интегральная формула Коши | проект |
| [504](../registry/05.md#tfkp-course-0504) Продолжение через общую дугу границы | uses_in_proof | [38](../registry/03.md#tfkp-pilot-0038) Аналитичность интеграла типа Коши | проект |
| [540](../registry/05.md#tfkp-course-0540) Продолжение по граничным значениям | requires | [301](../registry/03.md#tfkp-course-0301) Кусочно-гладкий путь | проект |
| [547](../registry/05.md#tfkp-course-0547) Существование аналитического логарифма | uses_in_proof | [39](../registry/03.md#tfkp-pilot-0039) Интеграл с переменным верхним пределом | проект |

## 5 → 4

| Откуда | Связь | Куда | Этап |
| --- | --- | --- | --- |
| [502](../registry/05.md#tfkp-course-0502) Аналитический элемент | requires | [423](../registry/04.md#tfkp-course-0423) Ряд Тейлора | проект |
| [503](../registry/05.md#tfkp-course-0503) Принцип аналитического продолжения | uses_in_proof | [440](../registry/04.md#tfkp-course-0440) Теорема единственности | проект |
| [512](../registry/05.md#tfkp-course-0512) Особая точка на окружности сходимости | applies_to | [414](../registry/04.md#tfkp-course-0414) Степенной ряд | проект |
| [512](../registry/05.md#tfkp-course-0512) Особая точка на окружности сходимости | requires | [415](../registry/04.md#tfkp-course-0415) Радиус сходимости | проект |
| [512](../registry/05.md#tfkp-course-0512) Особая точка на окружности сходимости | requires | [416](../registry/04.md#tfkp-course-0416) Круг сходимости | проект |
| [512](../registry/05.md#tfkp-course-0512) Особая точка на окружности сходимости | uses_in_proof | [421](../registry/04.md#tfkp-course-0421) Теорема Тейлора | проект |
| [513](../registry/05.md#tfkp-course-0513) Радиус Тейлора по ближайшей особенности | requires | [423](../registry/04.md#tfkp-course-0423) Ряд Тейлора | проект |
| [513](../registry/05.md#tfkp-course-0513) Радиус Тейлора по ближайшей особенности | uses_in_proof | [421](../registry/04.md#tfkp-course-0421) Теорема Тейлора | проект |
| [517](../registry/05.md#tfkp-course-0517) Продолжение переносом центра | uses_result | [421](../registry/04.md#tfkp-course-0421) Теорема Тейлора | проект |
| [519](../registry/05.md#tfkp-course-0519) Продолжение аналитических тождеств | uses_in_proof | [440](../registry/04.md#tfkp-course-0440) Теорема единственности | проект |
| [540](../registry/05.md#tfkp-course-0540) Продолжение по граничным значениям | uses_result | [440](../registry/04.md#tfkp-course-0440) Теорема единственности | проект |
| [544](../registry/05.md#tfkp-course-0544) Продолжение вещественной функции степенным рядом | requires | [423](../registry/04.md#tfkp-course-0423) Ряд Тейлора | проект |
| [544](../registry/05.md#tfkp-course-0544) Продолжение вещественной функции степенным рядом | uses_in_proof | [440](../registry/04.md#tfkp-course-0440) Теорема единственности | проект |
| [1145](../registry/05.md#tfkp-course-1145) Функция с нулевым следом на дуге | solves_with | [440](../registry/04.md#tfkp-course-0440) Теорема единственности | проект |

## 6 → 1

| Откуда | Связь | Куда | Этап |
| --- | --- | --- | --- |
| [601](../registry/06.md#tfkp-course-0601) Кольцо | requires | [102](../registry/01.md#tfkp-course-0102) Комплексная плоскость | проект |
| [608](../registry/06.md#tfkp-course-0608) Изолированная особая точка | requires | [122](../registry/01.md#tfkp-course-0122) Проколотая окрестность | проект |
| [612](../registry/06.md#tfkp-course-0612) Неизолированная особая точка | requires | [124](../registry/01.md#tfkp-course-0124) Граница множества | проект |
| [613](../registry/06.md#tfkp-course-0613) Локальная ограниченность в проколотой окрестности | requires | [122](../registry/01.md#tfkp-course-0122) Проколотая окрестность | проект |
| [620](../registry/06.md#tfkp-course-0620) Изолированная особенность в бесконечности | requires | [120](../registry/01.md#tfkp-course-0120) Расширенная комплексная плоскость | проект |
| [623](../registry/06.md#tfkp-course-0623) Мероморфная функция | requires | [9](../registry/01.md#tfkp-pilot-0009) Область | проект |
| [629](../registry/06.md#tfkp-course-0629) Разложение по кольцам | uses_result | [138](../registry/01.md#tfkp-course-0138) Сумма геометрической прогрессии | проект |
| [630](../registry/06.md#tfkp-course-0630) Подстановка в локальные ряды Лорана | requires | [122](../registry/01.md#tfkp-course-0122) Проколотая окрестность | проект |
| [632](../registry/06.md#tfkp-course-0632) Исследование функции в бесконечности | requires | [120](../registry/01.md#tfkp-course-0120) Расширенная комплексная плоскость | проект |
| [637](../registry/06.md#tfkp-course-0637) Сохранение типа особенности при замене координаты | requires | [131](../registry/01.md#tfkp-course-0131) Однолистность на множестве | проект |
| [642](../registry/06.md#tfkp-course-0642) Проверка изолированности особенности | requires | [124](../registry/01.md#tfkp-course-0124) Граница множества | проект |

## 6 → 2

| Откуда | Связь | Куда | Этап |
| --- | --- | --- | --- |
| [606](../registry/06.md#tfkp-course-0606) Теорема Лорана | requires | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | проект |
| [606](../registry/06.md#tfkp-course-0606) Теорема Лорана | applies_to | [1](../registry/02.md#tfkp-demo-0001) Аналитическая функция | проект |
| [608](../registry/06.md#tfkp-course-0608) Изолированная особая точка | requires | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | проект |
| [637](../registry/06.md#tfkp-course-0637) Сохранение типа особенности при замене координаты | requires | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | проект |
| [638](../registry/06.md#tfkp-course-0638) Нуль в бесконечности | requires | [207](../registry/02.md#tfkp-course-0207) Аналитичность в бесконечности | проект |
| [639](../registry/06.md#tfkp-course-0639) Существенная особенность обратной величины | requires | [59](../registry/02.md#tfkp-pilot-0059) Отсутствие нулей в области | проект |
| [1159](../registry/06.md#tfkp-course-1159) Предел 1/sin z вдоль последовательности | solves_with | [236](../registry/02.md#tfkp-course-0236) Проверка предела и непрерывности | проект |

## 6 → 3

| Откуда | Связь | Куда | Этап |
| --- | --- | --- | --- |
| [606](../registry/06.md#tfkp-course-0606) Теорема Лорана | uses_in_proof | [309](../registry/03.md#tfkp-course-0309) Интегральная формула Коши для полной границы | проект |
| [606](../registry/06.md#tfkp-course-0606) Теорема Лорана | uses_in_proof | [307](../registry/03.md#tfkp-course-0307) Деформация контура в области аналитичности | проект |
| [640](../registry/06.md#tfkp-course-0640) Представление мероморфной функции на сфере | uses_in_proof | [7](../registry/03.md#tfkp-demo-0007) Теорема Лиувилля | проект |
| [641](../registry/06.md#tfkp-course-0641) Выделение главных частей | uses_result | [7](../registry/03.md#tfkp-demo-0007) Теорема Лиувилля | проект |

## 6 → 4

| Откуда | Связь | Куда | Этап |
| --- | --- | --- | --- |
| [605](../registry/06.md#tfkp-course-0605) Кольцо сходимости ряда Лорана | uses_in_proof | [417](../registry/04.md#tfkp-course-0417) Теорема Абеля для степенного ряда | проект |
| [605](../registry/06.md#tfkp-course-0605) Кольцо сходимости ряда Лорана | uses_in_proof | [419](../registry/04.md#tfkp-course-0419) Аналитичность суммы степенного ряда | проект |
| [606](../registry/06.md#tfkp-course-0606) Теорема Лорана | uses_in_proof | [410](../registry/04.md#tfkp-course-0410) Почленное интегрирование функционального ряда | проект |
| [617](../registry/06.md#tfkp-course-0617) Полюс и нуль обратной величины | uses_in_proof | [437](../registry/04.md#tfkp-course-0437) Локальное разложение в окрестности нуля | проект |
| [629](../registry/06.md#tfkp-course-0629) Разложение по кольцам | uses_result | [420](../registry/04.md#tfkp-course-0420) Почленные операции со степенным рядом | проект |
| [630](../registry/06.md#tfkp-course-0630) Подстановка в локальные ряды Лорана | uses_result | [421](../registry/04.md#tfkp-course-0421) Теорема Тейлора | проект |
| [630](../registry/06.md#tfkp-course-0630) Подстановка в локальные ряды Лорана | uses_result | [424](../registry/04.md#tfkp-course-0424) Единственность коэффициентов степенного ряда | проект |
| [640](../registry/06.md#tfkp-course-0640) Представление мероморфной функции на сфере | uses_in_proof | [445](../registry/04.md#tfkp-course-0445) Конечность числа нулей на компакте | проект |
| [642](../registry/06.md#tfkp-course-0642) Проверка изолированности особенности | uses_result | [438](../registry/04.md#tfkp-course-0438) Теорема о нулях аналитической функции | проект |

## 6 → 5

| Откуда | Связь | Куда | Этап |
| --- | --- | --- | --- |
| [634](../registry/06.md#tfkp-course-0634) Обычная точка окружности геометрического ряда | example_of | [510](../registry/05.md#tfkp-course-0510) Правильная точка границы | проект |
| [635](../registry/06.md#tfkp-course-0635) Препятствие продолжению геометрического ряда | example_of | [511](../registry/05.md#tfkp-course-0511) Особая точка аналитического элемента | проект |
| [642](../registry/06.md#tfkp-course-0642) Проверка изолированности особенности | uses_result | [541](../registry/05.md#tfkp-course-0541) Нули и периоды синуса и косинуса | проект |
| [1158](../registry/06.md#tfkp-course-1158) Сумма полюсов дроби с синусом | solves_with | [541](../registry/05.md#tfkp-course-0541) Нули и периоды синуса и косинуса | проект |

## 7 → 1

| Откуда | Связь | Куда | Этап |
| --- | --- | --- | --- |
| [706](../registry/07.md#tfkp-course-0706) Сумма вычетов на сфере | requires | [120](../registry/01.md#tfkp-course-0120) Расширенная комплексная плоскость | проект |
| [717](../registry/07.md#tfkp-course-0717) Равномерное убывание на больших дугах | requires | [127](../registry/01.md#tfkp-course-0127) Функция комплексной переменной | проект |
| [731](../registry/07.md#tfkp-course-0731) Рационализация тригонометрического интеграла | uses_result | [113](../registry/01.md#tfkp-course-0113) Формула Эйлера | проект |
| [734](../registry/07.md#tfkp-course-0734) Контур с разрезом вдоль полуоси | requires | [132](../registry/01.md#tfkp-course-0132) Ветвь многозначной функции | проект |
| [744](../registry/07.md#tfkp-course-0744) Степенная оценка на бесконечности | requires | [127](../registry/01.md#tfkp-course-0127) Функция комплексной переменной | проект |
| [745](../registry/07.md#tfkp-course-0745) Сходимость интеграла по всей прямой | requires | [127](../registry/01.md#tfkp-course-0127) Функция комплексной переменной | проект |
| [747](../registry/07.md#tfkp-course-0747) Исчезновение произведения zf(z) на дуге | requires | [127](../registry/01.md#tfkp-course-0127) Функция комплексной переменной | проект |

## 7 → 2

| Откуда | Связь | Куда | Этап |
| --- | --- | --- | --- |
| [705](../registry/07.md#tfkp-course-0705) Основная теорема теории вычетов | requires | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | проект |
| [715](../registry/07.md#tfkp-course-0715) Теорема Руше | requires | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | проект |

## 7 → 3

| Откуда | Связь | Куда | Этап |
| --- | --- | --- | --- |
| [705](../registry/07.md#tfkp-course-0705) Основная теорема теории вычетов | requires | [10](../registry/03.md#tfkp-pilot-0010) Замкнутый контур | проект |
| [705](../registry/07.md#tfkp-course-0705) Основная теорема теории вычетов | requires | [302](../registry/03.md#tfkp-course-0302) Положительная ориентация границы | проект |
| [705](../registry/07.md#tfkp-course-0705) Основная теорема теории вычетов | applies_to | [32](../registry/03.md#tfkp-pilot-0032) Комплексный интеграл по кривой | проект |
| [705](../registry/07.md#tfkp-course-0705) Основная теорема теории вычетов | uses_in_proof | [47](../registry/03.md#tfkp-pilot-0047) Теорема Коши для полной границы | проект |
| [707](../registry/07.md#tfkp-course-0707) Интеграл через внешние вычеты | requires | [10](../registry/03.md#tfkp-pilot-0010) Замкнутый контур | проект |
| [711](../registry/07.md#tfkp-course-0711) Отсутствие нулей и полюсов на контуре | requires | [10](../registry/03.md#tfkp-pilot-0010) Замкнутый контур | проект |
| [712](../registry/07.md#tfkp-course-0712) Теорема о разности числа нулей и полюсов | requires | [302](../registry/03.md#tfkp-course-0302) Положительная ориентация границы | проект |
| [713](../registry/07.md#tfkp-course-0713) Принцип аргумента | requires | [302](../registry/03.md#tfkp-course-0302) Положительная ориентация границы | проект |
| [714](../registry/07.md#tfkp-course-0714) Строгое преобладание на контуре | requires | [10](../registry/03.md#tfkp-pilot-0010) Замкнутый контур | проект |
| [715](../registry/07.md#tfkp-course-0715) Теорема Руше | requires | [10](../registry/03.md#tfkp-pilot-0010) Замкнутый контур | проект |
| [718](../registry/07.md#tfkp-course-0718) Оценка большой полуокружности | uses_in_proof | [17](../registry/03.md#tfkp-pilot-0017) Оценка модуля интеграла по кривой | проект |
| [725](../registry/07.md#tfkp-course-0725) Интеграл с дробной степенью на полуоси | uses_in_proof | [17](../registry/03.md#tfkp-pilot-0017) Оценка модуля интеграла по кривой | проект |
| [730](../registry/07.md#tfkp-course-0730) Вычисление контурных интегралов вычетами | applies_to | [32](../registry/03.md#tfkp-pilot-0032) Комплексный интеграл по кривой | проект |
| [730](../registry/07.md#tfkp-course-0730) Вычисление контурных интегралов вычетами | requires | [302](../registry/03.md#tfkp-course-0302) Положительная ориентация границы | проект |
| [734](../registry/07.md#tfkp-course-0734) Контур с разрезом вдоль полуоси | uses_result | [17](../registry/03.md#tfkp-pilot-0017) Оценка модуля интеграла по кривой | проект |
| [735](../registry/07.md#tfkp-course-0735) Интегрирование по сектору | requires | [301](../registry/03.md#tfkp-course-0301) Кусочно-гладкий путь | проект |
| [735](../registry/07.md#tfkp-course-0735) Интегрирование по сектору | uses_result | [17](../registry/03.md#tfkp-pilot-0017) Оценка модуля интеграла по кривой | проект |
| [736](../registry/07.md#tfkp-course-0736) Поворот и сдвиг пути для гауссовых интегралов | requires | [301](../registry/03.md#tfkp-course-0301) Кусочно-гладкий путь | проект |
| [736](../registry/07.md#tfkp-course-0736) Поворот и сдвиг пути для гауссовых интегралов | uses_result | [49](../registry/03.md#tfkp-pilot-0049) Теорема Коши для границы односвязной области | проект |
| [736](../registry/07.md#tfkp-course-0736) Поворот и сдвиг пути для гауссовых интегралов | uses_result | [17](../registry/03.md#tfkp-pilot-0017) Оценка модуля интеграла по кривой | проект |
| [736](../registry/07.md#tfkp-course-0736) Поворот и сдвиг пути для гауссовых интегралов | uses_result | [307](../registry/03.md#tfkp-course-0307) Деформация контура в области аналитичности | проект |
| [737](../registry/07.md#tfkp-course-0737) Обход полюса малой полуокружностью | uses_result | [17](../registry/03.md#tfkp-pilot-0017) Оценка модуля интеграла по кривой | проект |
| [748](../registry/07.md#tfkp-course-0748) Формула разреза для произвольного нецелого показателя | uses_in_proof | [17](../registry/03.md#tfkp-pilot-0017) Оценка модуля интеграла по кривой | проект |
| [751](../registry/07.md#tfkp-course-0751) Вклад малой дуги у простого полюса | uses_in_proof | [17](../registry/03.md#tfkp-pilot-0017) Оценка модуля интеграла по кривой | проект |
| [753](../registry/07.md#tfkp-course-0753) Приращение аргумента вдоль пути | requires | [301](../registry/03.md#tfkp-course-0301) Кусочно-гладкий путь | проект |
| [754](../registry/07.md#tfkp-course-0754) Интегралы Френеля по полуоси | requires | [301](../registry/03.md#tfkp-course-0301) Кусочно-гладкий путь | проект |
| [754](../registry/07.md#tfkp-course-0754) Интегралы Френеля по полуоси | uses_in_proof | [49](../registry/03.md#tfkp-pilot-0049) Теорема Коши для границы односвязной области | проект |
| [754](../registry/07.md#tfkp-course-0754) Интегралы Френеля по полуоси | uses_in_proof | [17](../registry/03.md#tfkp-pilot-0017) Оценка модуля интеграла по кривой | проект |

## 7 → 4

| Откуда | Связь | Куда | Этап |
| --- | --- | --- | --- |
| [710](../registry/07.md#tfkp-course-0710) Знак логарифмического вычета | uses_in_proof | [437](../registry/04.md#tfkp-course-0437) Локальное разложение в окрестности нуля | проект |
| [729](../registry/07.md#tfkp-course-0729) Выделение коэффициента для вычета | uses_result | [421](../registry/04.md#tfkp-course-0421) Теорема Тейлора | проект |
| [751](../registry/07.md#tfkp-course-0751) Вклад малой дуги у простого полюса | uses_in_proof | [437](../registry/04.md#tfkp-course-0437) Локальное разложение в окрестности нуля | проект |

## 7 → 5

| Откуда | Связь | Куда | Этап |
| --- | --- | --- | --- |
| [716](../registry/07.md#tfkp-course-0716) Основная теорема алгебры | applies_to | [542](../registry/05.md#tfkp-course-0542) Многочлен комплексного переменного | проект |
| [719](../registry/07.md#tfkp-course-0719) Интеграл по вещественной оси через верхние вычеты | requires | [501](../registry/05.md#tfkp-course-0501) Аналитическое продолжение | проект |
| [724](../registry/07.md#tfkp-course-0724) Интеграл Фурье через вычеты при положительной частоте | requires | [501](../registry/05.md#tfkp-course-0501) Аналитическое продолжение | проект |
| [725](../registry/07.md#tfkp-course-0725) Интеграл с дробной степенью на полуоси | requires | [531](../registry/05.md#tfkp-course-0531) Общая степенная функция | проект |
| [725](../registry/07.md#tfkp-course-0725) Интеграл с дробной степенью на полуоси | requires | [543](../registry/05.md#tfkp-course-0543) Рациональная функция | проект |
| [727](../registry/07.md#tfkp-course-0727) Формула для чётной функции на полуоси | requires | [543](../registry/05.md#tfkp-course-0543) Рациональная функция | проект |
| [731](../registry/07.md#tfkp-course-0731) Рационализация тригонометрического интеграла | requires | [543](../registry/05.md#tfkp-course-0543) Рациональная функция | проект |
| [732](../registry/07.md#tfkp-course-0732) Замыкание вещественной оси полуокружностью | applies_to | [543](../registry/05.md#tfkp-course-0543) Рациональная функция | проект |
| [734](../registry/07.md#tfkp-course-0734) Контур с разрезом вдоль полуоси | requires | [531](../registry/05.md#tfkp-course-0531) Общая степенная функция | проект |
| [742](../registry/07.md#tfkp-course-0742) Интеграл Фурье при отрицательной частоте | requires | [501](../registry/05.md#tfkp-course-0501) Аналитическое продолжение | проект |
| [746](../registry/07.md#tfkp-course-0746) Формула вычетов при заданной сходимости на прямой | requires | [501](../registry/05.md#tfkp-course-0501) Аналитическое продолжение | проект |
| [748](../registry/07.md#tfkp-course-0748) Формула разреза для произвольного нецелого показателя | requires | [531](../registry/05.md#tfkp-course-0531) Общая степенная функция | проект |
| [748](../registry/07.md#tfkp-course-0748) Формула разреза для произвольного нецелого показателя | requires | [543](../registry/05.md#tfkp-course-0543) Рациональная функция | проект |
| [750](../registry/07.md#tfkp-course-0750) Интеграл рациональной функции синуса и косинуса | requires | [543](../registry/05.md#tfkp-course-0543) Рациональная функция | проект |

## 7 → 6

| Откуда | Связь | Куда | Этап |
| --- | --- | --- | --- |
| [701](../registry/07.md#tfkp-course-0701) Вычет в конечной точке | requires | [608](../registry/06.md#tfkp-course-0608) Изолированная особая точка | проект |
| [702](../registry/07.md#tfkp-course-0702) Вычет в бесконечности | requires | [620](../registry/06.md#tfkp-course-0620) Изолированная особенность в бесконечности | проект |
| [705](../registry/07.md#tfkp-course-0705) Основная теорема теории вычетов | requires | [608](../registry/06.md#tfkp-course-0608) Изолированная особая точка | проект |
| [706](../registry/07.md#tfkp-course-0706) Сумма вычетов на сфере | requires | [608](../registry/06.md#tfkp-course-0608) Изолированная особая точка | проект |
| [708](../registry/07.md#tfkp-course-0708) Логарифмическая производная | requires | [623](../registry/06.md#tfkp-course-0623) Мероморфная функция | проект |
| [710](../registry/07.md#tfkp-course-0710) Знак логарифмического вычета | uses_in_proof | [617](../registry/06.md#tfkp-course-0617) Полюс и нуль обратной величины | проект |
| [712](../registry/07.md#tfkp-course-0712) Теорема о разности числа нулей и полюсов | requires | [623](../registry/06.md#tfkp-course-0623) Мероморфная функция | проект |
| [712](../registry/07.md#tfkp-course-0712) Теорема о разности числа нулей и полюсов | applies_to | [623](../registry/06.md#tfkp-course-0623) Мероморфная функция | проект |
| [713](../registry/07.md#tfkp-course-0713) Принцип аргумента | requires | [623](../registry/06.md#tfkp-course-0623) Мероморфная функция | проект |
| [719](../registry/07.md#tfkp-course-0719) Интеграл по вещественной оси через верхние вычеты | requires | [608](../registry/06.md#tfkp-course-0608) Изолированная особая точка | проект |
| [728](../registry/07.md#tfkp-course-0728) Вычисление вычета по порядку полюса | applies_to | [610](../registry/06.md#tfkp-course-0610) Полюс | проект |
| [728](../registry/07.md#tfkp-course-0728) Вычисление вычета по порядку полюса | uses_result | [617](../registry/06.md#tfkp-course-0617) Полюс и нуль обратной величины | проект |
| [729](../registry/07.md#tfkp-course-0729) Выделение коэффициента для вычета | applies_to | [608](../registry/06.md#tfkp-course-0608) Изолированная особая точка | проект |
| [729](../registry/07.md#tfkp-course-0729) Выделение коэффициента для вычета | uses_result | [606](../registry/06.md#tfkp-course-0606) Теорема Лорана | проект |
| [729](../registry/07.md#tfkp-course-0729) Выделение коэффициента для вычета | uses_result | [607](../registry/06.md#tfkp-course-0607) Коэффициенты Лорана | проект |
| [737](../registry/07.md#tfkp-course-0737) Обход полюса малой полуокружностью | requires | [621](../registry/06.md#tfkp-course-0621) Простой полюс | проект |
| [751](../registry/07.md#tfkp-course-0751) Вклад малой дуги у простого полюса | requires | [621](../registry/06.md#tfkp-course-0621) Простой полюс | проект |
| [1162](../registry/07.md#tfkp-course-1162) Вычеты дробей с полюсами | solves_with | [632](../registry/06.md#tfkp-course-0632) Исследование функции в бесконечности | проект |
| [1163](../registry/07.md#tfkp-course-1163) Вычеты композиций с обратными степенями | solves_with | [632](../registry/06.md#tfkp-course-0632) Исследование функции в бесконечности | проект |
| [1164](../registry/07.md#tfkp-course-1164) Вычеты тригонометрических частных | solves_with | [632](../registry/06.md#tfkp-course-0632) Исследование функции в бесконечности | проект |

## 8 → 1

| Откуда | Связь | Куда | Этап |
| --- | --- | --- | --- |
| [801](../registry/08.md#tfkp-course-0801) Локальная однолистность | requires | [121](../registry/01.md#tfkp-course-0121) Окрестность точки | реализовано |
| [801](../registry/08.md#tfkp-course-0801) Локальная однолистность | requires | [128](../registry/01.md#tfkp-course-0128) Однозначная функция | реализовано |
| [801](../registry/08.md#tfkp-course-0801) Локальная однолистность | requires | [131](../registry/01.md#tfkp-course-0131) Однолистность на множестве | реализовано |
| [801](../registry/08.md#tfkp-course-0801) Локальная однолистность | requires | [141](../registry/01.md#tfkp-course-0141) Внутренняя точка | реализовано |
| [802](../registry/08.md#tfkp-course-0802) Конформность в точке | requires | [128](../registry/01.md#tfkp-course-0128) Однозначная функция | проект |
| [803](../registry/08.md#tfkp-course-0803) Конформное отображение областей | is_a | [128](../registry/01.md#tfkp-course-0128) Однозначная функция | проект |
| [803](../registry/08.md#tfkp-course-0803) Конформное отображение областей | has_property | [131](../registry/01.md#tfkp-course-0131) Однолистность на множестве | проект |
| [804](../registry/08.md#tfkp-course-0804) Сохранение ориентированных углов | requires | [128](../registry/01.md#tfkp-course-0128) Однозначная функция | проект |
| [805](../registry/08.md#tfkp-course-0805) Независимость растяжения от направления | requires | [128](../registry/01.md#tfkp-course-0128) Однозначная функция | проект |
| [806](../registry/08.md#tfkp-course-0806) Принцип сохранения области | requires | [9](../registry/01.md#tfkp-pilot-0009) Область | проект |
| [806](../registry/08.md#tfkp-course-0806) Принцип сохранения области | concludes | [126](../registry/01.md#tfkp-course-0126) Открытость множества | проект |
| [810](../registry/08.md#tfkp-course-0810) Критерий конформности на образ | requires | [128](../registry/01.md#tfkp-course-0128) Однозначная функция | проект |
| [811](../registry/08.md#tfkp-course-0811) Принцип соответствия границ | requires | [26](../registry/01.md#tfkp-pilot-0026) Односвязная область | проект |
| [811](../registry/08.md#tfkp-course-0811) Принцип соответствия границ | requires | [29](../registry/01.md#tfkp-pilot-0029) Ограниченная область | проект |
| [812](../registry/08.md#tfkp-course-0812) Граничное продолжение конформного отображения | requires | [29](../registry/01.md#tfkp-pilot-0029) Ограниченная область | проект |
| [814](../registry/08.md#tfkp-course-0814) Теорема Римана об отображении | requires | [26](../registry/01.md#tfkp-pilot-0026) Односвязная область | проект |
| [814](../registry/08.md#tfkp-course-0814) Теорема Римана об отображении | requires | [124](../registry/01.md#tfkp-course-0124) Граница множества | проект |
| [815](../registry/08.md#tfkp-course-0815) Единственность нормированного отображения на круг | requires | [26](../registry/01.md#tfkp-pilot-0026) Односвязная область | проект |
| [815](../registry/08.md#tfkp-course-0815) Единственность нормированного отображения на круг | requires | [124](../registry/01.md#tfkp-course-0124) Граница множества | проект |
| [816](../registry/08.md#tfkp-course-0816) Нормированное отображение между двумя областями | requires | [26](../registry/01.md#tfkp-pilot-0026) Односвязная область | проект |
| [816](../registry/08.md#tfkp-course-0816) Нормированное отображение между двумя областями | requires | [124](../registry/01.md#tfkp-course-0124) Граница множества | проект |
| [817](../registry/08.md#tfkp-course-0817) Дробно-линейная функция | requires | [120](../registry/01.md#tfkp-course-0120) Расширенная комплексная плоскость | проект |
| [819](../registry/08.md#tfkp-course-0819) Обобщённая окружность | requires | [120](../registry/01.md#tfkp-course-0120) Расширенная комплексная плоскость | проект |
| [831](../registry/08.md#tfkp-course-0831) Принцип максимума и минимума гармонической функции | requires | [29](../registry/01.md#tfkp-pilot-0029) Ограниченная область | проект |
| [832](../registry/08.md#tfkp-course-0832) Задача Дирихле для уравнения Лапласа | requires | [124](../registry/01.md#tfkp-course-0124) Граница множества | проект |
| [835](../registry/08.md#tfkp-course-0835) Среднее значение гармонической функции | requires | [30](../registry/01.md#tfkp-pilot-0030) Открытый круг | проект |
| [838](../registry/08.md#tfkp-course-0838) Отображение полос и секторов | requires | [132](../registry/01.md#tfkp-course-0132) Ветвь многозначной функции | проект |
| [839](../registry/08.md#tfkp-course-0839) Построение отображения области с разрезами | requires | [132](../registry/01.md#tfkp-course-0132) Ветвь многозначной функции | проект |
| [844](../registry/08.md#tfkp-course-0844) Конформное отображение второго рода | requires | [128](../registry/01.md#tfkp-course-0128) Однозначная функция | проект |
| [845](../registry/08.md#tfkp-course-0845) Конформное отображение на сфере | requires | [120](../registry/01.md#tfkp-course-0120) Расширенная комплексная плоскость | проект |
| [846](../registry/08.md#tfkp-course-0846) Нахождение образа кривой или области | requires | [127](../registry/01.md#tfkp-course-0127) Функция комплексной переменной | проект |
| [846](../registry/08.md#tfkp-course-0846) Нахождение образа кривой или области | uses_result | [113](../registry/01.md#tfkp-course-0113) Формула Эйлера | проект |
| [848](../registry/08.md#tfkp-course-0848) Оценка Шварца для круга | requires | [30](../registry/01.md#tfkp-pilot-0030) Открытый круг | проект |
| [851](../registry/08.md#tfkp-course-0851) Отображение полуплоскости на многоугольник | requires | [26](../registry/01.md#tfkp-pilot-0026) Односвязная область | проект |
| [852](../registry/08.md#tfkp-course-0852) Отображение многоугольных областей | requires | [26](../registry/01.md#tfkp-pilot-0026) Односвязная область | проект |

## 8 → 2

| Откуда | Связь | Куда | Этап |
| --- | --- | --- | --- |
| [803](../registry/08.md#tfkp-course-0803) Конформное отображение областей | has_property | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | проект |
| [806](../registry/08.md#tfkp-course-0806) Принцип сохранения области | requires | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | проект |
| [806](../registry/08.md#tfkp-course-0806) Принцип сохранения области | requires | [240](../registry/02.md#tfkp-course-0240) Непостоянство функции | проект |
| [807](../registry/08.md#tfkp-course-0807) Обратная функция в окрестности точки | requires | [206](../registry/02.md#tfkp-course-0206) Аналитичность в конечной точке | проект |
| [807](../registry/08.md#tfkp-course-0807) Обратная функция в окрестности точки | requires | [214](../registry/02.md#tfkp-course-0214) Ненулевая производная | проект |
| [808](../registry/08.md#tfkp-course-0808) Необходимое условие локальной однолистности | requires | [206](../registry/02.md#tfkp-course-0206) Аналитичность в конечной точке | проект |
| [808](../registry/08.md#tfkp-course-0808) Необходимое условие локальной однолистности | concludes | [214](../registry/02.md#tfkp-course-0214) Ненулевая производная | проект |
| [809](../registry/08.md#tfkp-course-0809) Критерий локальной однолистности | requires | [206](../registry/02.md#tfkp-course-0206) Аналитичность в конечной точке | проект |
| [810](../registry/08.md#tfkp-course-0810) Критерий конформности на образ | uses_in_proof | [215](../registry/02.md#tfkp-course-0215) Геометрический смысл производной | проект |
| [811](../registry/08.md#tfkp-course-0811) Принцип соответствия границ | requires | [52](../registry/02.md#tfkp-pilot-0052) Непрерывность функции на замыкании | проект |
| [811](../registry/08.md#tfkp-course-0811) Принцип соответствия границ | requires | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | проект |
| [813](../registry/08.md#tfkp-course-0813) Принцип симметрии Шварца | requires | [52](../registry/02.md#tfkp-pilot-0052) Непрерывность функции на замыкании | проект |
| [813](../registry/08.md#tfkp-course-0813) Принцип симметрии Шварца | requires | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | проект |
| [830](../registry/08.md#tfkp-course-0830) Конформная инвариантность гармоничности | requires | [217](../registry/02.md#tfkp-course-0217) Гармоничность | проект |
| [830](../registry/08.md#tfkp-course-0830) Конформная инвариантность гармоничности | concludes | [217](../registry/02.md#tfkp-course-0217) Гармоничность | проект |
| [830](../registry/08.md#tfkp-course-0830) Конформная инвариантность гармоничности | uses_in_proof | [14](../registry/02.md#tfkp-pilot-0014) Критерий комплексной дифференцируемости | проект |
| [831](../registry/08.md#tfkp-course-0831) Принцип максимума и минимума гармонической функции | requires | [217](../registry/02.md#tfkp-course-0217) Гармоничность | проект |
| [831](../registry/08.md#tfkp-course-0831) Принцип максимума и минимума гармонической функции | requires | [52](../registry/02.md#tfkp-pilot-0052) Непрерывность функции на замыкании | проект |
| [831](../registry/08.md#tfkp-course-0831) Принцип максимума и минимума гармонической функции | applies_to | [216](../registry/02.md#tfkp-course-0216) Гармоническая функция | проект |
| [832](../registry/08.md#tfkp-course-0832) Задача Дирихле для уравнения Лапласа | requires | [216](../registry/02.md#tfkp-course-0216) Гармоническая функция | проект |
| [835](../registry/08.md#tfkp-course-0835) Среднее значение гармонической функции | requires | [216](../registry/02.md#tfkp-course-0216) Гармоническая функция | проект |
| [835](../registry/08.md#tfkp-course-0835) Среднее значение гармонической функции | uses_in_proof | [219](../registry/02.md#tfkp-course-0219) Гармоничность компонент аналитической функции | проект |
| [835](../registry/08.md#tfkp-course-0835) Среднее значение гармонической функции | uses_in_proof | [220](../registry/02.md#tfkp-course-0220) Существование гармонически сопряжённой функции | проект |
| [840](../registry/08.md#tfkp-course-0840) Проверка однолистности и конформности | requires | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | проект |
| [840](../registry/08.md#tfkp-course-0840) Проверка однолистности и конформности | uses_result | [239](../registry/02.md#tfkp-course-0239) Якобиан аналитической функции | проект |
| [842](../registry/08.md#tfkp-course-0842) Ошибка о глобальной инъективности по производной | requires | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | проект |
| [848](../registry/08.md#tfkp-course-0848) Оценка Шварца для круга | requires | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | проект |
| [849](../registry/08.md#tfkp-course-0849) Гармонический потенциал | requires | [216](../registry/02.md#tfkp-course-0216) Гармоническая функция | проект |
| [851](../registry/08.md#tfkp-course-0851) Отображение полуплоскости на многоугольник | requires | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | проект |
| [853](../registry/08.md#tfkp-course-0853) Комплексный потенциал плоского течения | requires | [218](../registry/02.md#tfkp-course-0218) Сопряжённые гармонические функции | проект |
| [856](../registry/08.md#tfkp-course-0856) Комплексный потенциал электростатического поля | requires | [218](../registry/02.md#tfkp-course-0218) Сопряжённые гармонические функции | проект |
| [857](../registry/08.md#tfkp-course-0857) Анализ плоского поля по комплексному потенциалу | requires | [217](../registry/02.md#tfkp-course-0217) Гармоничность | проект |
| [857](../registry/08.md#tfkp-course-0857) Анализ плоского поля по комплексному потенциалу | uses_result | [219](../registry/02.md#tfkp-course-0219) Гармоничность компонент аналитической функции | проект |
| [859](../registry/08.md#tfkp-course-0859) Оператор Лапласа | requires | [217](../registry/02.md#tfkp-course-0217) Гармоничность | проект |
| [863](../registry/08.md#tfkp-course-0863) Отражение конформного отображения через отрезок | requires | [52](../registry/02.md#tfkp-pilot-0052) Непрерывность функции на замыкании | проект |

## 8 → 3

| Откуда | Связь | Куда | Этап |
| --- | --- | --- | --- |
| [811](../registry/08.md#tfkp-course-0811) Принцип соответствия границ | requires | [302](../registry/03.md#tfkp-course-0302) Положительная ориентация границы | проект |
| [815](../registry/08.md#tfkp-course-0815) Единственность нормированного отображения на круг | uses_in_proof | [22](../registry/03.md#tfkp-pilot-0022) Принцип максимума модуля | проект |
| [815](../registry/08.md#tfkp-course-0815) Единственность нормированного отображения на круг | uses_in_proof | [41](../registry/03.md#tfkp-pilot-0041) Принцип минимума модуля | проект |
| [835](../registry/08.md#tfkp-course-0835) Среднее значение гармонической функции | uses_in_proof | [21](../registry/03.md#tfkp-pilot-0021) Формула среднего значения | проект |
| [851](../registry/08.md#tfkp-course-0851) Отображение полуплоскости на многоугольник | requires | [302](../registry/03.md#tfkp-course-0302) Положительная ориентация границы | проект |

## 8 → 4

| Откуда | Связь | Куда | Этап |
| --- | --- | --- | --- |
| [808](../registry/08.md#tfkp-course-0808) Необходимое условие локальной однолистности | uses_in_proof | [437](../registry/04.md#tfkp-course-0437) Локальное разложение в окрестности нуля | проект |
| [808](../registry/08.md#tfkp-course-0808) Необходимое условие локальной однолистности | uses_in_proof | [438](../registry/04.md#tfkp-course-0438) Теорема о нулях аналитической функции | проект |
| [815](../registry/08.md#tfkp-course-0815) Единственность нормированного отображения на круг | uses_in_proof | [421](../registry/04.md#tfkp-course-0421) Теорема Тейлора | проект |

## 8 → 5

| Откуда | Связь | Куда | Этап |
| --- | --- | --- | --- |
| [813](../registry/08.md#tfkp-course-0813) Принцип симметрии Шварца | uses_in_proof | [504](../registry/05.md#tfkp-course-0504) Продолжение через общую дугу границы | проект |
| [828](../registry/08.md#tfkp-course-0828) Функция Жуковского | requires | [543](../registry/05.md#tfkp-course-0543) Рациональная функция | проект |
| [838](../registry/08.md#tfkp-course-0838) Отображение полос и секторов | uses_result | [520](../registry/05.md#tfkp-course-0520) Свойства экспоненты | проект |
| [846](../registry/08.md#tfkp-course-0846) Нахождение образа кривой или области | uses_result | [520](../registry/05.md#tfkp-course-0520) Свойства экспоненты | проект |
| [863](../registry/08.md#tfkp-course-0863) Отражение конформного отображения через отрезок | uses_in_proof | [504](../registry/05.md#tfkp-course-0504) Продолжение через общую дугу границы | проект |
| [1188](../registry/08.md#tfkp-course-1188) Образ для заданной ветви | solves_with | [539](../registry/05.md#tfkp-course-0539) Выбор ветви по начальному значению | проект |

## 8 → 7

| Откуда | Связь | Куда | Этап |
| --- | --- | --- | --- |
| [808](../registry/08.md#tfkp-course-0808) Необходимое условие локальной однолистности | uses_in_proof | [715](../registry/07.md#tfkp-course-0715) Теорема Руше | проект |
| [811](../registry/08.md#tfkp-course-0811) Принцип соответствия границ | uses_in_proof | [713](../registry/07.md#tfkp-course-0713) Принцип аргумента | проект |
| [857](../registry/08.md#tfkp-course-0857) Анализ плоского поля по комплексному потенциалу | uses_result | [705](../registry/07.md#tfkp-course-0705) Основная теорема теории вычетов | проект |

## 9 → 1

| Откуда | Связь | Куда | Этап |
| --- | --- | --- | --- |
| [901](../registry/09.md#tfkp-course-0901) Одностороннее преобразование Лапласа | requires | [127](../registry/01.md#tfkp-course-0127) Функция комплексной переменной | проект |
| [933](../registry/09.md#tfkp-course-0933) Равномерная ограниченность интегралов модуля на вертикалях | requires | [127](../registry/01.md#tfkp-course-0127) Функция комплексной переменной | проект |
| [934](../registry/09.md#tfkp-course-0934) Равномерное убывание в полуплоскости | requires | [127](../registry/01.md#tfkp-course-0127) Функция комплексной переменной | проект |

## 9 → 2

| Откуда | Связь | Куда | Этап |
| --- | --- | --- | --- |
| [911](../registry/09.md#tfkp-course-0911) Аналитичность изображения Лапласа | concludes | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | проект |
| [935](../registry/09.md#tfkp-course-0935) Достаточные условия существования оригинала | requires | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | проект |
| [936](../registry/09.md#tfkp-course-0936) Обращение по ряду в бесконечности | requires | [207](../registry/02.md#tfkp-course-0207) Аналитичность в бесконечности | проект |

## 9 → 3

| Откуда | Связь | Куда | Этап |
| --- | --- | --- | --- |
| [911](../registry/09.md#tfkp-course-0911) Аналитичность изображения Лапласа | uses_in_proof | [37](../registry/03.md#tfkp-pilot-0037) Дифференцирование интеграла по комплексному параметру | проект |
| [935](../registry/09.md#tfkp-course-0935) Достаточные условия существования оригинала | uses_in_proof | [20](../registry/03.md#tfkp-pilot-0020) Интегральная формула Коши | проект |
| [935](../registry/09.md#tfkp-course-0935) Достаточные условия существования оригинала | uses_in_proof | [49](../registry/03.md#tfkp-pilot-0049) Теорема Коши для границы односвязной области | проект |

## 9 → 4

| Откуда | Связь | Куда | Этап |
| --- | --- | --- | --- |
| [909](../registry/09.md#tfkp-course-0909) Существование изображения по оценке роста | concludes | [427](../registry/04.md#tfkp-course-0427) Равномерная сходимость несобственного интеграла | проект |
| [911](../registry/09.md#tfkp-course-0911) Аналитичность изображения Лапласа | uses_in_proof | [411](../registry/04.md#tfkp-course-0411) Первая теорема Вейерштрасса | проект |
| [915](../registry/09.md#tfkp-course-0915) Изображение вещественной степени | uses_in_proof | [440](../registry/04.md#tfkp-course-0440) Теорема единственности | проект |

## 9 → 5

| Откуда | Связь | Куда | Этап |
| --- | --- | --- | --- |
| [915](../registry/09.md#tfkp-course-0915) Изображение вещественной степени | requires | [531](../registry/05.md#tfkp-course-0531) Общая степенная функция | проект |
| [915](../registry/09.md#tfkp-course-0915) Изображение вещественной степени | requires | [550](../registry/05.md#tfkp-course-0550) Гамма-функция Эйлера | проект |
| [939](../registry/09.md#tfkp-course-0939) Обращение Лапласа вычетами | requires | [501](../registry/05.md#tfkp-course-0501) Аналитическое продолжение | проект |

## 9 → 6

| Откуда | Связь | Куда | Этап |
| --- | --- | --- | --- |
| [936](../registry/09.md#tfkp-course-0936) Обращение по ряду в бесконечности | requires | [638](../registry/06.md#tfkp-course-0638) Нуль в бесконечности | проект |
| [936](../registry/09.md#tfkp-course-0936) Обращение по ряду в бесконечности | uses_in_proof | [606](../registry/06.md#tfkp-course-0606) Теорема Лорана | проект |

## 9 → 7

| Откуда | Связь | Куда | Этап |
| --- | --- | --- | --- |
| [939](../registry/09.md#tfkp-course-0939) Обращение Лапласа вычетами | uses_result | [705](../registry/07.md#tfkp-course-0705) Основная теорема теории вычетов | проект |
| [939](../registry/09.md#tfkp-course-0939) Обращение Лапласа вычетами | uses_result | [722](../registry/07.md#tfkp-course-0722) Лемма Жордана для правой полуплоскости | проект |
| [939](../registry/09.md#tfkp-course-0939) Обращение Лапласа вычетами | uses_result | [723](../registry/07.md#tfkp-course-0723) Лемма Жордана для левой полуплоскости | проект |
| [939](../registry/09.md#tfkp-course-0939) Обращение Лапласа вычетами | uses_result | [704](../registry/07.md#tfkp-course-0704) Вычет в полюсе произвольного порядка | проект |
| [941](../registry/09.md#tfkp-course-0941) Решение задачи Коши операционным методом | uses_result | [704](../registry/07.md#tfkp-course-0704) Вычет в полюсе произвольного порядка | проект |
| [1181](../registry/09.md#tfkp-course-1181) Вертикальные интегралы с экспонентой | solves_with | [722](../registry/07.md#tfkp-course-0722) Лемма Жордана для правой полуплоскости | проект |
| [1181](../registry/09.md#tfkp-course-1181) Вертикальные интегралы с экспонентой | solves_with | [723](../registry/07.md#tfkp-course-0723) Лемма Жордана для левой полуплоскости | проект |

## 10 → 1

| Откуда | Связь | Куда | Этап |
| --- | --- | --- | --- |
| [1001](../registry/10.md#tfkp-course-1001) Интеграл с большим параметром | requires | [127](../registry/01.md#tfkp-course-0127) Функция комплексной переменной | проект |
| [1002](../registry/10.md#tfkp-course-1002) Асимптотическая эквивалентность | requires | [127](../registry/01.md#tfkp-course-0127) Функция комплексной переменной | проект |
| [1030](../registry/10.md#tfkp-course-1030) Оценка сверху по порядку | requires | [127](../registry/01.md#tfkp-course-0127) Функция комплексной переменной | проект |
| [1031](../registry/10.md#tfkp-course-1031) Бесконечно малая более высокого порядка | requires | [127](../registry/01.md#tfkp-course-0127) Функция комплексной переменной | проект |

## 10 → 2

| Откуда | Связь | Куда | Этап |
| --- | --- | --- | --- |
| [1015](../registry/10.md#tfkp-course-1015) Седловая точка фазы | requires | [206](../registry/02.md#tfkp-course-0206) Аналитичность в конечной точке | проект |
| [1022](../registry/10.md#tfkp-course-1022) Теорема о простом перевале | requires | [46](../registry/02.md#tfkp-pilot-0046) Аналитичность в области | проект |

## 10 → 3

| Откуда | Связь | Куда | Этап |
| --- | --- | --- | --- |
| [1022](../registry/10.md#tfkp-course-1022) Теорема о простом перевале | uses_in_proof | [307](../registry/03.md#tfkp-course-0307) Деформация контура в области аналитичности | проект |
| [1023](../registry/10.md#tfkp-course-1023) Обход перевала в одном секторе | uses_in_proof | [307](../registry/03.md#tfkp-course-0307) Деформация контура в области аналитичности | проект |
| [1024](../registry/10.md#tfkp-course-1024) Метод перевала | uses_result | [307](../registry/03.md#tfkp-course-0307) Деформация контура в области аналитичности | проект |

## 10 → 4

| Откуда | Связь | Куда | Этап |
| --- | --- | --- | --- |
| [1018](../registry/10.md#tfkp-course-1018) Локальная геометрия перевала | uses_in_proof | [421](../registry/04.md#tfkp-course-0421) Теорема Тейлора | проект |

## 10 → 5

| Откуда | Связь | Куда | Этап |
| --- | --- | --- | --- |
| [1028](../registry/10.md#tfkp-course-1028) Оценка хвоста гамма-интеграла | requires | [550](../registry/05.md#tfkp-course-0550) Гамма-функция Эйлера | проект |
