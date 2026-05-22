from difflib import SequenceMatcher
from core.identity import canonical_project_name

def name_score(a: str, b: str) -> float:
    return SequenceMatcher(None, canonical_project_name(a), canonical_project_name(b)).ratio()

def hash_match(a: str, b: str) -> bool:
    return bool(a and b and a == b)

def candidate_score(obj, candidate) -> float:
    if hash_match(obj.get("hash"), candidate.get("hash")):
        return 1.0
    return name_score(obj.get("name", ""), candidate.get("name", ""))

def best_match(obj, candidates, threshold=0.88):
    best, best_score = None, 0.0
    for c in candidates:
        score = candidate_score(obj, c)
        if score > best_score:
            best, best_score = c, score
    return best if best and best_score >= threshold else None
