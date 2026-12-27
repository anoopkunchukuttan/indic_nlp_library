"""
Tests for the Urdu normalizer.

These are skipped when ``urduhack`` is not installed, because the Urdu
normalizer is the only one that depends on an external package.
"""
import unittest

try:
    import urduhack  # noqa: F401

    HAVE_URDUHACK = True
except ImportError:
    HAVE_URDUHACK = False

from indicnlp.normalize.indic_normalize import UrduNormalizer


@unittest.skipUnless(HAVE_URDUHACK, "urduhack is not installed")
class TestUrduNormalizer(unittest.TestCase):
    def setUp(self):
        self.normalizer = UrduNormalizer("ur")

    def test_constructs(self):
        # UrduNormalizer used to raise ImportError while importing the
        # (non-existent) urduhack.preprocessing module.
        self.assertIsNotNone(self.normalizer.normalize("اردو"))

    def test_spaces_after_punctuation(self):
        self.assertEqual(
            self.normalizer.normalize("آپ کیسے ہیں؟میں ٹھیک ہوں۔شکریہ"),
            "آپ کیسے ہیں؟ میں ٹھیک ہوں۔ شکریہ",
        )

    def test_spaces_around_english_characters(self):
        self.assertEqual(
            self.normalizer.normalize("یہ testہے"),
            "یہ test ہے",
        )

    def test_text_without_spacing_issues_is_unchanged(self):
        text = "پاکستان 1947 میں آزاد ہوا"
        self.assertEqual(self.normalizer.normalize(text), text)
