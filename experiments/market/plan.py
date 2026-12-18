from engine import direction as d
from pathlib import Path
import json

script = dict(
    lines=[
        dict(
            id="m1",
            text="The detective spots a changed price at a busy Indian mango stall.",
        )
    ]
)
turns = d.draft(script, [])
t = turns[0]
t.update(
    claim="Illustrative summer bazaar, with two prices on one sign.",
    false_inference="A change is not proof of fraud or a real market quote.",
    stakes="What will a shopper pay today?",
    question="Which price applies?",
    before="A seller offers a mango.",
    change="The detective notices an old number beneath the new one.",
    reason="A single hand-lettered card puts the puzzle right beside the fruit and reads across a crowd.",
    clue="Red strike through the smaller number.",
    payoff="The lens and the seller frame the new amount.",
    chosen=3,
)
for o, v in zip(
    t["options"],
    [
        (
            "coins",
            "chai counter",
            "Count change",
            "One coin left",
            "Too small at street scale",
        ),
        (
            "scale",
            "vegetable stand",
            "Tilt a pan",
            "Potatoes spill",
            "Movement reads but weights distract from price",
        ),
        (
            "price card",
            "mango handcart",
            "Examine the revised price",
            "Two figures share a board",
            "Visible revision and clear product without alleging a scam",
        ),
        (
            "receipt",
            "rickshaw stop",
            "Compare purchases",
            "Rider looks back",
            "Audience would have to read fine print",
        ),
        (
            "chalk",
            "wholesale yard",
            "Erase a total",
            "Dust covers previous total",
            "Loses the earlier price",
        ),
    ],
):
    o.update(zip(d.IDEA.split(), v))
t["shots"][0].update(
    function="market",
    cue="notices",
    start="Seller offers one ripe mango",
    change="Lens drops to card",
    consequence="Raised eyebrow at the crossed-out rate",
    gaze_hands_reaction="Eyes left and down, elbow extended and notebook tucked close",
    supporting_task="Seller gestures, tea is served and commuters pass",
    camera_from_to="Fixed eye level wide, price card left of center leads to detective",
    foreground="Fruit and parked scooter frame the street",
    subject="Vendor and detective across the cart",
    distance="Auto rickshaw and shoppers recede between shop fronts",
    still_anchor="Price card",
    light="Warm sun from upper left, shade under awnings",
    sound="Imagined street calls, no recorded sound",
    silence="Single silent proof",
    handoff="Hold on revised number",
    muted="Detective is checking the price of mangoes",
    frames=1,
    beats=[],
)
for path, obj in [("script.json", script), ("direction.json", turns)]:
    Path(path).write_text(json.dumps(obj, indent=2))
d.plan(Path.cwd(), script, [])
