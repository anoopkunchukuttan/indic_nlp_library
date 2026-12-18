import os
import unittest

from indicnlp import common
from indicnlp.script import indic_scripts
from indicnlp.syllable import syllabifier


def setUpModule():
    if not os.environ.get('INDIC_RESOURCES_PATH'):
        raise unittest.SkipTest('INDIC_RESOURCES_PATH is not set')
    common.init()
    indic_scripts.init()


class AnusvaaraPlacementTest(unittest.TestCase):
    """The anusvaara closes the preceding syllable; the next letter starts a new one.

    Regression tests for issue #43 (inconsistent anusvaara placement) and the
    Marathi example in issue #76 (सगळ्यांसाठी was split as ळ्या | ंसा).
    """

    def assertSyllables(self, word, lang, expected):
        for fn in (syllabifier.orthographic_syllabify,
                   syllabifier.orthographic_syllabify_improved,
                   syllabifier.orthographic_simple_syllabify):
            with self.subTest(function=fn.__name__, word=word):
                self.assertEqual(fn(word, lang), expected)

    def test_anusvaara_before_plosive(self):
        self.assertSyllables('इंपाला', 'hi', ['इं', 'पा', 'ला'])

    def test_anusvaara_before_non_plosive(self):
        self.assertSyllables('इंसान', 'hi', ['इं', 'सा', 'न'])

    def test_anusvaara_after_dependent_vowel(self):
        self.assertSyllables('हिंदी', 'hi', ['हिं', 'दी'])

    def test_anusvaara_at_word_end(self):
        self.assertSyllables('मां', 'mr', ['मां'])

    def test_anusvaara_in_marathi(self):
        self.assertSyllables('सगळ्यांसाठी', 'mr', ['स', 'ग', 'ळ्यां', 'सा', 'ठी'])

    def test_anusvaara_inside_conjunct(self):
        self.assertSyllables('जगदीशचंद्र', 'mr', ['ज', 'ग', 'दी', 'श', 'चं', 'द्र'])


if __name__ == '__main__':
    unittest.main()
