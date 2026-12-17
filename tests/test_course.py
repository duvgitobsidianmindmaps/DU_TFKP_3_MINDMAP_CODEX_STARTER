"""Регрессии проекта реестра на принятой базе 45a494a."""
import hashlib
import json
import re
import unittest
from collections import Counter
from copy import deepcopy

from scripts.course import (ROOT, EDGES, FOLDERS, SECTIONS, assemble, census, number,
                            read, validate, validate_nodes)
from scripts.course_views import component_sizes, schedule, views
from scripts.validate import read_note


class Registry(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.vertices, cls.questions = read()
        cls.index, cls.exam = assemble(cls.vertices, cls.questions)
        cls.by_num = {number(x): x for x in cls.index}
        cls.files = views(cls.index, cls.exam)

    def assert_preserved(self, baseline, vertex, path, raw):
        data, body = read_note(raw.decode("utf-8"))
        attrs = {k: v for k, v in data.items() if k not in EDGES}
        payload = json.dumps([path.as_posix(), attrs, body], sort_keys=True, ensure_ascii=False)
        self.assertEqual(hashlib.sha256(payload.encode()).hexdigest(), baseline["sha256"])
        for field, targets in baseline["relations"].items():
            expected = {self.by_num[n] for n in targets}
            self.assertLessEqual(expected, set(vertex["relations"].get(field, [])), field)

    def test_accepted_paths_and_contents(self):
        fixture = ROOT / "tests/fixtures/accepted-2a09cd4.jsonl"
        accepted = [json.loads(line) for line in fixture.read_text().splitlines()]
        ids = {row["id"] for row in accepted}
        self.assertEqual(len(accepted), 93)
        self.assertEqual(len(ids), 93)
        original = []
        current = []
        for row in accepted:
            uid = row["id"]
            with self.subTest(uid=uid):
                v = self.index[uid]
                self.assertNotEqual(v["implementation"], "planned")
                path = (ROOT / "vault" / FOLDERS[v["kind"]] / (v["title"] + ".md")).relative_to(ROOT)
                self.assert_preserved(row, v, path, (ROOT / path).read_bytes())
                original.extend((uid, f, self.by_num[t]) for f, ts in row["relations"].items() for t in ts)
                current.extend((uid, f, t) for f, ts in v["relations"].items() for t in ts)
        self.assertEqual(Counter(self.index[u]["implementation"] for u, _, _ in original),
                         {"pilot": 178, "implemented": 49})
        self.assertEqual(component_sizes(ids, original), [59, 27, 7])
        self.assertEqual(component_sizes(ids, current), [93])
        block = {uid for uid in ids if self.index[uid]["implementation"] == "implemented"}
        self.assertEqual(component_sizes(block, original), [27, 7])
        self.assertEqual(component_sizes(block, current), [34])

    def test_pr5_additions_are_preserved(self):
        # Сохранён старый срез. Расширяем его в памяти до принятого main.
        fixtures = ROOT / "tests/fixtures"
        rows = (fixtures / "accepted-2a09cd4.jsonl").read_text().splitlines()
        accepted = {d["id"]: d for d in map(json.loads, rows)}
        delta = (fixtures / "added-998a70d.jsonl").read_text().splitlines()
        for row in map(json.loads, delta):
            for field, targets in row["relations"].items():
                prior = accepted[row["id"]]["relations"].setdefault(field, [])
                self.assertTrue(set(prior).isdisjoint(targets))
                prior.extend(targets)
        expected = {(uid, f, self.by_num[n]) for uid, v in accepted.items()
                    for f, ns in v["relations"].items() for n in ns}
        current = {(uid, f, t) for uid in accepted
                   for f, ts in self.index[uid]["relations"].items() for t in ts}
        self.assertEqual(len(expected), 243)
        self.assertLessEqual(expected, current)
        self.assertEqual(component_sizes(set(accepted), expected), [93])

    def test_preservation_mutations(self):
        row = json.loads((ROOT / "tests/fixtures/accepted-2a09cd4.jsonl").read_text().splitlines()[0])
        v = self.index[row["id"]]
        path = (ROOT / "vault" / FOLDERS[v["kind"]] / (v["title"] + ".md")).relative_to(ROOT)
        raw = (ROOT / path).read_bytes()
        self.assert_preserved(row, v, path, raw)  # Добавленное is_a допустимо.
        for changed in [raw + b"!", raw.replace(b"DEMO-0001", b"DEMO-0002"),
                        raw.replace(b"PDF 34", b"PDF 33")]:
            with self.assertRaises(AssertionError):
                self.assert_preserved(row, v, path, changed)
        changed = deepcopy(v)
        changed["relations"]["applies_to"] = changed["relations"].pop("requires")
        with self.assertRaises(AssertionError):
            self.assert_preserved(row, changed, path, raw)
        for replacement in [[], [self.by_num[29]]]:
            changed = deepcopy(v)
            changed["relations"]["requires"] = replacement
            with self.assertRaises(AssertionError):
                self.assert_preserved(row, changed, path, raw)

    def test_weak_components_ignore_outside_vertices(self):
        edges = [(1, "requires", 2), (3, "requires", 2), (5, "requires", 3), (5, "requires", 4)]
        self.assertEqual(component_sizes({1, 2, 3, 4}, edges), [3, 1])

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
