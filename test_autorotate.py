import unittest
from autorotate import select_channel

def game(team, live=True, phase="Q4"):
    return dict(teams=[team], live=live, phase=phase)

class AutoRotateTests(unittest.TestCase):
    def test_live_before_upcoming(self):
        self.assertEqual(select_channel({"AFL":[game("FRE",False)],"NFL":[game("SF")]},["FRE"]), "NFL")
    def test_favourite(self):
        self.assertEqual(select_channel({"AFL":[game("FRE")],"NFL":[game("SF")]},["fre"]), "AFL")
    def test_rotate(self):
        self.assertEqual(select_channel({"AFL":[game("FRE")],"NFL":[game("SF")]},previous="AFL"), "NFL")
    def test_final_excluded(self):
        self.assertEqual(select_channel({"AFL":[game("FRE",False,"Final")],"NFL":[game("SF",False,"Upcoming")]},["FRE"]), "NFL")
    def test_empty(self):
        self.assertIsNone(select_channel({}))
