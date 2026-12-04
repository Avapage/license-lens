import os
import sys
import unittest

sys.path.insert(0, os.path.join(os.path.dirname(__file__), ".."))

from licenselens.core import identify

MIT = """MIT License

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software. THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY.
"""

APACHE = "Apache License\nVersion 2.0, January 2004\nhttp://www.apache.org/licenses/\n"


class LensTest(unittest.TestCase):
    def test_mit_detected(self):
        v = identify(MIT)
        self.assertEqual(v.spdx, "MIT")

    def test_apache_detected(self):
        v = identify(APACHE)
        self.assertEqual(v.spdx, "Apache-2.0")

    def test_unknown_text(self):
        v = identify("All rights reserved. Do not copy anything.")
        self.assertEqual(v.spdx, "UNKNOWN")
        self.assertIn("Read the text", v.summary)


if __name__ == "__main__":
    unittest.main()
