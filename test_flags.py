"""Check score preservation and the distinction between provisional and missing marks."""
from unittest import TestCase, mock
from app import agent

class FlagTests(TestCase):
    def setUp(self):
        self.maxima = dict(main_algorithm=15, boundary=10, specification=10, readability=5)
        self.draft = {k:dict(points=n, reason="The cited operation supports this mark.", evidence="L1")
                      for k,n in self.maxima.items()}
        self.row = dict(case_id="T03", status="pass", stdin="60", expected_stdout="1 60.00 1", actual_stdout="1 60.00 1")
        self.base = dict(functional_points=60, official_count=1, official_passes=1)

    def grade(self, review, draft=None):
        schema = {k:{"properties":{}} for k in self.maxima}
        with mock.patch.object(agent, "ask", return_value=review), mock.patch.object(agent, "event"):
            return agent.finish_grade(dict(task="01_scores", language="en"),
                dict(source=["L1: print(value)"],checked_evidence=[]), self.base, self.row,
                [self.row], self.maxima, ["T03","L1"],schema,self.draft if draft is None else draft,"")

    def test_full_marks_on_failed_boundary_is_tentative(self):
        self.row.update(status="wrong_output", actual_stdout="1 60.00 0")
        self.base.update(functional_points=0,official_passes=0)
        result=self.grade({"action":"keep","criterion":"boundary"})
        self.assertEqual(result["status"],"tentative")
        self.assertEqual([(f["criterion"],f["evidence"]) for f in result["flags"]],[("boundary","T03")])
        self.assertEqual(result["total"],40)

    def test_valid_draft_survives_missing_review(self):
        result=self.grade({})
        self.assertEqual(result["status"],"tentative")
        self.assertEqual(result["total"],100)
        self.assertEqual(len(result["flags"]),4)

    def test_unavailable_dimension_is_not_zero(self):
        draft=dict(self.draft)
        del draft["readability"]
        result=self.grade({},draft)
        self.assertEqual(result["status"],"partial")
        self.assertNotIn("readability",result["dimensions"])
        self.assertNotIn("total",result)

    def test_clean_scores_ready(self):
        result=self.grade({"action":"keep","criterion":"boundary"})
        self.assertEqual(result["status"],"proposed")
        self.assertFalse(result["flags"])

    def test_correction_changes_only_selected_criterion(self):
        result=self.grade(dict(action="correct",criterion="boundary",points=8,evidence="L1",
                               reason="The implementation omits the empty input case."))
        self.assertEqual(result["total"],98)
        self.assertEqual(result["dimensions"]["main_algorithm"],self.draft["main_algorithm"])

    def test_specific_issue_does_not_replace_valid_draft_mark(self):
        result=self.grade(dict(action="flag",criterion="boundary",points=6,evidence="T03",
                               reason="Check whether this case tests the inclusive threshold."))
        self.assertEqual(result["status"],"tentative")
        self.assertEqual(result["total"],100)
        self.assertEqual([flag["criterion"] for flag in result["flags"]],["boundary"])
