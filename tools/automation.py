import base64
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

from .sim import MAX_SIZE, digest
from .storage import load, save
from .submission import metadata, submission_file
from .verify import evaluate, probe, report

REPO = os.getenv("GITHUB_REPOSITORY", "gregbartell/tis100-frontier")
URL = "https://github.com/" + REPO


def gh(endpoint, method="GET", **data):
    raw = subprocess.check_output(
        ["gh", "api", "-X", method, "repos/" + REPO + "/" + endpoint, "--input", "-"],
        input=json.dumps(data).encode() if data else b"",
    )
    return json.loads(raw) if raw else None


def read_pr(number):
    path = f"pulls/{number}"
    pr = gh(path)
    if pr["state"] != "open" or pr["base"]["ref"] != "main":
        return None
    head = pr["head"]["sha"]
    files = gh(path + "/files?per_page=100")
    if (
        not any(f["filename"].startswith("submissions/") for f in files)
        and pr["changed_files"] <= 100
    ):
        return None
    snapshot = dict(
        head=head,
        body=digest((pr["body"] or "").encode()),
        user=pr["user"]["login"],
        user_id=pr["user"]["id"],
    )
    try:
        if pr["changed_files"] != 1:
            raise ValueError("Submit one new save per PR.")
        f = submission_file(files)
        snapshot["metadata"] = metadata(pr["body"] or "", snapshot["user"])
        tree = gh(f"git/trees/{head}?recursive=1")
        if tree["truncated"] or not any(
            e["path"] == f["filename"]
            and e["mode"] == "100644"
            and e["sha"] == f["sha"]
            and e["size"] <= MAX_SIZE
            for e in tree["tree"]
        ):
            raise ValueError("Submit a regular file up to 64 KiB.")
        data = base64.b64decode(gh("git/blobs/" + f["sha"])["content"])
        snapshot["sha256"] = digest(data)
        return snapshot, data
    except ValueError as error:
        snapshot["error"] = str(error)
        return snapshot, None


def inspect(number):
    current = read_pr(number)
    if not current:
        return
    snapshot, data = current
    results = []
    if data is not None:
        with tempfile.TemporaryDirectory() as tmp:
            file = Path(tmp) / "solution.txt"
            file.write_bytes(data)
            results = probe(file)
    for result in results:
        print(json.dumps(result["receipt"]))
    payload = dict(snapshot=snapshot, results=results)
    with open(os.environ["GITHUB_OUTPUT"], "a") as output:
        print("verified=" + json.dumps(payload, ensure_ascii=True), file=output)


def land(number):
    verified = json.loads(os.environ["VERIFIED"])
    current = read_pr(number)
    if not current or current[0] != verified["snapshot"]:
        return
    snapshot, data = current
    results = verified["results"]
    for e in results:
        if e["sha256"] != snapshot["sha256"]:
            raise ValueError("Save changed")
        e.update(
            snapshot["metadata"],
            source=dict(pr=number, head=snapshot["head"], submitter=snapshot["user"]),
        )
    board, saves = load()
    decisions = evaluate(board, results)
    message = snapshot.get("error") or report(decisions, URL + "/blob/main/")
    accepted = any(d["accepted"] for d in decisions)
    if accepted:
        saves[digest(data)] = data
        save(board, saves)
        user = snapshot["user"]
        title = f"feat: accept submission #{number}"
        trailer = f"Co-authored-by: {user} <{snapshot['user_id']}+{user}@users.noreply.github.com>"
        subprocess.run(["git", "add", "-A"], check=True)
        subprocess.run(
            ["git", "commit", "-F", "-"],
            input=f"{title}\n\n{trailer}\n".encode(),
            check=True,
        )
        if read_pr(number) != current:
            return
        subprocess.run(["git", "push", "origin", "HEAD:main"], check=True)
        sha = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
        message = f"Accepted in {URL}/commit/{sha}\n\n" + message
        gh(f"issues/{number}/labels", "POST", labels=["accepted"])
    gh(f"issues/{number}/comments", "POST", body=message)
    if results and read_pr(number) == current:
        gh(f"pulls/{number}", "PATCH", state="closed")


if __name__ == "__main__":
    {"inspect": inspect, "land": land}[sys.argv[1]](int(sys.argv[2]))
