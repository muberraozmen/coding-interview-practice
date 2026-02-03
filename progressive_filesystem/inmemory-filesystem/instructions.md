# In-Memory File System
Language: Python 3 
Level: Medium
Goal: Implement a class `FileSystem` that simulates a basic Linux-style file system. 

## Level 1: Basic File Storage

**Requirement:** Implement two methods: `create_file` and `read_file`.

* **`create_file(path: str, content: str)`**
    * Creates a new file at the specified `path` containing the given `content`.
    * If the file already exists, overwrite its content.
    * `path` is always absolute (starts with `/`).
    * For this level, assume parent directories exist or are automatically created.

* **`read_file(path: str) -> str`**
    * Returns the content of the file at `path`.
    * Raises an error (or returns a specific error indicator) if the file does not exist.

**Example**
```python
fs = FileSystem()
fs.create_file("/etc/config", "limit=10")
print(fs.read_file("/etc/config")) # "limit=10"
```

## Level 2: Directory Listing

**Requirement:** Implement the `ls` method to explore the file structure.

* **`ls(path: str) -> list[str]`**
    * Returns a list of all file and directory names **directly** located inside the given `path`.
    * The list must be sorted lexicographically (A-Z).
    * If `path` is a file, return a list containing just that file's name.
    * **Constraint:** You must use a hierarchical data structure (like a Tree or nested dictionaries) to correctly represent directory relationships. Storing paths as simple flat strings will result in failure for complex directory queries.

**Example**
```python
fs.create_file("/a/b/c", "content")
fs.create_file("/a/d", "content")

print(fs.ls("/a")) 
# Output: ["b", "d"] (Note: 'c' is inside 'b', so it doesn't show up here)
```

## Level 3: Moving and Deleting

**Requirement:** Implement directory creation and moving capabilities.

* **`mkdir(path: str)`**
    * Creates a new empty directory at the given `path`.
    * If parent directories do not exist, they should be created automatically (recursive creation).

* **`move(source: str, dest: str)`**
    * Moves the file or directory from `source` to `dest`.
    * **Rule 1:** If `dest` is an existing directory, move the `source` node *inside* `dest`.
    * **Rule 2:** If `dest` does not exist (and its parent does), rename `source` to `dest`.
    * **Constraint:** Moving a directory must move **all** of its contents (files and subdirectories) recursively.

**Example**
```python
fs.mkdir("/data")
fs.create_file("/data/log.txt", "log")
fs.mkdir("/backup")

fs.move("/data", "/backup") 
# Now "/backup/data/log.txt" exists.
# "/data" should no longer exist at the root.
```

## Level 4: Recursive Search (Wildcards)

**Requirement:** Implement a recursive `find` method.

* **`find(path: str, pattern: str) -> list[str]`**
    * Searches for all files and directories inside `path` (recursively) that match the given `pattern`.
    * Returns a list of full absolute paths, sorted lexicographically.
    * **Pattern Rules:**
        * **Exact Match:** `name` (e.g., `config` matches only `config`)
        * **Prefix Match:** `name*` (e.g., `conf*` matches `config`, `conf.txt`)
        * **Suffix Match:** `*name` (e.g., `*.py` matches `main.py`, `test.py`)
    * **Constraint:** The search must traverse the directory tree efficiently.

**Example**
```python
fs.create_file("/src/main.py", "")
fs.create_file("/src/util.py", "")
fs.create_file("/src/readme.txt", "")

print(fs.find("/src", "*.py"))
# Output: ["/src/main.py", "/src/util.py"]
```

---

# Skeleton

```python
class FileSystem:
    def __init__(self):
        pass

    def create_file(self, path, content):
        pass

    def read_file(self, path):
        pass

    def ls(self, path):
        pass

    def mkdir(self, path):
        pass

    def move(self, source, dest):
        pass

    def find(self, path, pattern):
        pass
```