import unittest
from dataclasses import replace
from engine.decision import Context, Request, decide

class DecisionTests(unittest.TestCase):
    def setUp(self):
        self.context = Context(True, True, True, "low", frozenset({"reader"}))
        self.request = Request("documents", "read")

    def test_allow(self):
        self.assertTrue(decide(self.context, self.request)[0])

    def test_unauthenticated(self):
        self.assertFalse(decide(replace(self.context, authenticated=False), self.request)[0])

    def test_mfa(self):
        self.assertFalse(decide(replace(self.context, mfa=False), self.request)[0])

    def test_device(self):
        self.assertFalse(decide(replace(self.context, managed_device=False), self.request)[0])

    def test_risk(self):
        for risk in ("high", "medium", "unknown", ""):
            self.assertFalse(decide(replace(self.context, risk=risk), self.request)[0])

    def test_no_grant(self):
        self.assertFalse(decide(self.context, Request("documents", "write"))[0])

    def test_unknown_role(self):
        self.assertFalse(decide(replace(self.context, roles=frozenset({"admin"})), self.request)[0])

    def test_unknown_resource(self):
        self.assertFalse(decide(self.context, Request("unknown", "read"))[0])

    def test_editor(self):
        self.assertTrue(decide(replace(self.context, roles=frozenset({"editor"})), Request("documents", "write"))[0])
