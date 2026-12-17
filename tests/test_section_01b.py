"""Математические роли и контрольные построения блока 01b."""
import unittest
from math import sqrt
from xml.etree import ElementTree

from scripts.course import ROOT, assemble, number, read
from scripts.validate import inherited_paths, validate


class Section01b(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        index, exam = assemble(*read())
        cls.v = {number(uid): v for uid, v in index.items()}
        cls.q = {q["id"]: q for q in exam}
        notes, cls.edges, errors = validate(ROOT / "vault")
        if errors:
            raise AssertionError(errors)
        cls.names = {number(v["id"]): name for name, v in notes.items()}

    def targets(self, n, field):
        return {number(t) for t in self.v[n]["relations"].get(field, [])}

    def test_coverage(self):
        for book, codes in [
            ("EX2016", "1.1.12 1.1.13 1.1.14 1.3.3 1.3.4 1.3.5 1.4.2 1.4.3 2.1.3 2.4.1 2.4.2"),
            ("EXK", "I.1.2 I.2.30 II.4.1"),
        ]:
            for code in codes.split():
                question = self.q[f"{book}/{code}"]
                self.assertEqual(question["coverage"], "reviewed", code)
                self.assertFalse(question["pending"])
        self.assertIn(148, {number(t) for t in self.q["EX2016/2.1.1"]["vertices"]})

    def test_convergence_and_cut(self):
        self.assertIn(155, self.targets(156, "necessary_for"))
        self.assertNotIn(155, self.targets(156, "sufficient_for"))
        self.assertLessEqual({110, 116}, self.targets(118, "uses_in_proof"))
        self.assertIn(116, self.targets(119, "uses_in_proof"))
        self.assertIn(110, self.targets(117, "uses_in_proof"))
        self.assertEqual(self.v[145]["claim"], "refuted")
        self.assertIn(145, self.targets(146, "counterexample_to"))
        self.assertIn(116, self.targets(1109, "solves_with"))

    def test_inheritance_in_context(self):
        for chain, prop in [((30, 26, 9), 126), ((30, 29, 9), 126),
                            ((30, 29), 143), ((140, 132), 4),
                            ((140, 132, 128), 130), ((162, 128), 130),
                            ((154, 128), 130)]:
            path = tuple(self.names[n] for n in chain)
            self.assertIn(path, inherited_paths(self.edges, path[0])[self.names[prop]])
            self.assertNotIn(prop, self.targets(chain[0], "has_property"))
        self.assertIn(151, self.targets(131, "equivalent_to"))
        for n in [128, 132, 140]:
            self.assertFalse(self.targets(n, "has_property") & {131, 801})
        self.assertNotIn(131, self.targets(801, "implies"))
        self.assertNotIn(131, self.targets(801, "sufficient_for"))

    def test_links_from_accepted_notes(self):
        for n, targets in {4: {121}, 11: {121, 122}, 14: {121}, 20: {124, 141},
                           23: {124, 141}, 36: {157}, 37: {157}, 38: {157},
                           47: {124}, 49: {124}, 52: {125}, 136: {124}}.items():
            self.assertLessEqual(targets, self.targets(n, "requires"), n)

    def test_diagram_geometry(self):
        # Координаты в системе SVG. В каждом примере один масштаб по обеим осям.
        def diagram(n):
            file, = (ROOT / "vault").rglob(f"TFKP-{n:04}.svg")
            root = ElementTree.parse(file).getroot()
            self.assertIsNone(root.find(".//{*}script"))
            return root.findall(".//{*}circle")

        def points(n):
            return {(round(float(c.get("cx")), 3), round(float(c.get("cy")), 3))
                    for c in diagram(n) if float(c.get("r")) < 10}

        for n in [121, 124]:
            disks = [c for c in diagram(n) if c.get("r") == "108"]
            markers = [c for c in diagram(n) if c.get("r") == "6"]
            self.assertEqual([bool(c.get("stroke-dasharray")) for c in disks], [True, n == 121])
            self.assertEqual([c.get("fill") == "white" for c in markers], [False, n == 121])
            for disk, marker in zip(disks, markers):
                for coord in ("cx", "cy"):
                    self.assertEqual(disk.get(coord), marker.get(coord))
        for n in range(1, 8):
            self.assertIn((round(260 + 396/n, 3), 191), points(115))
        for n in range(1, 7):
            self.assertIn((329, round(205 - 186*(-1)**n/n, 3)), points(146))
        for sign in (-1, 1):
            d = sign * 123 / sqrt(2)
            self.assertIn((round(601+d, 3), round(208-d, 3)), points(132))
        for x, z in [(0, 1), (4/5, 3/5), (2, 0), (0, -1)]:
            self.assertIn((round(290 + 174*x, 3), round(252 - 174*z, 3)), points(159))
        disks = [c for c in diagram(126) if c.get("stroke-dasharray")]
        self.assertEqual([(int(c.get("cx")), int(c.get("cy")), int(c.get("r"))) for c in disks],
                         [(178, 228, 78), (178 + 4*78, 228, 2*78)])
