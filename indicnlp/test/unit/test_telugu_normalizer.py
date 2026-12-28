"""
Tests for the Telugu normalizer.

The colon-to-visarga rule is the one under test: a colon after a Telugu
character is a transliteration of the visarga, but a visarga cannot follow
the virama, so a word that ends in a consonant cluster keeps its colon.
"""
import unittest

from indicnlp.normalize.indic_normalize import TeluguNormalizer


class TestTeluguNormalizer(unittest.TestCase):
    def setUp(self):
        self.normalizer = TeluguNormalizer("te")

    def test_a_colon_after_the_virama_is_left_alone(self):
        # హైదరాబాద్: ends in the virama. Turning the colon into a visarga
        # gave హైదరాబాద్ః, which is not a well-formed Telugu sequence (#73).
        self.assertEqual(self.normalizer.normalize("హైదరాబాద్:"), "హైదరాబాద్:")
        self.assertEqual(self.normalizer.normalize("శ్రీ:"), "శ్రీః")

    def test_a_colon_after_a_consonant_becomes_a_visarga(self):
        self.assertEqual(self.normalizer.normalize("క:"), "కః")
        self.assertEqual(self.normalizer.normalize("రామ:"), "రామః")

    def test_a_colon_after_a_vowel_sign_becomes_a_visarga(self):
        self.assertEqual(self.normalizer.normalize("కా:"), "కాః")

    def test_a_colon_outside_the_script_is_left_alone(self):
        self.assertEqual(self.normalizer.normalize("abc:"), "abc:")
        self.assertEqual(self.normalizer.normalize("12:"), "12:")

    def test_text_without_a_colon_is_unchanged(self):
        text = "తెలుగు భాష"
        self.assertEqual(self.normalizer.normalize(text), text)
