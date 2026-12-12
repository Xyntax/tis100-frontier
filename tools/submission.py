import re

from .sim import ROOT

LICENSE = (ROOT / ".github/pull_request_template.md").read_text().splitlines()[0]


def metadata(body, user):
    fields = {}
    confirmed = False
    for line in body.splitlines():
        line = line.strip()
        if not line:
            continue
        if line == "---":
            break
        if (
            line in (LICENSE.replace("[ ]", "[x]"), LICENSE.replace("[ ]", "[X]"))
            and not confirmed
        ):
            confirmed = True
            continue
        key, sep, value = line.partition(":")
        key = key.lower()
        value = value.strip()
        if (
            not sep
            or key not in ("author", "method", "model", "ancestry")
            or key in fields
        ):
            raise ValueError("Unexpected or duplicate field. Use the PR template.")
        if not value.isprintable() or len(value) > (200 if key == "ancestry" else 100):
            raise ValueError("Invalid or oversized " + key)
        fields[key] = value
    if not confirmed:
        raise ValueError("Check the MIT license box.")
    if fields.get("method") not in (None, "", "human", "ai", "hybrid", "other"):
        raise ValueError("Use human, ai, hybrid or other for Method.")
    fields["author"] = fields.get("author") or user
    return {k: v for k, v in fields.items() if v}


def submission_file(files):
    if (
        len(files) != 1
        or files[0]["status"] != "added"
        or not re.fullmatch(
            r"submissions/[A-Za-z0-9][A-Za-z0-9._-]{0,119}\.txt", files[0]["filename"]
        )
    ):
        raise ValueError(
            "Add exactly one .txt save under submissions/ and change nothing else."
        )
    return files[0]
