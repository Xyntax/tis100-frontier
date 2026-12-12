import unittest

from tools.submission import metadata

LICENSE = "- [x] I agree to license this solution under the MIT License."


class Submission(unittest.TestCase):
    def test_metadata(self):
        self.assertEqual(
            metadata(LICENSE + "\nMethod: ai\nModel: Astra\n---\nAny: note", "Greg"),
            dict(author="Greg", method="ai", model="Astra"),
        )
        for body in [
            "",
            LICENSE.replace("[x]", "[ ]"),
            LICENSE + "\nFake: abc",
            LICENSE + "\nAuthor: " + "a" * 101,
            LICENSE + "\nMethod: bot",
            LICENSE + "\nModel: a\nModel: x",
        ]:
            with self.assertRaises(ValueError):
                metadata(body, "Greg")

    def test_diff(self):
        from tools.submission import submission_file

        valid = dict(filename="submissions/solution.txt", status="added")
        self.assertEqual(submission_file([valid]), valid)
        for files in (
            [],
            [valid, valid],
            [dict(valid, status="modified")],
            [dict(valid, filename=".github/workflows/x.yml")],
            [dict(valid, filename="submissions/../x.txt")],
        ):
            with self.assertRaises(ValueError):
                submission_file(files)
