"""Регрессии математического пилота и его связи с реестром и экзаменом."""
import hashlib
import json
import re
import unittest
from collections import defaultdict
from graphlib import TopologicalSorter
from pathlib import Path
from urllib.parse import unquote

import yaml

from scripts.validate import EDGES, FOLDERS, inherited_paths, validate

ROOT = Path(__file__).resolve().parents[1]
VAULT = ROOT / "vault"


class Pilot(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.all_notes, cls.all_edges, cls.errors = validate(VAULT)
        cls.notes = {name: d for name, d in cls.all_notes.items()
                     if d["id"].startswith(("TFKP-DEMO-", "TFKP-PILOT-"))}
        # Точные равенства и историческая таблица относятся к подграфу пилота.
        cls.edges = defaultdict(lambda: defaultdict(set))
        for name in cls.notes:
            for field, targets in cls.all_edges[name].items():
                cls.edges[name][field] = targets.intersection(cls.notes)
        cls.n = {int(d["id"].split("-")[-1]): name for name, d in cls.notes.items()}

    def test_structure(self):
        self.assertEqual(self.errors, [])
        self.assertEqual(set(range(1, 60)), set(self.n))
        self.assertEqual(len(self.n), len(self.notes))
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
        self.assertEqual(targets(7, "uses_in_proof"), {self.n[23], self.n[17]})
        self.assertIn(self.n[18], targets(19, "uses_in_proof"))
        self.assertEqual(targets(1, "has_property"), {self.n[4], self.n[11], self.n[46], self.n[51]})
        for i in [2, 3]:
            self.assertFalse(targets(i, "has_property"))
        for name in self.all_notes:
            edges = self.all_edges[name]
            self.assertFalse(edges["uses_in_proof"] & edges["implies"], name)

    def test_domain_diamond(self):
        n = self.n
        self.assertEqual(self.edges[n[30]]["is_a"], {n[26], n[29]})
        self.assertEqual(inherited_paths(self.edges, n[30]), {
            n[28]: {(n[30], n[26])},
            n[31]: {(n[30], n[26], n[9]), (n[30], n[29], n[9])},
        })
        self.assertFalse(self.edges[n[30]]["has_property"])

    def test_typed_routes(self):
        for source, field, targets in [
            (34, "equivalent_to", {35}), (35, "equivalent_to", set()),
            (23, "generalizes", {20}), (23, "uses_in_proof", {20, 37}),
            (25, "uses_in_proof", {39, 23}), (47, "uses_in_proof", {49}),
            (41, "uses_in_proof", {22}), (38, "uses_in_proof", {37}),
            (42, "uses_result", {49, 20, 23}), (43, "solves_with", {42}),
            (48, "uses_result", {57, 45}), (44, "solves_with", {48}),
        ]:
            with self.subTest(source=source, field=field):
                self.assertEqual(self.edges[self.n[source]][field], {self.n[t] for t in targets})
        self.assertIn(self.n[28], self.edges[self.n[19]]["requires"])
        self.assertIn(self.n[58], self.edges[self.n[25]]["requires"])
        self.assertFalse(self.edges[self.n[28]]["necessary_for"])

    def assert_targets(self, source, field, expected):
        self.assertEqual(self.edges[self.n[source]][field], {self.n[t] for t in expected},
                         (source, field))

    def test_cauchy_variants(self):
        for i, requires, proof in [
            (19, {26, 28, 10, 46, 51}, {18, 14}),
            (49, {26, 29, 10, 46, 52}, {18, 14}),
            (47, {27, 29, 10, 46, 52}, {49}),
            (50, {26, 28, 10, 11}, set()),
        ]:
            self.assert_targets(i, "requires", requires)
            self.assert_targets(i, "uses_in_proof", proof)
            self.assert_targets(i, "concludes", {58} if i == 19 else set())
        self.assert_targets(20, "uses_in_proof", {47, 17, 49})
        self.assertEqual(self.notes[self.n[19]]["status"], "verified")
        self.assertEqual(self.notes[self.n[50]]["truth_status"], "unresolved")
        for locator, target in [("II · PDF 4 · 3", 50), ("II · PDF 4 · 4", 19),
                                ("I · PDF 1 · 23", 49), ("II · PDF 4 · 5", 47)]:
            found = {i for i in (19, 49, 47, 50)
                     if "EXK · " + locator in self.notes[self.n[i]]["exam_refs"]}
            self.assertEqual(found, {target})

    def test_continuity_and_roles(self):
        for i in [20, 22, 23, 24, 41, 42, 47, 49]:
            req = self.edges[self.n[i]]["requires"]
            self.assertIn(self.n[52], req)
            self.assertNotIn(self.n[4], req)
        for i in [17, 32, 36, 38]:
            self.assertIn(self.n[53], self.edges[self.n[i]]["requires"])
        for i, requires, concludes in [
            (37, {32, 54, 55}, {46}), (23, {46, 26, 29, 10, 52}, {56}),
            (39, {4, 26, 58}, {46, 34, 35}), (25, {4, 26, 58}, {46}),
            (40, {26, 4, 58, 32}, {34}), (57, {9, 33, 32}, {34, 35}),
        ]:
            self.assert_targets(i, "requires", requires)
            self.assert_targets(i, "concludes", concludes)
        self.assert_targets(46, "requires", {9, 11, 51})
        self.assertIn(self.n[59], self.edges[self.n[41]]["requires"])

    def test_logic_edges_keep_canonical_direction(self):
        expected = {
            "implies": {(11, 4)}, "necessary_for": {(12, 11), (13, 11)},
            "sufficient_for": {(6, 5)}, "equivalent_to": {(34, 35)},
        }
        ids = {name: i for i, name in self.n.items()}
        for field, pairs in expected.items():
            actual = {(i, ids[target]) for i, name in self.n.items()
                      for target in self.edges[name][field]}
            self.assertEqual(actual, pairs, field)

    def test_relations_style_only(self):
        config = json.loads((VAULT / ".obsidian/plugins/relations/data.json").read_text())
        types = {t["name"]: t for t in config["relationshipTypes"]}
        styles = {"implies": "solid", "equivalent_to": "double",
                  "necessary_for": "dashed", "sufficient_for": "dotted"}
        for name, style in styles.items():
            t = types[name]
            self.assertEqual(t["lineStyle"], style)
            self.assertEqual(t["color"], "#46cb46" if name == "implies" else "#46c846")
            self.assertEqual(t["group"], "Логика")
            self.assertIs(t["symmetric"], name == "equivalent_to")
            for flag in ("pair", "genealogy", "treeLayout", "declaresChild"):
                self.assertIs(t[flag], False)
        # Утверждённое оформление Relations с этапа 4.2.
        self.assertEqual(set(types), set(EDGES))
        self.assertEqual(len(config["relationshipTypes"]), 15)
        rings = config["ringColorRules"]
        self.assertEqual(config["ringColorProperty"], "kind")
        self.assertEqual({r["value"] for r in rings}, set(FOLDERS))
        self.assertEqual(len({r["color"] for r in rings}), 9)
        encoded = json.dumps(config, sort_keys=True).encode()
        self.assertEqual(hashlib.sha256(encoded).hexdigest(),
                         "6cb0e48c7330555e60db4ea41dc6954c41ad207390f014c8f73f777b4c3faf72")

    def test_provenance(self):
        for i in (13, 15, 16, 24):
            self.assertEqual(self.notes[self.n[i]]["status"], "verified")
        self.assertIs(self.notes[self.n[15]]["truth_status"], False)
        self.assertEqual(self.notes[self.n[50]]["status"], "needs_review")
        coverage = (ROOT / "reports/EXAM.md").read_text()
        self.assertRegex(coverage, r"II · PDF 4 · 3 \| 50 \| Пробел")
        for part, stop in [("4.1", 17), ("4.3", 11)]:
            numbered = set()
            for data in self.notes.values():
                for ref in data["exam_refs"]:
                    if ref.startswith(f"EX2016 · {part} · "):
                        ends = ref.split(" · ")[-1].split("–")
                        numbered.update(range(int(ends[0]), int(ends[-1]) + 1))
            self.assertEqual(numbered, set(range(1, stop + 1)))

    def test_proof_order(self):
        graph = {name: self.all_edges[name]["uses_in_proof"] for name in self.all_notes}
        self.assertEqual(len(list(TopologicalSorter(graph).static_order())), len(self.all_notes))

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
        derived = {(tuple(step["field"] for step in r["chain"]),
                    r["close_field"], r["rounds"]) for r in rules if not r["close_reversed"]}
        self.assertEqual(derived, {
            (("is_a", "is_a"), "ancestor_class", 2),
            (("is_a", "ancestor_class"), "ancestor_class", 2),
            (("is_a", "has_property"), "inherited_property", 2),
            (("ancestor_class", "has_property"), "inherited_property", 2),
        })
        bases = {p.stem: yaml.safe_load(p.read_text()) for p in VAULT.rglob("*.base")}
        self.assertEqual(len(bases), 5)
        self.assertIn("truth_status == true", bases["Утверждения"]["filters"]["and"])
