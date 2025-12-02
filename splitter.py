import re
from typing import List

def split_into_clauses(text: str, max_chars: int = 1200) -> List[str]:

    parts = re.split(r'\n{2,}', text)
    clauses = []
    buffer = ""
    for p in parts:
        p = p.strip()
        if not p:
            continue
        if len(buffer) + len(p) > max_chars:
            clauses.append(buffer.strip())
            buffer = p
        else:
            if buffer:
                buffer += "\n\n" + p
            else:
                buffer = p
    if buffer:
        clauses.append(buffer.strip())
    final = []
    for c in clauses:
        if len(c) <= max_chars:
            final.append(c)
        else:
            sentences = re.split(r'(?<=[\.\?\!])\s+', c)
            chunk = ""
            for s in sentences:
                if len(chunk) + len(s) > max_chars:
                    final.append(chunk.strip())
                    chunk = s
                else:
                    chunk += " " + s
            if chunk:
                final.append(chunk.strip())
    return final
