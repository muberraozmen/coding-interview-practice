from collections import defaultdict

class SearchEngine:
    def __init__(self):
        # doc_id -> full document text
        self.documents = {}
        
        # term -> set of doc_ids containing it
        self.term2docs = defaultdict(set)
    
    def add_document(self, doc_id, text):
        # Step 1: if overwriting, remove old terms
        if doc_id in self.documents:
            self._remove_vocab(doc_id, self.documents[doc_id])

        # Step 2: store new text
        self.documents[doc_id] = text
        
        # Step 3: index unique terms for lookup
        self._add_vocab(doc_id, text)

    def _remove_vocab(self, doc_id, text):
        # Step 1: split into unique terms
        terms = set(text.split())
        # Step 2: remove doc_id from each postings set
        for term in terms: 
            self.term2docs[term].remove(doc_id)

    def _add_vocab(self, doc_id, text):
        # Step 1: split into unique terms
        terms = set(text.split())
        # Step 2: add doc_id to each postings set
        for term in terms:
            self.term2docs[term].add(doc_id)

    def get_document(self, doc_id):
        # Return None when missing
        return self.documents.get(doc_id, None)

    def search(self, term):
        # Step 1: look up postings set
        if term in self.term2docs:
            # Step 2: return sorted doc_ids
            return sorted(list(self.term2docs[term]))
        # Step 3: missing term -> empty list
        return []

    def search_and(self, terms):
        # Step 1: empty terms -> empty result
        if not terms:
            return []
            
        # Step 2: intersect smallest postings first
        freq_term = sorted(terms, key=lambda t: len(self.term2docs[t]))
        
        # Step 3: start with least frequent term
        first_term = freq_term[0]
        if first_term not in self.term2docs:
            return []
            
        # Step 4: copy to avoid mutating index
        intersection = self.term2docs[first_term].copy()
        
        # Step 5: intersect with remaining terms
        for term in freq_term[1:]:
            intersection &= self.term2docs[term] 
            if not intersection:
                return []

        # Step 6: return sorted doc_ids
        return sorted(list(intersection))
