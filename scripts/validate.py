"""Статическая проверка математических заметок v1.1 без запуска Obsidian."""
import argparse
import re
from collections import defaultdict
from graphlib import CycleError, TopologicalSorter
from pathlib import Path

import yaml


FOLDERS = {
    "object": "01 — Объекты", "property": "02 — Свойства",
    "statement": "03 — Утверждения", "formula": "04 — Формулы",
    "method": "05 — Методы", "example": "06 — Примеры и контрпримеры",
    "counterexample": "06 — Примеры и контрпримеры", "task": "07 — Задачи",
    "external": "08 — Внешние результаты",
}
AUX = {"00 — Навигация", "90 — Источники", "99 — Система"}
LOGICAL = {"statement", "property"}
EDGES = {
    "is_a": ({"object"}, {"object"}),
    "has_property": ({"object"}, {"property"}),
    "requires": (LOGICAL | {"method", "object"}, {"object", "property"}),
    "applies_to": ({"statement", "method"}, {"object"}),
    "concludes": ({"statement"}, LOGICAL),
    "uses_in_proof": ({"statement"}, {"statement", "external"}),
    "implies": (LOGICAL, LOGICAL),
    "equivalent_to": (LOGICAL, LOGICAL),
    "necessary_for": (LOGICAL, LOGICAL),
    "sufficient_for": (LOGICAL, LOGICAL),
    "generalizes": ({"statement", "formula"}, {"statement", "formula"}),
    "example_of": ({"example"}, LOGICAL | {"object"}),
    "counterexample_to": ({"counterexample"}, {"statement"}),
    "uses_result": ({"method"}, {"statement", "formula"}),
    "solves_with": ({"task"}, {"method", "statement", "formula"}),
}
REQUIRED = {"id", "kind", "topics", "status", "source_refs", "exam_refs"}
SUBTYPES = "theorem lemma criterion principle corollary proposition".split()
WIKI = re.compile(r"\[\[([^\[\]\n]+)\]\]")
SOURCE = re.compile(r"(ST|MIN|EX2016|EXK) · PDF [1-9]\d*(?:–[1-9]\d*)? · .+")
EXAM = re.compile(r"(EX2016 · \d+\.\d+|EXK · II?) · PDF [1-9]\d*(?:–[1-9]\d*)? · \d\S*")


class Loader(yaml.SafeLoader):
    def construct_mapping(self, node, deep=False):
        seen = set()
        for key, value in node.value:
            if not isinstance(key, yaml.ScalarNode) or key.value in seen:
                raise yaml.YAMLError("повтор или сложный ключ YAML")
            seen.add(key.value)
            if key.value in EDGES and isinstance(value, yaml.SequenceNode):
                for item in value.value:
                    if not isinstance(item, yaml.ScalarNode) or item.style not in ('"', "'"):
                        raise yaml.YAMLError(f"{key.value} требует ссылок в кавычках")
        return super().construct_mapping(node, deep)


def read_note(text):
    """Проверить поля до построения графа, включая тип каждого элемента списка."""
    if not text.startswith("---\n"):
        raise ValueError("нет YAML")
    header, sep, body = text[4:].partition("\n---\n")
    if not sep or not body.strip():
        raise ValueError("нет конца YAML или текста")
    data = yaml.load(header, Loader=Loader)
    if not isinstance(data, dict) or not REQUIRED <= data.keys():
        raise ValueError("нет обязательных полей")
    extra = data.keys() - REQUIRED - {"aliases", "statement_kind", "truth_status"} - EDGES.keys()
    if extra:
        raise ValueError(f"неизвестные или вычисляемые поля {extra}")
    for field in ("id", "kind", "status"):
        if not isinstance(data[field], str):
            raise ValueError(field)
    if not re.fullmatch(r"TFKP-[A-Z0-9]+-\d{4,}", data["id"]):
        raise ValueError("формат ID")
    if data["kind"] not in FOLDERS or data["status"] not in ("draft", "verified", "needs_review"):
        raise ValueError("kind или status")
    if data["kind"] == "statement":
        if data.get("statement_kind") not in SUBTYPES:
            raise ValueError("statement_kind")
        truth = data.get("truth_status")
        if type(truth) is not bool and truth != "unresolved":
            raise ValueError("truth_status")
        if truth == "unresolved" and data["status"] == "verified":
            raise ValueError("неустановленная истинность")
    elif {"statement_kind", "truth_status"} & data.keys():
        raise ValueError("поля утверждения у другого типа")
    for field in ({"aliases", "topics", "source_refs", "exam_refs"} | EDGES.keys()) & data.keys():
        values = data[field]
        if not isinstance(values, list) or not all(isinstance(s, str) and s.strip() for s in values):
            raise ValueError(f"{field} требует списка строк")
        if len(set(values)) != len(values):
            raise ValueError(f"повтор в {field}")
    if any("[[" in v or "]]" in v for field in ("aliases", "topics", "source_refs", "exam_refs")
           for v in data.get(field, [])):
        raise ValueError("ссылка вне поля отношения в YAML")
    if not data["topics"]:
        raise ValueError("нет темы")
    if not data["source_refs"] and data["status"] == "verified":
        raise ValueError("без источника нельзя поставить verified")
    for field, regex in (("source_refs", SOURCE), ("exam_refs", EXAM)):
        if not all(regex.fullmatch(ref) for ref in data[field]):
            raise ValueError(f"локатор {field}")
    if data["status"] == "verified" and not any(
        ref.startswith(("ST ·", "MIN ·")) for ref in data["source_refs"]
    ) and data["kind"] == "statement":
        raise ValueError("экзаменационный вопрос не подтверждает теорему")
    return data, body


def inherited_paths(edges, start):
    """Сгруппировать свойства по цели, сохраняя цепочки до класса-источника.

    Использовать для выборочной диагностики после проверки графа.
    Не материализует рёбра в edges или в заметках.
    """
    result = defaultdict(set)
    stack = [(start,)]
    while stack:
        path = stack.pop()
        node = edges.get(path[-1], {})
        if len(path) > 1:
            for prop in node.get("has_property", ()):
                result[prop].add(path)
        for parent in node.get("is_a", ()):
            if parent in path:
                raise ValueError("цикл is_a")
            stack.append((*path, parent))
    return dict(result)


def check_inheritance(notes, edges, errors):
    parents = {name: edges[name]["is_a"] for name in notes}
    try:
        order = list(TopologicalSorter(parents).static_order())
    except CycleError as exc:
        errors.append(f"цикл is_a {exc.args[1]}")
        return
    ancestors = {}
    for name in order:
        indirect = set().union(*(ancestors[p] for p in parents[name]))
        ancestors[name] = parents[name] | indirect
        for dup in parents[name] & indirect:
            errors.append(f"{name} — записан дальний предок {dup}")
        for ancestor in ancestors[name]:
            for prop in edges[name]["has_property"] & edges[ancestor]["has_property"]:
                errors.append(f"{name} — скопировано свойство {prop} от {ancestor}")


def validate(root):
    errors, notes, ids, names = [], {}, set(), set()
    edges = defaultdict(lambda: defaultdict(set))
    files = sorted(p for p in root.rglob("*.md") if not any(
        part.startswith(".") for part in p.relative_to(root).parts))
    targets = {p.stem for p in files} | {p.stem for p in root.rglob("*.base")}
    targets.update(p.name for p in root.rglob("*.svg"))
    for path in files:
        name, folder = path.stem, path.relative_to(root).parts[0]
        if name.casefold() in names:
            errors.append(f"{path} — неоднозначное имя")
        names.add(name.casefold())
        text = path.read_text(encoding="utf-8")
        if folder in AUX or path == root / "README.md":
            body = text
        else:
            try:
                data, body = read_note(text)
            except (ValueError, yaml.YAMLError) as exc:
                errors.append(f"{path} — {exc}")
                continue
            if folder != FOLDERS[data["kind"]]:
                errors.append(f"{name} — неверная папка")
            if data["id"] in ids:
                errors.append(f"{name} — повтор ID")
            ids.add(data["id"])
            notes[name] = data
        links = WIKI.findall(body)
        if body.count("[[") != len(links) or body.count("]]") != len(links):
            errors.append(f"{name} — незакрытая ссылка")
        for link in links:
            target = link.split("|")[0].split("#")[0].removesuffix(".base")
            if target not in targets:
                errors.append(f"{name} — нет ссылки на файл {target}")
    if not notes:
        errors.append("нет математических заметок")
    for name, data in notes.items():
        for field, (sources, destinations) in EDGES.items():
            for value in data.get(field, []):
                match = WIKI.fullmatch(value)
                if not match or match[1] not in notes:
                    errors.append(f"{name} — неверная цель {field} {value}")
                    continue
                target = match[1]
                other = notes[target]
                label = f"{name} — {field} → {target}"
                if name == target or data["kind"] not in sources or other["kind"] not in destinations:
                    errors.append(f"тип или направление {label}")
                    continue
                if field == "equivalent_to" and data["id"] >= other["id"]:
                    errors.append(f"порядок ID {label}")
                if field == "counterexample_to":
                    if other.get("truth_status") is not False:
                        errors.append(f"цель должна быть ложной {label}")
                elif other.get("truth_status", True) is not True:
                    errors.append(f"неподтверждённая цель {label}")
                if data.get("truth_status", True) is not True and field != "requires":
                    errors.append(f"вывод из спорного утверждения {label}")
                edges[name][field].add(target)
    check_inheritance(notes, edges, errors)
    return notes, edges, errors


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("vault", type=Path, nargs="?", default=Path(__file__).resolve().parents[1] / "vault")
    notes, edges, errors = validate(parser.parse_args().vault)
    for problem in errors:
        print(problem)
    count = sum(len(v) for fields in edges.values() for v in fields.values())
    print(f"Заметок {len(notes)}, прямых рёбер {count}, ошибок {len(errors)}")
    raise SystemExit(int(bool(errors)))
