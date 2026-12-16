"""Регрессии на малых копиях и проверка соответствия пилота реестру."""
import json
import re
import tempfile
import unittest
from collections import defaultdict
from graphlib import TopologicalSorter
from pathlib import Path
from urllib.parse import unquote

import yaml

from scripts.validate import EDGES, FOLDERS, validate

ROOT = Path(__file__).resolve().parents[1]
VAULT = ROOT / "vault"


class RejectInvalid(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        for folder in set(FOLDERS.values()):
            (self.root / folder).mkdir()
        self.note("А", 1, extra='is_a: ["[[Б]]"]')
        self.note("Б", 2, extra='is_a: ["[[В]]"]')
        self.note("В", 3, extra='has_property: ["[[Г]]"]')
        self.note("Г", 4, "property")
        self.assertEqual(validate(self.root)[2], [])

    def note(self, name, number, kind="object", extra="", body="Текст"):
        path = self.root / FOLDERS[kind] / (name + ".md")
        path.write_text(f"""---
id: TFKP-TEST-{number:04}
kind: {kind}
topics: [Тема]
status: draft
source_refs: [ST · PDF 34 · §4]
exam_refs: []
{extra}
---
{body}
""", encoding="utf-8")

    def rejects(self, error):
        self.assertIn(error, "\n".join(validate(self.root)[2]))

    def test_bad_metadata(self):
        for field, error in [
            ("id: TFKP-TEST-1000", "повтор"),
            ("is_a: [[Б]]", "кавычках"),
            ("is_a: '[[Б]]'", "списка"),
            ("has_subclass: []", "вычисляемые"),
            ("inherited_property: []", "вычисляемые"),
            ("ancestor_class: []", "вычисляемые"),
            ("inherited_candidate: []", "вычисляемые"),
            ("related: []", "неизвестные"),
            ("is_a: ['[[Б]]', '[[Б]]']", "повтор в"),
            ("is_a: ['[[Нет]]']", "неверная цель"),
            ("uses_in_proof: ['[[Б]]']", "направление"),
            ("is_a: ['[[Г]]']", "направление"),
        ]:
            with self.subTest(field=field):
                self.note("А", 1, extra=field)
                self.rejects(error)

    def test_duplicate_id(self):
        self.note("А", 2)
        self.rejects("повтор ID")

    def test_text_link(self):
        self.note("А", 1, body="[[Нет|переход]]")
        self.rejects("нет ссылки")

    def test_cycle(self):
        self.note("В", 3, extra='is_a: ["[[А]]"]')
        self.rejects("цикл")

    def test_materialized_parent(self):
        self.note("А", 1, extra='is_a: ["[[Б]]", "[[В]]"]')
        self.rejects("дальний предок")

    def test_materialized_property_and_diamond(self):
        self.note("Д", 5, extra='is_a: ["[[В]]"]')
        extra = 'is_a: ["[[Б]]", "[[Д]]"]'
        self.note("А", 1, extra=extra)
        self.assertEqual(validate(self.root)[2], [])
        self.note("А", 1, extra=extra + '\nhas_property: ["[[Г]]"]')
        self.rejects("скопировано свойство")

    def test_equivalence_order(self):
        self.note("Д", 5, "property", 'equivalent_to: ["[[Г]]"]')
        self.rejects("порядок ID")

    def test_counterexample_target(self):
        self.note("Д", 5, "statement", "statement_kind: theorem\ntruth_status: true")
        self.note("Е", 6, "counterexample", 'counterexample_to: ["[[Д]]"]')
        self.rejects("цель должна быть ложной")

    def test_source_and_exam(self):
        path = self.root / FOLDERS["object"] / "А.md"
        text = path.read_text()
        for bad, error in [
            (text.replace("PDF 34", "PDF XX"), "локатор source_refs"),
            (text.replace("exam_refs: []", "exam_refs: [EXK]"), "локатор exam_refs"),
            (text.replace("draft", "verified").replace("[ST · PDF 34 · §4]", "[]"), "без источника"),
        ]:
            path.write_text(bad)
            self.rejects(error)


class Pilot(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.notes, cls.edges, cls.errors = validate(VAULT)
        cls.n = {int(d["id"].split("-")[-1]): name for name, d in cls.notes.items()}

    def test_structure(self):
        self.assertEqual(self.errors, [])
        self.assertEqual(len(self.notes), 25)
        self.assertEqual(set(self.n), set(range(1, 26)))
        for i, name in self.n.items():
            data = self.notes[name]
            self.assertTrue(data["source_refs"])
            self.assertEqual(data["id"], f"TFKP-{'DEMO' if i <= 8 else 'PILOT'}-{i:04}")
            path = VAULT / FOLDERS[data["kind"]] / (name + ".md")
            text = path.read_text().split("\n---\n", 1)[1]
            for ref in data["source_refs"] + data["exam_refs"]:
                self.assertIn(ref, text)
            self.assertEqual(text.count("$$") % 2, 0)
            self.assertEqual(text.count("$") % 2, 0)
            self.assertEqual(text.count("{"), text.count("}"))
            if data["kind"] == "object":
                blocks = re.findall(r"```breadcrumbs\n(.*?)> ```", text, re.S)
                fields = [yaml.safe_load(b.replace("> ", ""))["fields"] for b in blocks]
                self.assertEqual(fields, [["ancestor_class"], ["inherited_property"]])

    def test_semantics(self):
        def targets(i, field):
            return self.edges[self.n[i]][field]
        for i in [12, 13]:
            self.assertEqual(targets(i, "necessary_for"), {self.n[11]})
            for f in ("sufficient_for", "implies", "equivalent_to"):
                self.assertFalse(targets(i, f))
        self.assertEqual(targets(14, "requires"), {self.n[12], self.n[13]})
        self.assertEqual(targets(16, "counterexample_to"), {self.n[15]})
        self.assertEqual(targets(7, "requires"), {self.n[2], self.n[5]})
        self.assertEqual(targets(7, "concludes"), {self.n[6]})
        self.assertEqual(targets(7, "uses_in_proof"), {self.n[23], self.n[24]})
        self.assertIn(self.n[18], targets(19, "uses_in_proof"))
        self.assertEqual(targets(1, "has_property"), {self.n[4], self.n[11]})
        for i in [2, 3]:
            self.assertFalse(targets(i, "has_property"))
        for i in self.n:
            self.assertFalse(targets(i, "uses_in_proof") & targets(i, "implies"))

    def test_proof_order(self):
        graph = {name: self.edges[name]["uses_in_proof"] for name in self.notes}
        self.assertEqual(len(list(TopologicalSorter(graph).static_order())), 25)

    def test_registry(self):
        rows = (ROOT / "registry/README.md").read_text().splitlines()
        entries = [r.split(" | ") for r in rows if r.startswith("| TFKP-")]
        self.assertEqual({row[0][2:] for row in entries}, {d["id"] for d in self.notes.values()})
        self.assertEqual(len(entries), len(self.notes))
        for row in entries:
            i = int(row[0][-4:])
            name = self.n[i]
            data = self.notes[name]
            self.assertEqual(row[0], "| " + data["id"])
            self.assertEqual(row[2:5], [data.get("statement_kind", data["kind"]),
                                       str(data.get("truth_status", "—")).lower(), data["status"]])
            link = unquote(row[1].split("](")[1][:-1])
            self.assertEqual((ROOT / "registry" / link).resolve(),
                             VAULT / FOLDERS[data["kind"]] / (name + ".md"))
            direct = {}
            if row[5] != "— |":
                for edge in row[5][:-2].split("<br>"):
                    field, numbers = edge.split(" → ")
                    direct[field] = {self.n[int(k)] for k in numbers.split(", ")}
            self.assertEqual(direct, {k: v for k, v in self.edges[name].items() if v})

    def test_exam_map(self):
        lookup = defaultdict(set)
        for row in (ROOT / "reports/EXAM.md").read_text().splitlines():
            if not row.startswith("| ") or row.startswith("| Тема "):
                continue
            _, ex, exk, numbers, result = row.split(" | ")
            if numbers == "—":
                self.assertIn("Вне пилота", result)
                continue
            for number in numbers.split(", "):
                for source, cell in [("EX2016", ex), ("EXK", exk)]:
                    if cell != "—":
                        lookup[int(number)].update(source + " · " + loc for loc in cell.split("<br>"))
        for i, name in self.n.items():
            self.assertEqual(lookup[i], set(self.notes[name]["exam_refs"]), name)

    def test_saved_settings(self):
        plugins = VAULT / ".obsidian/plugins"
        rel = json.loads((plugins / "relations/data.json").read_text())["relationshipTypes"]
        self.assertEqual({r["name"] for r in rel}, set(EDGES))
        self.assertEqual([r["name"] for r in rel if r["symmetric"]], ["equivalent_to"])
        bc = json.loads((plugins / "breadcrumbs/data.json").read_text())
        rules = bc["implied_relations"]["transitive"]
        self.assertEqual(len(rules), 19)
        self.assertNotIn("inherited_candidate", json.dumps(rules))
        bases = {p.stem: yaml.safe_load(p.read_text()) for p in VAULT.rglob("*.base")}
        self.assertEqual(len(bases), 5)
        self.assertIn("truth_status == true", bases["Утверждения"]["filters"]["and"])
