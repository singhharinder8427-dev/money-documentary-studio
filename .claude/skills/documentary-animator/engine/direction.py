"""Astra 1+3 directing board. The director supplies ideas. This module checks structure."""

import json
from itertools import combinations
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
LEGACY = {
    "bitcoin-seizure",
    "jho-low",
    "national-debt",
    "nvidia-files-part1-draft",
    "nvidia-files-part1",
    "nvidia-files-part2",
    "ocean-floor",
    "ponzi-full",
    "ponzi-hindi-test",
    "ponzi-test",
    "trillion-morning-hindi",
    "trillion-morning",
}
TURN = "claim false_inference stakes question before change reason clue payoff"
IDEA = "object setting action consequence assessment"
SHOT = (
    "function cue start change consequence gaze_hands_reaction supporting_task "
    "camera_from_to foreground subject distance still_anchor light sound silence handoff muted"
)
BOARD = "direction.json"
HEADER = "# Astra 1+3 shot plan (generated from direction.json)"


def blank(fields):
    return dict.fromkeys(fields.split(), "")


def source(script):
    return [
        {k: line[k] for k in ("id", "text", "say", "speaker", "silent") if k in line}
        for line in script["lines"]
    ]


def draft(script, starts):
    lines = source(script)
    ids = [line["id"] for line in lines]
    if not ids or len(set(ids)) != len(ids):
        raise ValueError("Expected script lines with unique IDs")
    starts = starts or ids[:1]
    if starts[0] != ids[0] or starts != [i for i in ids if i in starts]:
        raise ValueError("List turn starts in script order, beginning with " + ids[0])
    turns = []
    for line in lines:
        if line["id"] in starts:
            turns.append(
                dict(
                    lines=[],
                    **blank(TURN),
                    options=[blank(IDEA) for _ in range(5)],
                    chosen=0,
                    shots=[dict(**blank(SHOT), frames=0, beats=[])],
                )
            )
        turns[-1]["lines"].append(line)
    return turns


def require(ok, message):
    if not ok:
        raise ValueError(message)


def filled(row, fields, label):
    require(isinstance(row, dict), label + " needs an object")
    for key in fields.split():
        value = row.get(key)
        require(
            isinstance(value, str)
            and value.strip().lower() not in ("", "todo", "tbd", "..."),
            f"{label}: complete {key}",
        )


def validate(script, turns):
    require(isinstance(turns, list) and turns, "Missing story turns")
    lines, cards = [], []
    for i, turn in enumerate(turns, 1):
        label = f"Turn {i}"
        filled(turn, TURN, label)
        require(
            isinstance(turn.get("lines"), list) and turn["lines"],
            label + ": missing source lines",
        )
        lines.extend(turn["lines"])
        options = turn.get("options")
        require(
            isinstance(options, list) and len(options) == 5,
            label + ": supply five options",
        )
        keys = []
        for j, option in enumerate(options, 1):
            filled(option, IDEA, f"{label} option {j}")
            keys.append(
                tuple(
                    " ".join(option[k].casefold().split())
                    for k in ("object", "setting", "action")
                )
            )
        for a, b in combinations(keys, 2):
            require(
                sum(x != y for x, y in zip(a, b)) >= 2,
                label + ": vary at least two of object, setting and action",
            )
        require(
            type(turn.get("chosen")) is int and 1 <= turn["chosen"] <= 5,
            label + ": select 1 to 5",
        )
        require(
            isinstance(turn.get("shots"), list) and turn["shots"],
            label + ": missing shots",
        )
        for shot in turn["shots"]:
            name = f"{label} shot {len(cards) + 1}"
            filled(shot, SHOT, name)
            require(
                shot["function"].isidentifier()
                and not shot["function"].startswith("<"),
                name + ": name the draw function",
            )
            frames = shot.get("frames")
            require(
                type(frames) is int and frames > 0,
                name + ": specify duration in frames",
            )
            beats = shot.get("beats")
            require(
                isinstance(beats, list)
                and all(type(b) is int and 0 < b < frames for b in beats)
                and beats == sorted(set(beats)),
                name + ": use increasing interior frame offsets",
            )
            cards.append(shot)
    require(
        lines == source(script),
        "Script changed or source lines missing. Reconcile direction.json in script order.",
    )
    return cards


def report(turns):
    rows = [HEADER]
    frame = 0
    for i, turn in enumerate(turns, 1):
        rows += [
            "",
            f"## Turn {i}",
            *[f"> {l['id']} {l['text']}" for l in turn["lines"]],
        ]
        rows.extend(f"- {k}: {turn[k]}" for k in TURN.split())
        for j, option in enumerate(turn["options"], 1):
            mark = " (selected)" if j == turn["chosen"] else ""
            rows.append(f"{j}{mark}. " + " / ".join(option[k] for k in IDEA.split()))
        for shot in turn["shots"]:
            end = frame + shot["frames"]
            rows += [
                "",
                f"### {shot['function']} [{frame}, {end})",
                f"- Beat frames: {shot['beats']}",
            ]
            rows.extend(f"- {k}: {shot[k]}" for k in SHOT.split()[1:])
            frame = end
    return "\n".join(rows) + "\n"


def load(folder, script):
    turns = json.loads((folder / BOARD).read_text(encoding="utf-8"))
    return turns, validate(script, turns)


def plan(folder, script, starts):
    path = folder / BOARD
    if not path.exists():
        turns = draft(script, starts)
        with path.open("x", encoding="utf-8") as f:
            json.dump(turns, f, indent=2, ensure_ascii=False)
        print(
            "Draft direction.json created. Complete it using DIRECTION.md, then run beats again."
        )
        return
    require(
        not starts, "Existing board preserved. Edit turn boundaries in direction.json."
    )
    turns, cards = load(folder, script)
    dest = folder / "beats.md"
    if dest.exists() and not dest.read_text(encoding="utf-8").startswith(HEADER):
        dest = folder / "astra-beats.md"
        require(
            not dest.exists() or dest.read_text(encoding="utf-8").startswith(HEADER),
            "Existing manual plans preserved. Move astra-beats.md before regenerating.",
        )
    dest.write_text(report(turns), encoding="utf-8")
    print(f"{len(turns)} turns, {len(cards)} shots -> {dest.name}")


def check(folder, script, shots, fps):
    if not (folder / BOARD).exists():
        if folder.parent == ROOT / "videos" and folder.name in LEGACY:
            return
        raise ValueError(
            "Run make_video.py beats and complete direction.json before building shots"
        )
    turns, cards = load(folder, script)
    require(len(cards) == len(shots), "Shot count differs from direction.json")
    offset = 0
    for turn in turns:
        action = turn["options"][turn["chosen"] - 1]["action"]
        group = shots[offset : offset + len(turn["shots"])]
        require(
            any(s.get("action") == action for s in group),
            f"Shot group starting at {offset + 1}: implement and mark selected action {action!r}",
        )
        offset += len(group)
    elapsed = planned = 0
    for i, (card, shot) in enumerate(zip(cards, shots), 1):
        fn = card["function"]
        require(
            callable(shot.get("draw"))
            and getattr(shot["draw"], "__name__", None) == fn,
            f"Shot {i}: expected draw function {fn}",
        )
        elapsed += shot["dur"]
        planned += card["frames"]
        require(
            round(elapsed * fps) == planned,
            f"Shot {i}: reconcile end frame with timeline",
        )
        require(
            "beats" in shot
            and [round(t * fps) for t in shot["beats"]] == card["beats"],
            f"Shot {i}: reconcile visible beats with direction.json",
        )
