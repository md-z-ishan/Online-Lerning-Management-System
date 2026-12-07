"""Idempotent GitHub issue-label and milestone setup for LMS practical Q7.

Runs in GitHub Actions with short-lived GITHUB_TOKEN (issues:write).
Never deletes issues, labels, or milestones.
"""
import json
import os
import sys
from urllib.error import HTTPError
from urllib.request import Request, urlopen

repo = os.environ["GITHUB_REPOSITORY"]
token = os.environ["GITHUB_TOKEN"]
base = "https://api.github.com/repos/" + repo
headers = {
    "Accept": "application/vnd.github+json",
    "Authorization": "Bearer " + token,
    "X-GitHub-Api-Version": "2022-11-28",
    "User-Agent": "lms-practical-tracker",
}


def api(method, path, body=None):
    data = json.dumps(body).encode("utf-8") if body is not None else None
    req = Request(base + path, data=data, headers=headers, method=method)
    try:
        with urlopen(req, timeout=25) as response:
            payload = response.read()
            return json.loads(payload) if payload else None
    except HTTPError as exc:
        error = exc.read().decode("utf-8", "replace")[:1500]
        print(f"GitHub API {method} {path}: HTTP {exc.code}: {error}", file=sys.stderr)
        raise


labels = {
    "priority:high": ("f9d0c4", "High-priority work"),
    "priority:critical": ("b60205", "Critical bug or blocker"),
    "area:examination": ("5319e7", "Examination module"),
    "area:assignments": ("1d76db", "Assignment module"),
    "area:registration": ("0e8a16", "Course registration module"),
    "area:performance": ("006b75", "Performance tracking"),
    "type:testing": ("fbca04", "Automated and manual testing"),
}
existing_labels = {x["name"] for x in api("GET", "/labels?per_page=100")}
for name, (color, description) in labels.items():
    if name not in existing_labels:
        api("POST", "/labels", {"name": name, "color": color, "description": description})
        print("CREATED label:", name)
    else:
        print("EXISTS label:", name)

milestones = [
    ("M1 Foundation", "2026-12-12T18:29:59Z", [1, 2, 3]),
    ("M2 Assessments", "2026-12-21T18:29:59Z", [4, 5, 6, 7]),
    ("M3 Quality & Integration", "2026-12-31T18:29:59Z", [8, 9, 10, 13, 14]),
]
existing_ms = {x["title"]: x["number"] for x in api("GET", "/milestones?state=all&per_page=100")}
for name, due_on, issue_numbers in milestones:
    number = existing_ms.get(name)
    if number is None:
        record = api("POST", "/milestones", {
            "title": name, "description": "Case Study 4 — LMS Agile practical",
            "due_on": due_on,
        })
        number = record["number"]
        print("CREATED milestone:", name, number)
    else:
        print("EXISTS milestone:", name, number)
    for issue_no in issue_numbers:
        api("PATCH", f"/issues/{issue_no}", {"milestone": number})
        print("ASSIGNED issue:", issue_no, "milestone:", name)

issue_labels = {
    1: ["priority:high"],
    2: ["priority:high", "area:registration"],
    3: ["priority:high", "area:registration"],
    4: ["area:examination"],
    5: ["area:examination"],
    6: ["priority:high", "area:assignments"],
    7: ["area:assignments"],
    8: ["area:performance"],
    9: ["type:testing"],
    10: ["type:testing"],
    13: ["priority:critical", "area:examination"],
    14: ["priority:high", "area:assignments"],
}
for number, wanted in issue_labels.items():
    api("POST", f"/issues/{number}/labels", {"labels": wanted})
    print("LABELED issue:", number, wanted)

print("Q7 setup finished: 7 custom labels, 3 milestones, 12 issues assigned.")
