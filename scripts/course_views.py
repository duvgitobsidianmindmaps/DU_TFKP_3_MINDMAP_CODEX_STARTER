"""Производные представления реестра. Запись только по --write."""
import re
from collections import Counter, defaultdict
from graphlib import TopologicalSorter
from html import escape
from itertools import groupby
from urllib.parse import quote

from .course import COVERAGE, EDGES, FOLDERS, SECTIONS, number

KINDS = dict(zip(FOLDERS, ("Объекты", "Свойства", "Утверждения", "Формулы", "Методы",
                           "Примеры", "Контрпримеры", "Задачи", "Внешние результаты")))
HEAD = "<!-- Сборка из registry/*.jsonl и реализованных заметок. python -m scripts.course --write -->\n"
HOME = "[Сводка и обозначения](../reports/COURSE.md)"



def table(labels, rows):
    def line(row):
        return "| " + " | ".join(str(cell).replace("|", "&#124;") for cell in row) + " |"
    return "\n".join([line(labels), line(["---"] * len(labels)), *map(line, rows)])


def link(v):
    return f"[{number(v['id'])}](../registry/{v['section']:02}.md#{v['id'].lower()})"


def links(index, ids):
    return ", ".join(link(index[x]) for x in ids) or "—"


def exam_link(key):
    book, question = key.split("/")
    return f"[{book} {question}](../reports/{book}.md#{anchor(question)})"


def anchor(key):
    return "q-" + key.replace(".", "-").lower()


STAGE = {"pilot": "пилот", "implemented": "реализовано", "planned": "проект"}


def chapter(index, sec):
    lines = [f"# {sec}. {SECTIONS[sec]}", HOME,
             "Статус «проект» означает, что и текст, и связи требуют сверки. "
             "Числа в связях открывают вершины. Номера вопросов ведут к требованиям и пробелам."]
    for kind, label in KINDS.items():
        vs = [v for v in index.values() if v["section"] == sec and v["kind"] == kind]
        if not vs:
            continue
        lines.append(f"## {label} · {len(vs)}")
        for v in vs:
            status = STAGE[v["implementation"]]
            if v["implementation"] != "planned":
                status += " · " + v["review"]
            tags = [status]
            if v["implementation"] == "planned":
                tags.append({"topic_pointer": "указатель темы", "exam_only": "только условие",
                             "unlocated": "нет локатора"}[v["evidence"]])
            if "claim" in v:
                tags.extend([v["statement_kind"], {"refuted": "ложно", "candidate": "к сверке",
                             "accepted": "истинно" if v["implementation"] == "implemented" else "принято", "unresolved": "пробел"}[v["claim"]]])
            title = f"**{escape(v['title'])}**"
            if v["implementation"] == "implemented":
                path = quote(FOLDERS[kind] + "/" + v["title"] + ".md")
                title = f"[{title}](../vault/{path})"
            if v["aliases"]:
                title += " · " + ", ".join(map(escape, v["aliases"]))
            lines.extend([f"### {v['id']}", title + "<br>\n" + " · ".join(tags)])
            details = [escape(v["summary"]) + ". " + escape(v["conditions"]) + "."]
            if kind == "method":
                details.append("Другой подход — " + escape(v["alternative"]) + ".")
                details.append("Задачи — " + links(index, v["tasks"]) + ".")
            details.append("Источники — " + (" · ".join(v["sources"]) or "точное место не найдено, нужна сверка"))
            details.append("Вопросы — " + (", ".join(map(exam_link, v["exam"])) or "нет прямого пункта"))
            details.extend(f"`{field}` → {links(index, ts)}" for field, ts in v["relations"].items())
            if not v["relations"]:
                details.append("Исходящих отношений нет")
            lines.append("<br>\n".join(details))
    return lines


def exam_view(index, questions, book):
    qs = [q for q in questions if q["id"].startswith(book + "/")]
    lines = [f"# {book} · {len(qs)} требований", HOME + " · [Спорные места и нумерация](GAPS.md)",
             "В каждой записи перечислены опорные вершины. В скобках после статуса указаны "
             "номера ещё не подготовленных или не сверенных вершин. Все будущие доказательства "
             "и решения требуют проверки. Отсутствие специального указания оставляет выбор метода свободным."]
    if book == "EXK":
        lines.append("PDF подписан для третьего потока. Нумерация по части, странице начала и маркеру.")
    for group, series in groupby(qs, key=lambda q: q["id"].rsplit(".", 1)[0]):
        lines.append("## " + group.split("/")[1])
        for q in series:
            code = q["id"].split("/")[1]
            state = COVERAGE[q["coverage"]]
            if q["pending"]:
                state += " (" + ", ".join(str(number(i)) for i in q["pending"]) + ")"
            text = [f"**{code} · {escape(q['topic'])}** · PDF {q['pdf']} · {q['need']}",
                    "Разделы " + ", ".join(map(str, q["sections"])) + " · " + links(index, q["vertices"])]
            if q.get("extensions"):
                text.append("Отдельная будущая индексация уже данного ответа — " + links(index, q["extensions"]))
            if q["detail"]:
                text.append(escape(q["detail"]))
            if q["issue"]:
                state += " · " + q["issue"]
            if q["coverage"] not in {"pilot", "reviewed"}:
                if "доказательство" in q["need"]:
                    text.append("Требуемый ход доказательства ещё не подтверждён в базе.")
                elif "метод" in q["need"]:
                    text.append("Нужен разбор оставшихся вариантов." if q["coverage"] == "partial"
                                else "Решение и проверка применимости ещё не подготовлены.")
                else:
                    text.append("Нужна сверка формулировки и условий.")
            text.append("**" + state + "**")
            lines.extend(["### Q " + code.replace(".", "-"), "<br>\n".join(text)])
    return lines


def summary(index, questions):
    vs = list(index.values())
    planned = [v for v in vs if v["implementation"] == "planned"]
    present = [v for v in vs if v["implementation"] != "planned"]
    def counts(items):
        return Counter({f: sum(len(v["relations"].get(f, [])) for v in items) for f in EDGES})
    a, b = counts(present), counts(planned)
    lines = ["# ТФКП · реестр второго потока",
             f"**Вершин — {len(vs)}** · реализовано {len(present)}, в плане {len(planned)}. "
             f"**Прямых связей — {sum(a.values()) + sum(b.values())}** · {sum(a.values())} в YAML "
             f"и {sum(b.values())} в плане.",
             "[План по PR](PLAN.md) · [Связность и межраздельные связи](DEPENDENCIES.md) · "
             "[Пробелы и спорные места](GAPS.md) · [Исходные данные и сборка](../registry/README.md#этап-3)",
             f"Вершин без прямого экзаменационного пункта — {sum(not v['exam'] for v in vs)}. "
             f"Без теоретического указателя — {sum(v['evidence'] == 'unlocated' for v in vs)}. "
             f"Только условие из экзамена — {sum(v['evidence'] == 'exam_only' for v in vs)}. "
             "Сверка содержания и приёмка пользователем учитываются отдельно.",
             "## Будущие вершины по типу",
             "Столбец «Есть» учитывает все реализованные вершины. Девять столбцов типов показывают только добавления. "
             "У каждой вершины один основной раздел для подсчёта. Применения в других разделах видны в связях и экзамене."]
    stats = []
    for sec in [*SECTIONS, 0]:
        title = f"[{sec}. {SECTIONS[sec]}](../registry/{sec:02}.md)" if sec else "**Всего**"
        new = Counter(v["kind"] for v in planned if not sec or v["section"] == sec)
        old = sum(1 for v in present if not sec or v["section"] == sec)
        stats.append([title, old, *(new[k] for k in KINDS), sum(new.values())])
    lines.append(table(["Раздел", "Есть", *KINDS.values(), "В плане"], stats))
    lines.extend(["## Экзаменационная карта",
                  "Один пункт — один номер или маркер исходного перечня. Отдельно посчитаны "
                  "требования при разделении EX2016 4.2.7 и EXK II.5.2, II.5.19. "
                  "Буквенные варианты однотипного задания остаются внутри него.",
                  table(["Список", "Пунктов", "Требований", *COVERAGE.values()],
                        [exam_counts(questions, book) for book in ("EX2016", "EXK")]),
                  "«Пилот» означает, что в принятых материалах есть ответ в нужной форме. "
                  "«Сверено» означает проверку ответа по заданию при наполнении. "
                  "«Часть» оставляет непроверенные варианты. «План» указывает, какой ответ предстоит написать "
                  "и сверить. «Пробел» отмечает препятствие к буквальному выполнению. "
                  "EXK подписан для третьего потока. Программа второго потока взята из согласованных "
                  "десяти разделов пользователя из-за ранее полученного HTTP 403 на COURSE.",
                  "## Как читать реестр",
                  "Номер в ссылке равен цифровой части постоянного ID. Вопросы открываются из вершины, "
                  "из вопроса можно перейти к каждой опоре. Прочерк в обратной карте означает отсутствие "
                  "прямого вопроса. Для методов даны стратегия, ограничения, другой подход и практика.",
                  "Для пилота действуют исходные ссылки и статусы. Для записей со статусом «проект» все формулировки и "
                  "рёбра предварительные. ST print указывает печатную страницу начала темы из оглавления "
                  "ST, PDF 1–3. ST PDF и MIN PDF указывают места для сверки в файле с единицы. "
                  "Указатель темы не подтверждает конкретный вывод. EX2016 PDF задаёт условие задачи. "
                  "Подробности проверки и границы чтения приведены в [журнале пробелов](GAPS.md).",
                  "## Прямые связи по v1.1",
                  table(["Отношение", "Есть", "В плане"], [[f, a[f], b[f]] for f in EDGES]),
                  "В плане основания доказательства предварительные. В YAML указаны использованные результаты. "
                  "Ни транзитивные выводы, ни обратные связи, ни кандидаты на наследование в числа не входят."])
    return lines


def exam_counts(questions, book):
    qs = [q for q in questions if q["id"].startswith(book + "/")]
    count = Counter(q["coverage"] for q in qs)
    base = {re.sub("[абв]+$", "", q["id"]) for q in qs}
    return [f"[{book}]({book}.md)", len(base), len(qs), *(count[k] for k in COVERAGE)]


def component_sizes(vertices, edges):
    """Слабые компоненты индуцированного графа, включая одиночные вершины."""
    adjacent = {uid: set() for uid in vertices}
    for source, field, target in edges:
        if source in adjacent and target in adjacent:
            adjacent[source].add(target)
            adjacent[target].add(source)
    unseen = set(adjacent)
    sizes = []
    while unseen:
        stack = [unseen.pop()]
        size = 0
        while stack:
            node = stack.pop()
            size += 1
            for other in adjacent[node] & unseen:
                unseen.remove(other)
                stack.append(other)
        sizes.append(size)
    return sorted(sizes, reverse=True)


def dependencies(index):
    pairs = defaultdict(list)
    present = {uid for uid, v in index.items() if v["implementation"] != "planned"}
    direct, cross = [], []
    for uid, u in index.items():
        for field, targets in u["relations"].items():
            for t in targets:
                v = index[t]
                stages = {u["implementation"], v["implementation"]}
                row = [link(u) + " " + escape(u["title"]), field, link(v) + " " + escape(v["title"])]
                stage = "planned"
                if uid in present and t in present:
                    direct.append((uid, field, t))
                    stage = "pilot" if stages == {"pilot"} else "implemented"
                    if len(stages) > 1:
                        cross.append(row)
                if u["section"] != v["section"]:
                    pairs[u["section"], v["section"]].append([*row, STAGE[stage]])
    sizes = component_sizes(present, direct)
    lines = ["# Карта зависимостей", HOME,
             "## Реализованный граф",
             f"Заметок — {len(present)}, прямых рёбер YAML — {len(direct)}. "
             f"Число компонент слабой связности — {len(sizes)}. Вершин в каждой — {', '.join(map(str, sizes))}. "
             "Направление опускается только при обходе. План, ссылки в тексте и автоматические выводы исключены.",
             f"Прямые связи между пилотом и последующими заметками, включая связи внутри разделов ({len(cross)})",
             table(["Откуда", "Связь", "Куда"], cross),
             "## Межраздельные связи с учётом плана",
             f"Вне своего раздела заканчиваются {sum(map(len, pairs.values()))} прямых рёбер. "
             "Строка — исходный раздел, столбец — целевой. Направление задано смыслом отношения. "
             "Симметричная эквивалентность записана один раз.",
             table(["Из / в", *SECTIONS],
                   [[i, *(len(pairs.get((i, j), [])) or "·" for j in SECTIONS)] for i in SECTIONS]),
             "## Что проверять на стыках",
             "1. В №14 нужны одновременно №12 и №13 в точке. В №46 участвует также №51 во всей области. "
             "В №19 и №49 различаются положение контура и продолжение до края. №50 нельзя подставлять в доказательства.",
             "2. В №411 сравнить интегралы частичных сумм по №410 с формулой №23. "
             "В №421 контролировать меньшую окружность и перестановку ряда с интегралом. "
             "Для №419 не переносить путь через №411 на EXK II.5.8.",
             "3. №440 обосновывает согласование элементов в №503. №512 и №513 связывают "
             "радиус с невозможностью продолжения, в отличие от сходимости в отдельной точке.",
             "4. В №606 внутренний и внешний контуры имеют разные ориентации. "
             "№614, 616, 618 различают нулевую, конечную ненулевую и бесконечную главные части. "
             "Для №701 нужен лишь коэффициент с индексом −1. Его нуль сам по себе не определяет тип.",
             "5. Из №705 получить действительный интеграл можно после оценки дуги. "
             "Сопоставить №718, 720–723, 737 и скачок ветви в №734. Для №712 дополнительно проверить кратности.",
             "6. Сравнить локальный критерий №809 с глобальной инъективностью в №810. "
             "Для №811 нужен также контроль границы, для переноса задачи Дирихле — №830, 833, 834.",
             "7. Аналитичность №911 использует конечные интегралы №37 и ряд №411. "
             "В №939 выбор между №722 и №723 зависит от знака времени. №930 и №935 имеют разные входные данные.",
             "8. Переход от №1008 к №1022 требует допустимой деформации №307, выделения седла и "
             "учёта множителя направления. Преобразование Лапласа №901 не является условием метода №1011."]
    for (a, b), rows in sorted(pairs.items()):
        lines.extend([f"## {a} → {b}", table(["Откуда", "Связь", "Куда", "Этап"], rows)])
    return lines

ACCEPTANCE = [
    "Разделить нуль, ∞ и выбор угла. Проверить примеры многозначности и пределов, различить локальную и глобальную инъективность.",
    "Отличить вещественный дифференциал от частных производных. Проверить обе стороны критерия и препятствия к существованию сопряжённой функции.",
    "Сверить роли пути, границы и параметра, ориентации и допустимость деформации. №50 оставить вне оснований.",
    "Сверить перестановки пределов, радиус и край, изолированность нулей и кратность. Отдельно оценить допустимость доказательств №419.",
    "Указать разрезы, листы, области совпадения и радиусы. Проверить ветви в задачах о гармоничности и разложениях.",
    "Проверить оба контура Лорана, главную часть, поведение в ∞ и накопление особенностей. Сверить спорные подпункты 7.2.2.",
    "Проверить знак при ∞, обходы, оценку обеих дуг, четыре версии Жордана и кратности для Руше.",
    "Различить локальную обратимость и биекцию, зафиксировать нормировку, тип границы и ориентацию. Для приложений проверить след и единственность.",
    "Указать полуплоскости, начальные члены, обмен интегралов, причинность и условия обращения. Проверить ОДУ обратной подстановкой.",
    "Проверить отделённость максимума, вклад хвостов и концов, масштаб отсечения, ориентацию седла, порядок ошибки и компенсацию вкладов.",
]


def pages(items, qs):
    refs = defaultdict(set)
    def collect(source, spec):
        nums = [int(x) for x in re.findall(r"\d+", spec)]
        refs[source].update(range(nums[0], nums[-1] + 1))
    for v in items:
        for ref in v["sources"]:
            match = re.match(r"(ST|MIN|EXK|EX2016) (?:· )?(PDF|print) ([0-9–-]+)", ref)
            if match:
                collect(match[1] + " " + match[2], match[3])
    for q in qs:
        collect(q["id"].split("/")[0] + " PDF", q["pdf"])
    def compact(numbers):
        result = []
        for _, g in groupby(enumerate(sorted(numbers)), key=lambda pair: pair[1] - pair[0]):
            seq = [v for _, v in g]
            result.append(str(seq[0]) if len(seq) == 1 else f"{seq[0]}–{seq[-1]}")
        return ", ".join(result)
    return " · ".join(f"{source} {compact(refs[source])}" for source in
                      ["ST print", "ST PDF", "MIN PDF", "EX2016 PDF", "EXK PDF"] if source in refs)


def schedule(index):
    # Порядок редакционной подготовки. Никакой логической транзитивности.
    stage = {x: {801: 1, 230: 4, 1125: 5, 1140: 5}.get(number(x), v["section"])
             for x, v in index.items()}
    deps = {x: {t for targets in v["relations"].values() for t in targets
                if index[t]["implementation"] == "planned"}
            for x, v in index.items() if v["implementation"] == "planned"}
    groups = defaultdict(list)
    for x in TopologicalSorter({k: sorted(ts) for k, ts in deps.items()}).static_order():
        groups[stage[x]].append(x)
    order = [x for sec in SECTIONS for x in groups[sec]]
    position = {x: n for n, x in enumerate(order)}
    for x, targets in deps.items():
        if any(position[t] >= position[x] for t in targets):
            raise ValueError(f"Нарушен порядок создания для {x}")
    return stage, groups, deps


def plan(index, questions):
    stage, groups, deps = schedule(index)
    lines = ["# План наполнения · шаги и оставшиеся вершины", HOME,
             "Каждый блок проходит приёмку в отдельном PR. "
             "В графе «Есть» учтены реализованные вершины шага, без повторного подсчёта. "
             "№801 вводится с №131, №230 после Тейлора, №1125 и №1140 после разбора ветвей. "
             "Поэтому числа шагов отличаются от чисел разделов.",
             "Для каждого шага начать от актуального main после приёмки зависимостей. Найти точные места "
             "в ST, затем в MIN. Выписать кванторы, роли и все группы условий, проверить ход доказательства "
             "и ограничения экзамена. Для внешнего факта достаточно формулировки с источником. "
             "Неподтверждённый вариант оставить открытым, зависимую часть отложить.",
             "Ниже дан порядок по целям прямых ссылок с учётом всех созданных заметок. Это порядок записи, "
             "а не вывод теорем. При большом объёме допустимы последовательные PR по блокам со всеми необходимыми основаниями. "
             "При переносе из плана в реализацию сохранить ID. "
             "Для каждого PR обновить карту, проверить схему, имена, ссылки, статусы и отсутствие "
             "скопированного наследования, прогнать все тесты и приложить сверку по страницам."]
    stats = []
    for sec in SECTIONS:
        old = [v for v in index.values() if v["implementation"] != "planned" and stage[v["id"]] == sec]
        ids = groups[sec]
        items = old + [index[x] for x in ids]
        involved = {v["id"] for v in items}
        qs = [q for q in questions if involved.intersection(q["vertices"] + q.get("extensions", []))]
        prior = sorted({stage[t] for x in ids for ts in index[x]["relations"].values() for t in ts
                        if index[t]["implementation"] != "pilot" and stage[t] != sec})
        stats.append([sec, SECTIONS[sec], len(old), len(ids), ", ".join(map(str, prior)) or "пилот"])
        lines.extend([f"## {sec}. {SECTIONS[sec]}", "Сверка — " + pages(items, qs),
                      "Порядок — " + links(index, ids), "Приёмка — " + ACCEPTANCE[sec-1]])
        missing = [x for x in ids if not index[x]["sources"]]
        if missing:
            lines.append("Сначала найти теоретический локатор для " + links(index, missing) + ".")
            if any(number(x) == 150 for x in missing):
                lines.append("Общие формулы Виета остаются в плане. "
                             "Для двучлена достаточно корней единицы и конечной прогрессии. "
                             "[Проверенные места и границы поиска](GAPS.md#формулы-виета-и-двучлен).")
    lines.insert(4, table(["Шаг", "Тема", "Есть", "Создать", "Предыдущие шаги по ссылкам"], stats))
    lines.extend(["## 11. Итоговая приёмка",
                  f"Повторная сверка всех {len(index)} ID без новых вершин. Проверить каждый переход "
                  "из [карты зависимостей](DEPENDENCIES.md) в обоих направлениях просмотра. "
                  f"Сопоставить все {len(questions)} требований с ответами и фактическими доказательствами, "
                  "включая варианты внутри номеров. Повторно пройти нерешённые вопросы и темы вне экзамена, "
                  "особенно приложение 1 ST. Сопоставить исходные страницы с записями шагов 1–10. "
                  "Запустить структурные тесты, затем выборочно проверить навигацию и режим В в Obsidian. "
                  "Вынести итоговый отчёт с оставшимися пробелами в отдельный PR для приёмки."])
    return lines


def views(index, questions):
    result = {"reports/COURSE.md": summary(index, questions),
              "reports/DEPENDENCIES.md": dependencies(index), "reports/PLAN.md": plan(index, questions)}
    for book in ("EX2016", "EXK"):
        result[f"reports/{book}.md"] = exam_view(index, questions, book)
    for sec in SECTIONS:
        result[f"registry/{sec:02}.md"] = chapter(index, sec)
    return {name: HEAD + "\n\n".join(lines) + "\n" for name, lines in result.items()}
