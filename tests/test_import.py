import unittest

from tools.upstream import attribution


class Attribution(unittest.TestCase):
    def test_ai(self):
        for name in (
            "Community (Sol 6.1)",
            "wincon (gemini-4-argon)",
            "Astra-6.2",
            "A/Neon",
            "Bob/gpt-6-astra",
        ):
            self.assertEqual(attribution(name), dict(credits=name, method="ai"))
        self.assertEqual(attribution("Solo"), dict(credits="Solo"))
