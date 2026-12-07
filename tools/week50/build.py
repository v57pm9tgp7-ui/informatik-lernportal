"""Assemble the lesson and check the files shown beside each instruction."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
DIST = HERE.parents[1] / "dist"
WEEK = DIST / "assets" / "week50"


def read(name):
    return json.loads((HERE / name).read_text(encoding="utf-8"))


def build():
    cards = read("cards.json") + [read("p3.json")] + read("wahl-neu.json")
    cards.sort(key=lambda c: (c["id"][0], int(c["id"][1:])))
    expected = [*(f"P{i}" for i in range(1, 8)), *(f"W{i}" for i in range(1, 7))]
    assert [card["id"] for card in cards] == expected
    shots = read("screenshots.json")

    def check_visual(name):
        if isinstance(name, dict):
            name = name.get("src") or name.get("file")
        if name in shots:
            return
        assert (WEEK / "material" / name).is_file(), name

    for item in shots.values():
        assert (DIST / item["src"].lstrip("/")).is_file(), item["src"]
        assert item["alt"] and item["caption"]
    for card in cards:
        assert card["checks"] and card["blocks"], card["id"]
        for block in card["blocks"]:
            assert block["steps"] and block["result"], block["title"]
            for step in block["steps"]:
                if isinstance(step, dict):
                    assert step["text"], block["title"]
                    if step.get("visual"):
                        check_visual(step["visual"])
                    if step.get("copyHere"):
                        assert block.get("copy")
            if block.get("image"):
                images = block["image"]
                for image in images if isinstance(images, list) else [images]:
                    check_visual(image)
            for name in block.get("downloads", []):
                assert (WEEK / "material" / name).is_file(), name
            for help_item in block.get("help", []):
                if help_item.get("download"):
                    assert (WEEK / "material" / help_item["download"]).is_file()
    output = {"cards": cards, "shots": shots}
    payload = json.dumps(output, ensure_ascii=False, separators=(",", ":"))
    (WEEK / "data.js").write_text("window.W50 = " + payload + ";\n", encoding="utf-8")


if __name__ == "__main__":
    build()
