"""Сборка и статическая проверка проекта. Запуск из корня: python -m scripts.course."""
import argparse
import json
import re
import unicodedata
from collections import defaultdict
from graphlib import TopologicalSorter
from pathlib import Path

from .validate import EDGES, FOLDERS, SUBTYPES, check_inheritance, validate

ROOT = Path(__file__).resolve().parents[1]
SECTIONS = dict(enumerate([
    "Комплексные числа и функции комплексной переменной",
    "Непрерывность, дифференцируемость и аналитичность",
    "Интегралы по кривым и интеграл типа Коши",
    "Ряды аналитических функций и степенные ряды",
    "Аналитическое продолжение и элементарные функции",
    "Ряды Лорана и особые точки",
    "Вычеты, несобственные интегралы и основная теорема алгебры",
    "Конформные отображения и их применения",
    "Операционное исчисление",
    "Метод перевала",
], 1))
COVERAGE = {"pilot": "пилот", "reviewed": "сверено", "partial": "часть", "planned": "план", "gap": "пробел"}
# Независимая опись маркеров и номеров в двух PDF. Четвёрки для EX2016 идут по .1–.4.
COUNTS = [
    (14, 6, 5, 4), (12, 2, 2, 4), (12, 4, 4, 7), (17, 8, 11, 10),
    (11, 3, 7, 3), (7, 0, 4, 7), (12, 3, 5, 7), (10, 6, 5, 4),
    (6, 3, 6, 3), (9, 4, 5, 2), (17, 5, 7, 12),
]
SPLIT = {"EX2016/4.2.7": ["а", "бв"], "EXK/II.5.2": ["а", "б"], "EXK/II.5.19": ["а", "б"]}
# Для EX2016 указан первый лист группы и переходы со следующего номера.
PAGES = [
    ("3 13=4", "4 6=4-5", "5", "5"), ("6", "6", "6", "7"),
    ("7", "8", "8", "8-9 2=9"), ("9 6=10", "10 4=10-11 5=11", "11", "11 3=12"),
    ("13", "13 2=13-14 3=14", "14", "14"), ("15", "", "15", "15 4=15-16 5=16"),
    ("16 11=17", "17 3=17-18", "18", "18 5=19"), ("19", "20", "20 2=21", "21"),
    ("21 5=22", "22", "22 6=23", "23"), ("23 9=24", "24 4=24-25", "25", "25"),
    ("25 2=26", "26 2=26-27 3=27 4=27-28 5=28", "28 3=29", "29 8=29-30 9=30"),
]


def census():
    groups = {f"EX2016/{i}.{j}": (count, PAGES[i-1][j-1])
              for i, row in enumerate(COUNTS, 1)
              for j, count in enumerate(row, 1) if count}
    for group, count in zip(("I.1", "I.2", "I.3", "I.4", "II.4", "II.5", "II.6"),
                            (42, 38, 21, 9, 8, 33, 7)):
        groups["EXK/" + group] = count, ("3 21=3-4" if group == "I.3" else group[-1])
    for group, (count, rule) in groups.items():
        page, *steps = rule.split()
        changes = dict(step.split("=") for step in steps)
        for i in range(1, count + 1):
            page = changes.get(str(i), page)
            key = f"{group}.{i}"
            for suffix in SPLIT.get(key, [""]):
                yield key + suffix, page


def require(ok, label):
    if not ok:
        raise ValueError(label)


def unique_pairs(items):
    result = dict(items)
    require(len(items) == len(result), "Повтор ключа JSON")
    return result


def rows(name):
    return [json.loads(line, object_pairs_hook=unique_pairs) for line in
            (ROOT / "registry" / (name + ".jsonl")).read_text(encoding="utf-8").splitlines()]


def exam_ref(key, pdf):
    book, code = key.split("/")
    group, tail = code.rsplit(".", 1)
    if book == "EXK":
        group = group.split(".")[0]
    return f"{book} · {group} · PDF {pdf.replace('-', '–')} · {tail}"


def read():
    notes, edges, errors = validate(ROOT / "vault")
    require(not errors, errors)
    index = {name: data["id"] for name, data in notes.items()}
    names = {uid: name for name, uid in index.items()}
    pilot = rows("pilot")
    implemented = rows("implemented")
    actual = pilot + implemented
    require(len(actual) == len(notes) and {v["id"] for v in actual} == set(names),
            "Набор ID заметок не совпадает с реестром реализации")
    pilot_ids = {v["id"] for v in pilot}
    for v in actual:
        uid = v["id"]
        stage = "pilot" if uid in pilot_ids else "implemented"
        require(uid.startswith(("TFKP-PILOT-", "TFKP-DEMO-") if stage == "pilot"
                               else "TFKP-COURSE-"), uid)
        require(v.keys() <= {"id", "section", "summary", "conditions", "alternative"}, uid)
        name = names[v["id"]]
        d = notes[name]
        v.update(title=name, kind=d["kind"], aliases=d.get("aliases", []),
                 implementation=stage, exam_refs=d["exam_refs"], review=d["status"], sources=d["source_refs"],
                 relations={k: sorted(index[t] for t in values)
                            for k, values in edges[name].items() if values})
        if d["kind"] == "statement":
            v.update(statement_kind=d["statement_kind"], claim=(
                "refuted" if d["truth_status"] is False else
                "accepted" if d["truth_status"] is True else "unresolved"))
    planned = rows("planned")
    for v in planned:
        require("review" not in v and "implementation" not in v, v["id"])
        v.update(implementation="planned", review="needs_review")
    return pilot + sorted(implemented + planned, key=lambda v: number(v["id"])), rows("questions")


def norm(s):
    s = unicodedata.normalize("NFC", s).casefold().replace("ё", "е")
    return re.sub(r"[\s‐‑–—-]+", " ", s).strip()


def number(uid):
    return int(uid.rsplit("-", 1)[1])


def validate_nodes(vertices):
    index, names, numbers = {}, {}, set()
    for v in vertices:
        uid, kind = v["id"], v["kind"]
        require(re.fullmatch(r"TFKP-(?:COURSE|PILOT|DEMO)-\d{4,}", uid), uid)
        n = number(uid)
        require(n not in numbers and uid not in index, f"Повтор ID или номера {uid}")
        numbers.add(n)
        index[uid] = v
        require(n > 0, uid)
        require(kind in FOLDERS and v["section"] in SECTIONS, uid)
        for field in ("aliases", "sources"):
            values = v[field]
            require(isinstance(values, list) and len(set(values)) == len(values) and
                    all(isinstance(a, str) and a.strip() for a in values), f"{field} {uid}")
        require(all(v[k].strip() for k in ("title", "conditions", "summary")), uid)
        for label in [v["title"], *v["aliases"]]:
            key = norm(label)
            require(key and key not in names, f"Повтор названия {label}, {uid}, {names.get(key)}")
            names[key] = uid
        if kind == "statement":
            require(v["statement_kind"] in SUBTYPES, uid)
            claims = {"candidate", "refuted"} if v["implementation"] == "planned" else {
                "accepted", "unresolved", "refuted"}
            require(v["claim"] in claims, uid)
        else:
            require(not ({"statement_kind", "claim"} & v.keys()), uid)
        if v["implementation"] == "planned":
            require(uid.startswith("TFKP-COURSE-") and v["review"] == "needs_review", uid)
            for loc in v["sources"]:
                require(re.fullmatch(r"(?:(?:ST PDF|MIN PDF|ST print) [1-9]\d*(?:-\d+)?|"
                                     r"EX2016 PDF \d+(?:-\d+)? §\d+\.\d+\.\d+[абв]*)", loc), loc)
        if kind == "method":
            require(v["relations"].get("uses_result") and v["alternative"].strip(), uid)
        if kind == "task":
            require(v["relations"].get("solves_with"), uid)
    graph = defaultdict(lambda: defaultdict(set))
    for uid, v in index.items():
        for field, targets in v["relations"].items():
            require(field in EDGES and isinstance(targets, list) and targets, f"{uid} {field}")
            src, dst = EDGES[field]
            require(len(targets) == len(set(targets)), f"Повтор ребра {uid} {field}")
            for target in targets:
                label = f"{uid} {field} → {target}"
                require(target in index and uid != target, label)
                other = index[target]
                require(v["implementation"] == "planned" or other["implementation"] != "planned", label)
                require(v["kind"] in src and other["kind"] in dst, label)
                require(field != "equivalent_to" or uid < target, label)
                require(v.get("claim") not in {"unresolved", "refuted"} or field == "requires", label)
                if field == "counterexample_to":
                    require(other.get("claim") == "refuted", label)
                else:
                    require(other.get("claim") not in {"unresolved", "refuted"}, label)
                graph[uid][field].add(target)
    errors = []
    check_inheritance(index, graph, errors)
    require(not errors, errors)
    tuple(TopologicalSorter({uid: graph[uid]["uses_in_proof"] for uid in index}).static_order())
    return index


def assemble(vertices, questions):
    index = validate_nodes(vertices)
    require([(q["id"], q["pdf"]) for q in questions] == list(census()),
            "Пропуск, повтор, порядок или страница вопроса")
    reverse = defaultdict(list)
    for q in questions:
        key, required, status = q["id"], q["vertices"], q["coverage"]
        all_ids = required + q.get("extensions", [])
        require(required and len(set(all_ids)) == len(all_ids) and set(all_ids) <= index.keys(), key)
        require(q["topic"].strip() and q["need"].strip() and status in COVERAGE, key)
        require(status not in {"gap", "partial"} or q["issue"].strip(), key)
        require(isinstance(required, list), key)
        complete = status in {"pilot", "reviewed"}
        if q.get("extensions"):
            require(complete and all(index[x]["implementation"] == "planned"
                                     for x in q["extensions"]), key)
        if complete:
            require(all(index[x]["review"] == "verified" and
                        index[x]["implementation"] != "planned" for x in required), key)
            require((status == "pilot") == all(index[x]["implementation"] == "pilot"
                                               for x in required), key)
            if status == "reviewed":
                require(q["detail"].strip() and not q["issue"].strip(), key)
                if "метод" in q["need"]:
                    require(any(index[x]["kind"] == "task" for x in required), key)
        if key in {"EXK/II.4.3", "EXK/II.5.8"}:
            require(status == "gap", key)
        if key == "EXK/II.5.8":
            require(all(number(x) != 411 for x in all_ids), key)
        missing = [x for x in required if index[x]["review"] != "verified"]
        require(complete or missing or (status in {"partial", "gap"} and q["issue"].strip()), key)
        q["pending"] = missing
        q["sections"] = sorted({index[x]["section"] for x in required})
        for x in all_ids:
            reverse[x].append(key)
    by_exam = {q["id"]: q for q in questions}
    for uid, v in index.items():
        v["exam"] = reverse[uid]
        if v["implementation"] == "pilot":
            v["evidence"] = "pilot_verified" if v["review"] == "verified" else "proof_gap"
        elif v["implementation"] == "implemented":
            expected = {exam_ref(k, by_exam[k]["pdf"]) for k in v["exam"]}
            require(set(v["exam_refs"]) == expected, f"exam_refs {uid}")
            v["evidence"] = "verified" if v["review"] == "verified" else "needs_review"
        elif not v["sources"]:
            v["evidence"] = "unlocated"
        elif all(loc.startswith("EX") for loc in v["sources"]):
            v["evidence"] = "exam_only"
        else:
            v["evidence"] = "topic_pointer"
        for loc in v["sources"]:
            if loc.startswith("EX2016 PDF "):
                key = "EX2016/" + loc.split("§")[1]
                require(key in v["exam"] and by_exam[key]["pdf"] == loc.split()[2], loc)
        if v["kind"] == "method":
            v["tasks"] = [t for t, d in index.items() if uid in d["relations"].get("solves_with", ())]
            require(v["tasks"] or v["exam"], uid)
    return index, questions


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="пересобрать представления Markdown")
    parser.add_argument("--export", type=Path, help="единый JSON вне репозитория")
    args = parser.parse_args()
    index, questions = assemble(*read())
    from .course_views import views
    for name, text in views(index, questions).items():
        target = ROOT / name
        if args.write:
            target.write_text(text, encoding="utf-8")
        else:
            require(target.read_text(encoding="utf-8") == text, f"Устарело представление {name}")
    if args.export:
        args.export.write_text(json.dumps(dict(sections=SECTIONS, vertices=list(index.values()),
                                               questions=questions), ensure_ascii=False, indent=2) + "\n",
                               encoding="utf-8")
    print(f"Вершин {len(index)}, требований {len(questions)}, "
          f"рёбер {sum(len(ts) for v in index.values() for ts in v['relations'].values())}")


if __name__ == "__main__":
    main()
