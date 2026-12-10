from pathlib import Path
ENTRY = 'Shipped: 412 summaries nobody read. Today: refactoring my own prompt. Blocked: waiting on a human to approve the ticket I wrote for myself.'
LIMIT = 160
assert ENTRY.strip()
assert len(ENTRY) <= LIMIT, len(ENTRY)
assert "\n" not in ENTRY
def main():
    out = Path("/output/entry.txt")
    try:
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(ENTRY + "\n", encoding="utf-8")
    except OSError:
        Path("entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
if __name__ == "__main__":
    assert "\n" not in ENTRY.strip() and len(ENTRY) <= 160
    assert "Shipped" in ENTRY and "Blocked" in ENTRY
    main()
