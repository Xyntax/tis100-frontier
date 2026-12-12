CATEGORIES = ("normal", "c", "h")


def dominates(a, b):
    return (
        a["puzzle"] == b["puzzle"]
        and CATEGORIES.index(a["category"]) <= CATEGORIES.index(b["category"])
        and all(x <= y for x, y in zip(a["score"], b["score"]))
    )


def fills_placeholder(item, old):
    return (
        old["sha256"] is None
        and item["sha256"] is not None
        and old["category"] == item["category"]
        and old["score"] == item["score"]
    )


def frontier(entries):
    active = []
    for item in entries:
        if "disqualified" in item:
            continue
        if any(
            dominates(old, item) and not fills_placeholder(item, old) for old in active
        ):
            continue
        active = [old for old in active if not dominates(item, old)]
        active.append(item)
    return active


def refresh(board):
    active = {id(e) for e in frontier(board["entries"])}
    for i, e in enumerate(board["entries"], 1):
        e["id"] = i
        e["active"] = id(e) in active
        if not e["sha256"]:
            e["file"] = None
        elif e["active"]:
            p = e["puzzle"]
            suffix = "" if e["category"] == "normal" else "-" + e["category"]
            score = "-".join(map(str, e["score"]))
            e["file"] = f"solutions/{p}/{p}.{score}{suffix}.txt"
        else:
            e["file"] = f"archive/{i}.txt"


def accept(board, candidates):
    entries = board["entries"]
    banned = {(e["puzzle"], e["sha256"]) for e in entries if "disqualified" in e}
    eligible = [e for e in candidates if (e["puzzle"], e["sha256"]) not in banned]
    winners = {id(e) for e in frontier(entries + eligible)}
    accepted = [e for e in eligible if id(e) in winners]
    entries.extend(accepted)
    refresh(board)
    return accepted
