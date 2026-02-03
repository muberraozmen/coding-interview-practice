import unittest
from solution import *


class TestFileSystem(unittest.TestCase):
    def setUp(self):
        """Runs before every test method."""
        self.fs = FileSystem()

    def test_level_1_create_and_read(self):
        """Create and read file contents."""
        self.fs.create_file("/etc/config", "limit=10")
        self.assertEqual(self.fs.read_file("/etc/config"), "limit=10")
        self.assertIsNone(self.fs.read_file("/missing"))

    def test_level_2_ls_directory_and_file(self):
        """List directory contents and file name."""
        self.fs.create_file("/a/b/c", "content")
        self.fs.create_file("/a/d", "content")
        self.assertEqual(self.fs.ls("/a"), ["b", "d"])
        self.assertEqual(self.fs.ls("/a/d"), ["d"])

    def test_level_3_mkdir_and_move(self):
        """Move directory into existing directory."""
        self.fs.mkdir("/data")
        self.fs.create_file("/data/log.txt", "log")
        self.fs.mkdir("/backup")
        self.fs.move("/data", "/backup")
        self.assertEqual(self.fs.read_file("/backup/data/log.txt"), "log")
        self.assertEqual(self.fs.ls("/"), ["backup"])

    def test_level_3_move_rename(self):
        """Rename a file when dest path doesn't exist."""
        self.fs.create_file("/tmp/a.txt", "a")
        self.fs.move("/tmp/a.txt", "/tmp/b.txt")
        self.assertEqual(self.fs.read_file("/tmp/b.txt"), "a")
        self.assertIsNone(self.fs.read_file("/tmp/a.txt"))

    def test_level_4_find_with_patterns(self):
        """Find supports prefix/suffix patterns."""
        self.fs.create_file("/src/main.py", "")
        self.fs.create_file("/src/util.py", "")
        self.fs.create_file("/src/readme.txt", "")
        self.fs.create_file("/src/conf.yaml", "")

        self.assertEqual(self.fs.find("/src", "*.py"), ["/src/main.py", "/src/util.py"])
        self.assertEqual(self.fs.find("/src", "conf*"), ["/src/conf.yaml"])


if __name__ == '__main__':
    unittest.main()
