# Search Engine
Language: Python 3 
Level: Easy 
Goal: Implement a class `SearchEngine` that stores documents and retrieves them based on keywords.

## Level 1: Document Storage

**Requirement:** Implement the initialization logic and two methods: `add_document` and `get_document`.

* **`add_document(doc_id: str, text: str)`**
    * Stores the document text associated with the given `doc_id`.
    * `text` consists of lowercase English words separated by single spaces.
    * `doc_id` is a unique string identifier.
    * **Overwrite Rule:** If a `doc_id` already exists in the system, the new text should replace the old text entirely.

* **`get_document(doc_id: str) -> str | None`**
    * Returns the text associated with the `doc_id`.
    * Returns `None` if the `doc_id` does not exist.

**Example**

```python
engine = SearchEngine()
engine.add_document("1", "hello world")
engine.add_document("2", "hello python code")
print(engine.get_document("1")) # "hello world"
```

## Level 2: The Inverted Index

**Requirement:** Implement the `search` method to perform single-keyword lookups.

* **`search(term: str) -> list[str]`**
    * Returns a list of `doc_id`s that contain the exact word `term`.
    * **Sorting:** The returned list must be sorted lexicographically (A-Z) by `doc_id`.
    * **Constraint:** The search operation must be optimized. Iterating through every document in the storage during a search query is not allowed. You must pre-process the data (indexing) inside `add_document`.

**Example**

```python
print(engine.search("hello"))  # Returns ["1", "2"]
print(engine.search("python")) # Returns ["2"]
print(engine.search("java"))   # Returns []
```

## Level 3: Boolean Logic (Intersection)

**Requirement:** Implement the `search_and` method to perform multi-keyword queries.

* **`search_and(terms: list[str]) -> list[str]`**
    * Returns a list of `doc_id`s that contain **every single term** provided in the `terms` list (Boolean AND).
    * If a document is missing even one of the terms, it should not be included.
    * **Sorting:** The returned list must be sorted lexicographically (A-Z) by `doc_id`.

**Example**

```python
print(engine.search_and(["hello", "world"])) 
# Returns ["1"] (Doc 2 has hello but not world; Doc 3 has world but not hello)
```

## Level 4: Relevance Ranking

**Requirement:** Implement the `search_top_k` method to retrieve the most relevant documents.

* **`search_top_k(term: str, k: int) -> list[str]`**
    * Returns the top `k` `doc_id`s that contain the `term`.
    * **Ranking Criteria:**
        1.  **Primary (Frequency):** Documents where the term appears more frequently should appear first.
        2.  **Secondary (Tie-Breaker):** If two documents have the same term frequency, the one with the lexicographically smaller `doc_id` should appear first.
    * **Constraint:** The system must handle millions of documents efficiently. Avoid sorting the entire result set if only the top `k` items are required. Use appropriate data structures to optimize the selection of the top `k` elements.

**Example**

```python
engine.add_document("A", "test test test") # (freq: 3)
engine.add_document("B", "test")           # (freq: 1)
engine.add_document("C", "test test")      # (freq: 2)

print(engine.search_top_k("test", 2)) 
# Returns ["A", "C"]
```

# Skeleton

```python
class SearchEngine:
    def __init__(self):
        pass

    def add_document(self, doc_id: str, text: str):
        pass

    def get_document(self, doc_id):
        pass

    def search(self, term: str):
        pass
    
    def search_and(self, terms: list[str]):
        pass
```