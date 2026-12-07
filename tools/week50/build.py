"""Build the week 50 browser data and check that all task illustrations exist."""
import json
from pathlib import Path


HERE = Path(__file__).resolve().parent
DIST = HERE.parents[1] / "dist"
WEEK = DIST / "assets" / "week50"


def read(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def build():
    cards = read("cards.json")
    shots = read("screenshots.json")
    ids = [card["id"] for card in cards]
    assert ids == [*(f"P{i}" for i in range(1, 8)), "W1", "W2"], ids
    for card in cards:
        assert card["checks"], card["id"]
        for block in card["blocks"]:
            assert block["steps"] and block["result"], block["title"]
            if block.get("image"):
                assert (WEEK / "material" / block["image"]).is_file(), block["image"]
    for key, shot in shots.items():
        assert (DIST / shot["src"].lstrip("/")).is_file(), key
        assert shot["alt"] and shot["caption"], key
    data = {"cards": cards, "shots": shots}
    payload = json.dumps(data, ensure_ascii=False, separators=(",", ":"))
    (WEEK / "data.js").write_text("window.W50 = " + payload + ";\n", encoding="utf-8")


if __name__ == "__main__":
    build()
