from pathlib import Path

DATA_DIR = Path("data/raw")


def split_text(text: str, max_chars: int = 300) -> list[str]:
    """Lines ko jodkar lagbhag max_chars tak ke chunks banata hai."""
    chunks = []
    current = ""
    for line in text.splitlines():
        line = line.strip()
        if not line:
            continue
        if current and len(current) + len(line) + 1 > max_chars:
            chunks.append(current)
            current = ""
        current = f"{current}\n{line}" if current else line
    if current:
        chunks.append(current)
    return chunks


def load_chunks() -> list[dict]:
    """data/raw ki saari .txt files se chunks banata hai."""
    results = []
    for path in sorted(DATA_DIR.glob("*.txt")):
        text = path.read_text(encoding="utf-8")
        for number, chunk in enumerate(split_text(text), start=1):
            results.append({"source": path.name, "chunk_id": number, "text": chunk})
    return results


if __name__ == "__main__":
    for item in load_chunks():
        print(f"--- {item['source']} | chunk {item['chunk_id']} ---")
        print(item["text"])