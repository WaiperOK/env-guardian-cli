import unittest

from env_required_check.core import parse_env_example


class TestParser(unittest.TestCase):
    def test_parse(self) -> None:
        keys = parse_env_example(
            """\n# comment\nexport A=1\nB=\nC\n"""
        )
        self.assertEqual(keys, ["A", "B", "C"])


if __name__ == "__main__":
    unittest.main()
