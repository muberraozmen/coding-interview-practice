import unittest
from solution import *


class TestSearchEngine(unittest.TestCase):
    def setUp(self):
        """Runs before every test method."""
        self.engine = SearchEngine()

    def test_level_1_storage(self):
        """Test basic add/get functionality."""
        self.engine.add_document("1", "hello world")
        self.assertEqual(self.engine.get_document("1"), "hello world")
        self.assertIsNone(self.engine.get_document("999"))

    def test_level_2_search_sorting(self):
        """Test that search returns sorted doc_ids."""
        self.engine.add_document("B", "apple banana")
        self.engine.add_document("A", "apple cherry")
        self.engine.add_document("C", "apple date")

        # Should return A, B, C (Lexicographical order)
        results = self.engine.search("apple")
        self.assertEqual(results, ["A", "B", "C"])

    def test_level_3_search_and(self):
        """Test boolean AND logic."""
        self.engine.add_document("1", "apple banana cherry")
        self.engine.add_document("2", "apple banana")
        self.engine.add_document("3", "apple cherry")

        # Both 1 and 2 have "banana"
        self.assertEqual(self.engine.search_and(["apple", "banana"]), ["1", "2"])
        
        # Only 1 has "banana" AND "cherry"
        self.assertEqual(self.engine.search_and(["banana", "cherry"]), ["1"])
        
        # Nothing has "zylophone"
        self.assertEqual(self.engine.search_and(["apple", "zylophone"]), [])

    def test_bug_crash_on_new_doc(self):
        """
        The bug in your original code caused a KeyError here.
        This test confirms the 'add_document' logic handles new IDs correctly.
        """
        try:
            self.engine.add_document("100", "fresh document")
        except KeyError:
            self.fail("add_document crashed on a new ID! Check your remove_vocab logic.")

    def test_bug_overwrite_cleanup(self):
        """
        Test that overwriting a doc removes it from old keyword searches.
        """
        self.engine.add_document("1", "hello world")
        
        # Verify initial state
        self.assertEqual(self.engine.search("hello"), ["1"])
        
        # Overwrite with completely different text
        self.engine.add_document("1", "goodbye moon")
        
        # 1. "hello" should return NOTHING (doc 1 no longer has it)
        self.assertEqual(self.engine.search("hello"), [])
        
        # 2. "moon" should return "1"
        self.assertEqual(self.engine.search("moon"), ["1"])

if __name__ == '__main__':
    unittest.main()