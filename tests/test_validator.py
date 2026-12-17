"""Проверки схемы v1.1 на временных файлах без зависимости от пилота."""
import tempfile
import unittest
from pathlib import Path

from scripts.validate import FOLDERS, inherited_paths, validate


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
        _, edges, errors = validate(self.root)
        self.assertEqual(errors, [])
        self.assertEqual(inherited_paths(edges, "А"), {
            "Г": {("А", "Б", "В"), ("А", "Д", "В")}
        })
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


    def test_nontransitive_fields(self):
        self.note("В", 3, extra='requires: ["[[Г]]"]')
        _, edges, errors = validate(self.root)
        self.assertEqual(errors, [])
        self.assertEqual(inherited_paths(edges, "А"), {})

    def test_method_and_task_directions(self):
        self.note("Д", 5, "formula")
        self.note("Е", 6, "method", 'uses_result: ["[[Д]]"]')
        self.note("Ж", 7, "task", 'solves_with: ["[[Е]]"]')
        self.assertEqual(validate(self.root)[2], [])
        self.note("Е", 6, "method", 'solves_with: ["[[Ж]]"]')
        self.rejects("направление")
        self.note("Е", 6, "method", 'uses_result: ["[[Ж]]"]')
        self.rejects("направление")

    def test_true_statement_cannot_use_false(self):
        self.note("Д", 5, "statement", "statement_kind: proposition\ntruth_status: false")
        self.note("Е", 6, "statement",
                  'statement_kind: theorem\ntruth_status: true\nuses_in_proof: ["[[Д]]"]')
        self.rejects("неподтверждённая цель")
