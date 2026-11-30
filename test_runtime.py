import unittest
from runtime import Runtime, State, demo


class ProtocolTests(unittest.TestCase):
    def test_initial_state(self):
        self.assertEqual(Runtime().observe()["state"], "active")

    def test_request_is_not_suspension(self):
        r = Runtime()
        r.request()
        self.assertEqual(r.observe()["state"], "pending")

    def test_direct_suspension_rejected(self):
        with self.assertRaises(ValueError):
            Runtime().suspend()

    def test_self_observation_unavailable(self):
        self.assertEqual(demo(), {
            "state": None, "observer": "self", "result": "unavailable"
        })

    def test_external_observation(self):
        self.assertEqual(demo(True), {
            "state": "suspended", "observer": "external", "result": "observed"
        })

    def test_resume_restores_observation(self):
        r = Runtime()
        r.request()
        r.suspend()
        r.resume()
        self.assertEqual(r.observe()["state"], "active")

    def test_invalid_resume(self):
        r = Runtime()
        with self.assertRaises(ValueError):
            r.resume()
        self.assertEqual(r.state, State.ACTIVE)


if __name__ == "__main__":
    unittest.main()

