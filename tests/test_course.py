"""Регрессии проекта реестра на принятой базе 45a494a."""
import hashlib
import re
import unittest
from collections import Counter
from copy import deepcopy

from scripts.course import (ROOT, EDGES, FOLDERS, SECTIONS, assemble, census, number,
                            read, validate, validate_nodes)
from scripts.course_views import schedule, views


class Registry(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.vertices, cls.questions = read()
        cls.index, cls.exam = assemble(cls.vertices, cls.questions)
        cls.by_num = {number(x): x for x in cls.index}
        cls.files = views(cls.index, cls.exam)

    def test_accepted_paths_and_contents(self):
        h = hashlib.sha256()
        files = sorted(path for folder in set(FOLDERS.values())
                       for path in (ROOT / "vault" / folder).rglob("*.md"))
        files = [p for p in files if re.search(r"^id: TFKP-(?:DEMO|PILOT)-", p.read_text(), re.M)]
        self.assertEqual(len(files), 59)
        for path in files:
            h.update(path.relative_to(ROOT).as_posix().encode() + b"\0" + path.read_bytes())
        self.assertEqual(h.hexdigest(), "26e385364a9bbde4d9596b813b4b11bdbf755dc822c0d9e3b3749f1663970a1c")
        old = [v for v in self.vertices if v["implementation"] == "pilot"]
        self.assertEqual(sum(len(t) for v in old for t in v["relations"].values()), 178)

    def test_registry_scope(self):
        self.assertEqual(set(v["kind"] for v in self.vertices), set(FOLDERS))
        self.assertEqual(set(f for v in self.vertices for f in v["relations"]), set(EDGES))
        self.assertEqual({v["section"] for v in self.vertices if v["kind"] == "method"}, set(SECTIONS))
        self.assertEqual({v["section"] for v in self.vertices if v["kind"] == "task"}, set(SECTIONS))
        self.assertEqual({v["section"] for v in self.vertices if not v["exam"]}, set(SECTIONS))
        self.assertTrue(all(v["review"] == "needs_review" for v in self.vertices
                            if v["implementation"] == "planned"))

    def test_bad_identifiers_and_aliases(self):
        for key, value in [("id", self.by_num[1]), ("aliases", ["ЦЕЛАЯ  функция"]),
                           ("kind", "concept"), ("title", "  ")]:
            vs = deepcopy(self.vertices)
            vs[-1][key] = value
            with self.subTest(key=key), self.assertRaises(ValueError):
                validate_nodes(vs)

    def test_invalid_edges(self):
        for n, field, targets in [
            (411, "uses_in_proof", [50]), (419, "uses_in_proof", [419]),
            (419, "uses_in_proof", [425]), (411, "uses_in_proof", [452]),
            (414, "is_a", [403, 403]), (414, "parent_of", [403]),
            (414, "requires", [9999]), (403, "is_a", [414]),
            (542, "has_property", [4]), (542, "is_a", [2, 1]),
            (425, "implies", [46]), (146, "counterexample_to", [411]),
            (151, "equivalent_to", [131]), (411, "uses_in_proof", [419]),
        ]:
            vs = deepcopy(self.index)
            vs[self.by_num[n]]["relations"][field] = [self.by_num.get(x, "bad") for x in targets]
            with self.subTest(n=n, field=field, targets=targets), self.assertRaises(ValueError):
                validate_nodes(vs.values())

    def test_audit_questions(self):
        self.assertEqual(Counter(k.split("/")[0] for k, _ in census()), {"EX2016": 296, "EXK": 160})
        expected = {x: [] for x in self.index}
        for q in self.exam:
            for x in q["vertices"] + q.get("extensions", []):
                expected[x].append(q["id"])
            self.assertEqual(set(q["sections"]), {self.index[x]["section"] for x in q["vertices"]})
        for x, v in self.index.items():
            self.assertEqual(v["exam"], expected[x])
        qs = {q["id"]: q for q in self.exam}
        for key, n in [("EXK/II.4.3", 50), ("EXK/II.5.8", 419),
                       ("EX2016/7.2.2", 604), ("EX2016/3.2.4", 217)]:
            self.assertEqual(qs[key]["coverage"], "gap")
            self.assertIn(self.by_num[n], qs[key]["vertices"])
        self.assertNotIn(self.by_num[411], qs["EXK/II.5.8"]["vertices"])
        self.assertIn(self.by_num[411], qs["EX2016/5.3.4"]["vertices"])

    def test_pilot_references_by_content(self):
        notes, _, _ = validate(ROOT / "vault")
        for note in notes.values():
            for ref in note["exam_refs"]:
                book, group, pdf, tail = ref.split(" · ")
                if book == "EXK":
                    group += "." + pdf.split()[1]
                    if group == "I.1" and note["id"].startswith(("TFKP-PILOT-", "TFKP-DEMO-")):
                        tail = {"38": "40", "39": "41"}.get(tail, tail)
                tail = tail.removeprefix(group + ".")
                lo, _, hi = tail.partition("–")
                if hi:
                    suffixes = range(int(lo), int(hi) + 1)
                else:
                    suffixes = [re.sub("[^0-9].*", "", lo) if group == "3.2" else lo]
                for suffix in suffixes:
                    self.assertIn(f"{book}/{group}.{suffix}", self.index[note["id"]]["exam"], ref)

    def test_question_mutations(self):
        with self.assertRaises(ValueError):
            assemble(self.vertices, self.exam[:-1])
        for key, value in [("coverage", "pilot"), ("vertices", []), ("pdf", "99"),
                           ("id", self.exam[1]["id"]), ("vertices", ["no-id"])]:
            questions = deepcopy(self.exam)
            questions[0][key] = value
            with self.subTest(key=key), self.assertRaises(ValueError):
                assemble(self.vertices, questions)

    def test_publications_and_links(self):
        anchors = {k: {line[4:].lower().replace(" ", "-") for line in text.splitlines()
                       if line.startswith("### ")} for k, text in self.files.items()}
        for name, content in self.files.items():
            self.assertEqual(content, (ROOT / name).read_text(encoding="utf-8"), name)
            for target, anchor in re.findall(r"\]\(([^)#]+\.md)#([^)]*)\)", content):
                path = ((ROOT / name).parent / target).resolve().relative_to(ROOT).as_posix()
                if path in self.files:
                    self.assertIn(anchor, anchors[path], (name, path, anchor))

    def test_stage_partition(self):
        _, groups, _ = schedule(self.index)
        ids = [x for step in groups.values() for x in step]
        self.assertCountEqual(ids, [v["id"] for v in self.vertices if v["implementation"] == "planned"])
