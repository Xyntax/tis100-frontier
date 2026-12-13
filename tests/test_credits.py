import unittest

from tools.submission import LICENSE, metadata

CHECKED = LICENSE.replace("[ ]", "[x]")


class Credits(unittest.TestCase):
    def test_model_credit_is_independent_of_submitter(self):
        fields = metadata(CHECKED + "\nMethod: ai\nModel: gpt-6.3-astra", [])
        self.assertEqual(fields["credits"], "Astra 6.3")
        self.assertEqual(fields["model"], "gpt-6.3-astra")

    def test_derived_work_inherits_credits_once(self):
        entries = [
            dict(id=1, credits="Joe/Steve/Sol-6.1", active=False),
            dict(id=2, credits="Steve / Astra 6.2"),
        ]
        fields = metadata(
            CHECKED
            + "\nBased on: 1, 2\nCredits: joe / Sol 6.1 / Lee\nModel: gpt-6.2-astra",
            entries,
        )
        self.assertEqual(fields["credits"], "Joe / Steve / Sol-6.1 / Astra 6.2 / Lee")
        self.assertEqual(fields["based_on"], [1, 2])

    def test_no_implicit_claim_or_arbitrary_link(self):
        for text in (
            "",
            "Credits: /",
            "Author: Greg",
            "Credits: Kate\nBased on: 3",
            "Credits: Kate\nBased on: https://example.org/",
        ):
            with self.subTest(text=text), self.assertRaises(ValueError):
                metadata(CHECKED + "\n" + text, [])

    def test_archived_predecessor_and_submitter_links(self):
        from tools.pages import base_links, submitted_by

        e = dict(based_on=[9], source=dict(pr=5, submitter="sam"))
        archived = dict(file="archive/9.txt", score=[196, 8, 78])
        self.assertEqual(base_links(e, {9: archived}), "[196/8/78](../archive/9.txt)")
        self.assertEqual(
            submitted_by(e),
            "[sam](https://github.com/gregbartell/tis100-frontier/pull/5)",
        )

    def test_pinned_source_keeps_explicit_credits(self):
        from tools.pages import base_links

        url = (
            "https://github.com/zachtronics-leaderboards/tis100-leaderboard/blob/"
            "2a1342ddfe5b00a1d5fd666ca5940f88f7468586/"
            "TIS_100_SEGMENT_MAP/70601/70601.1165-9-87.txt"
        )
        fields = metadata(
            CHECKED
            + "\nCredits: Pat / Astra-6.2\nModel: gpt-6.2-astra\nBased on: "
            + url,
            [],
        )
        self.assertEqual(fields["credits"], "Pat / Astra-6.2")
        self.assertEqual(base_links(fields, {}), f"[1165/9/87]({url})")
