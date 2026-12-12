import os
import random
import requests

KICKBOXING_TECHNIQUES = {
    1: "Jab",
    2: "Cross (Rear Straight)",
    3: "Lead Hook",
    4: "Rear Hook",
    5: "Lead Uppercut",
    6: "Rear Uppercut",
    7: "Lead Teep (Front Kick)",
    8: "Rear Teep (Front Kick)",
    9: "Lead Roundhouse Kick",
    10: "Rear Roundhouse Kick",
    11: "Lead Leg Low Kick",
    12: "Rear Leg Low Kick",
    13: "Switch Kick",
    14: "Question Mark Kick",
    15: "Side Kick",
    16: "Spinning Back Kick",
    17: "Jab-Cross (1-2)",
    18: "Jab-Cross-Lead Hook (1-2-3)",
    19: "Jab-Cross-Lead Hook-Rear Roundhouse (1-2-3-Rear Kick)",
    20: "Jab-Rear Uppercut-Lead Hook",
    21: "Cross-Lead Hook-Cross",
    22: "Lead Hook-Cross-Lead Hook",
    23: "Jab-Cross-Switch Kick",
    24: "Teep-Cross-Lead Hook",
    25: "Low Kick-Cross-Lead Hook",
    26: "Double Jab-Cross",
    27: "Jab-Lead Body Hook-Rear Head Hook",
    28: "Cross-Lead Hook-Rear Low Kick",
    29: "Feint Jab-Cross-Lead Body Kick",
    30: "Jab-Cross-Slip-Lead Hook (Counter Combo)",
    31: "Slip Lead (Outside Slip)",
    32: "Slip Rear (Outside Slip)",
    33: "Bob and Weave (Roll Under Hook)",
    34: "Parry the Jab",
    35: "Parry the Cross",
    36: "High Guard Block",
    37: "Low Kick Check (Shin Block)",
    38: "Catch Teep (Front Kick Catch)",
    39: "Shoulder Roll Defense",
    40: "Pull/Lean Back (Defensive Pull Counter)",
    41: "Step-and-Slide Forward",
    42: "Step-and-Slide Backward",
    43: "Lateral Step (Lead Side)",
    44: "Lateral Step (Rear Side)",
    45: "Lead Foot Pivot (Angle Off)",
    46: "Rear Foot Pivot (Angle Off)",
    47: "Switch Step (Stance Switch)",
    48: "Angle Out After Cross",
    49: "Feint Teep to Rear Roundhouse Kick",
    50: "Jab-Step Offline-Cross (Footwork + Strike)",
}


def get_random_technique():
    number = random.randint(1, 50)
    return number, KICKBOXING_TECHNIQUES[number]


def send_to_slack(message: str) -> None:
    webhook_url = os.environ["SLACK_WEBHOOK_URL"]
    response = requests.post(
        webhook_url,
        json={"text": message},
        timeout=10,
    )
    response.raise_for_status()


if __name__ == "__main__":
    number, technique = get_random_technique()
    message = f"🥊 Daily Kickboxing Technique #{number}: {technique}"
    send_to_slack(message)
    print("Sent:", message)
