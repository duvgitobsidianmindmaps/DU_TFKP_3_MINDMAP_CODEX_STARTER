"""Реализованные заметки и переход от плана к проверенному ответу."""
import hashlib
import json
import re
import unittest
from copy import deepcopy
from unittest.mock import patch
from xml.etree import ElementTree

import yaml

from scripts.course import ROOT, FOLDERS, assemble, number, read, rows, validate_nodes
from scripts.validate import inherited_paths, read_note, validate


class Implementation(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.index, cls.exam = assemble(*read())
        cls.by_num = {number(uid): uid for uid in cls.index}

    def test_approved_registry_ids_and_types(self):
        # Срез PR №4 независимо от порядка записей и разбиения по файлам.
        manifest = "".join(f"{uid} {v['kind']}\n" for uid, v in sorted(self.index.items()))
        self.assertEqual(hashlib.sha256(manifest.encode()).hexdigest(),
                         "71beda5068f1ef2ff2e34ed748b91a3c8ec646324e2e337dac98174f24f2f44f")

    def test_all_implemented_notes(self):
        for uid, v in self.index.items():
            if v["implementation"] == "planned":
                continue
            with self.subTest(uid=uid):
                folder = ROOT / "vault" / FOLDERS[v["kind"]]
                data, text = read_note((folder / (v["title"] + ".md")).read_text())
                self.assertEqual(data["id"], uid)
                for ref in v["sources"] + v["exam_refs"]:
                    self.assertIn(ref, text)
                self.assertEqual(text.count("$$") % 2, 0)
                self.assertEqual(text.count("$") % 2, 0)
                self.assertEqual(text.count("{"), text.count("}"))
                if v["kind"] == "object":
                    trees = re.findall(r"```breadcrumbs\n(.*?)> ```", text, re.S)
                    fields = [yaml.safe_load(t.replace("> ", ""))["fields"] for t in trees]
                    self.assertEqual(fields, [["ancestor_class"], ["inherited_property"]])

    def test_registry_and_vault_must_match(self):
        actual = rows("implemented")
        for changed in (actual[:-1], actual + [actual[0]]):
            with patch("scripts.course.rows", lambda k: changed if k == "implemented" else rows(k)):
                with self.assertRaisesRegex(ValueError, "Набор ID"):
                    read()

    def test_two_sides_of_coverage(self):
        for refs in ([], ["EX2016 · 1.1 · PDF 4 · 1"]):
            vs = deepcopy(self.index)
            vs[self.by_num[101]]["exam_refs"] = refs
            with self.assertRaisesRegex(ValueError, "exam_refs"):
                assemble(list(vs.values()), deepcopy(self.exam))

    def test_file_alone_does_not_close_a_question(self):
        for key, field, value in [("EX2016/1.1.1", "detail", ""),
                                  ("EX2016/1.2.1", "vertices", [self.by_num[134]]),
                                  ("EX2016/1.3.4", "detail", "")]:
            qs = deepcopy(self.exam)
            next(q for q in qs if q["id"] == key)[field] = value
            with self.subTest(key=key), self.assertRaises(ValueError):
                assemble(deepcopy(list(self.index.values())), qs)
        # В 01b доказательство 1.3.4 появилось. Воспроизвести прежний пробел
        # на копии и проверить именно этот вопрос, независимо от порядка опор.
        vs = deepcopy(self.index)
        vs[self.by_num[117]]["review"] = "needs_review"
        qs = deepcopy(self.exam)
        for q in qs:
            if self.by_num[117] in q["vertices"]:
                q.update(coverage="partial", issue="Переход к пределу не проверен")
        target = next(q for q in qs if q["id"] == "EX2016/1.3.4")
        target.update(coverage="reviewed", issue="")
        with self.assertRaisesRegex(ValueError, r"EX2016/1\.3\.4"):
            assemble(list(vs.values()), qs)
        qs = deepcopy(self.exam)
        qs[0].update(coverage="partial", issue="Не разобран один из случаев")
        _, exam = assemble(deepcopy(list(self.index.values())), qs)
        self.assertEqual(exam[0]["coverage"], "partial")
        self.assertFalse(exam[0]["pending"])

    def test_cross_stage_links(self):
        for n, field, targets in [
            (1, "is_a", {128}), (2, "requires", {102}),
            (4, "requires", {103, 128}), (5, "requires", {102, 103, 128}),
            (6, "requires", {102, 128}), (9, "requires", {102}),
            (11, "requires", {128}), (17, "uses_in_proof", {110}),
            (29, "requires", {103}), (30, "requires", {103}),
            (127, "requires", {101, 102}),
        ]:
            with self.subTest(n=n, field=field):
                actual = self.index[self.by_num[n]]["relations"].get(field, [])
                self.assertLessEqual(targets, {number(t) for t in actual})
        vs = deepcopy(self.index)
        planned = next(uid for uid, v in vs.items() if v["implementation"] == "planned"
                       and v["kind"] == "object")
        vs[self.by_num[128]]["relations"]["requires"] = [planned]
        with self.assertRaises(ValueError):
            validate_nodes(vs.values())

    def test_single_value_inheritance(self):
        notes, edges, errors = validate(ROOT / "vault")
        self.assertFalse(errors)
        names = {number(d["id"]): name for name, d in notes.items()}
        for chain in [(1, 128), (2, 1, 128), (3, 2, 1, 128)]:
            start = names[chain[0]]
            path = tuple(names[i] for i in chain)
            self.assertIn(path, inherited_paths(edges, start)[names[130]])
            self.assertNotIn(names[130], edges[start]["has_property"])
            self.assertNotIn(names[127], edges[start]["is_a"])
        self.assertNotIn(names[130], inherited_paths(edges, names[129]))

    def test_binomial_roots_plan(self):
        by_id = {q["id"]: q for q in self.exam}
        vieta = self.by_num[150]
        self.assertEqual(self.index[vieta]["kind"], "external")
        self.assertIn(vieta, by_id["EX2016/7.4.4"]["vertices"])
        method = self.index[self.by_num[149]]["relations"]
        self.assertIn(self.by_num[114], method["requires"])
        self.assertLessEqual({112, 138, 163}, {number(t) for t in method["uses_result"]})
        for i, task in enumerate((1113, 1114), 1):
            q = by_id[f"EX2016/2.4.{i}"]
            self.assertLessEqual({task, 149, 112, 163}, {number(t) for t in q["vertices"]})
            self.assertNotIn(vieta, q["pending"])
            # Обход зависимостей для подготовки ответа, без логического вывода.
            todo, seen = list(q["vertices"]), set()
            while todo:
                uid = todo.pop()
                if uid in seen:
                    continue
                seen.add(uid)
                for targets in self.index[uid]["relations"].values():
                    todo.extend(targets)
            self.assertNotIn(vieta, seen)
            self.assertLessEqual({112, 114, 138}, {number(t) for t in seen})

    def test_section_01a_routes(self):
        fixture = ROOT / "tests/fixtures/accepted-2a09cd4.jsonl"
        block = {json.loads(line)["id"] for line in fixture.read_text().splitlines()}
        for n, field, expected in [
            (114, "is_a", {101}), (114, "requires", set()),
            (128, "is_a", {127}), (128, "has_property", {130}),
            (129, "is_a", {127}), (129, "has_property", set()),
            (160, "requires", {128}), (161, "requires", {128}),
            (110, "applies_to", {101}), (147, "example_of", {129}),
            (1105, "solves_with", {134, 108}), (1106, "solves_with", {136, 110, 112}),
        ]:
            v = self.index[self.by_num[n]]
            self.assertEqual(v["implementation"], "implemented")
            # Точные сравнения внутри исходного блока допускают выход к следующим этапам.
            actual = {number(t) for t in v["relations"].get(field, []) if t in block}
            self.assertEqual(actual, expected)

    def test_construction_figures(self):
        for n, count in [(1106, 5), (1110, 1)]:
            v = self.index[self.by_num[n]]
            path = ROOT / "vault" / FOLDERS["task"] / (v["title"] + ".md")
            figures = re.findall(r"!\[\[([^\]]+\.svg)\]\]", path.read_text())
            self.assertEqual(len(set(figures)), count)
            for name in figures:
                file, = (ROOT / "vault").rglob(name)
                root = ElementTree.parse(file).getroot()
                self.assertEqual(root.tag, "{http://www.w3.org/2000/svg}svg")
                self.assertIsNone(root.find(".//{*}script"))
