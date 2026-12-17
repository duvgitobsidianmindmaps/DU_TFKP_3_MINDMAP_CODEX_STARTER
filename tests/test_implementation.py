"""Реализованные заметки и переход от плана к проверенному ответу."""
import hashlib
import re
import unittest
from copy import deepcopy
from unittest.mock import patch
from xml.etree import ElementTree

import yaml

from scripts.course import ROOT, FOLDERS, assemble, number, read, rows, validate_nodes
from scripts.validate import read_note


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
                                  ("EX2016/1.3.4", "coverage", "reviewed")]:
            qs = deepcopy(self.exam)
            next(q for q in qs if q["id"] == key)[field] = value
            with self.subTest(key=key), self.assertRaises(ValueError):
                assemble(deepcopy(list(self.index.values())), qs)
        qs = deepcopy(self.exam)
        qs[0].update(coverage="partial", issue="Не разобран один из случаев")
        _, exam = assemble(deepcopy(list(self.index.values())), qs)
        self.assertEqual(exam[0]["coverage"], "partial")
        self.assertFalse(exam[0]["pending"])

    def test_cross_stage_links(self):
        # Проверяем допустимость связи с пилотом на копии. Файлы пилота неизменны.
        vs = deepcopy(self.index)
        vs[self.by_num[1]]["relations"]["is_a"] = [self.by_num[128]]
        validate_nodes(vs.values())
        vs[self.by_num[128]]["relations"]["requires"] = [self.by_num[121]]
        with self.assertRaises(ValueError):
            validate_nodes(vs.values())

    def test_section_01a_routes(self):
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
            self.assertEqual({number(t) for t in v["relations"].get(field, [])}, expected)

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
