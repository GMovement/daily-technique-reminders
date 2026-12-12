import os
import random
import requests

BJJ_TECHNIQUES = {
    1: "Armbar (Juji Gatame)",
    2: "Triangle Choke",
    3: "Rear Naked Choke",
    4: "Kimura",
    5: "Americana (Keylock)",
    6: "Omoplata",
    7: "Guillotine Choke",
    8: "Cross Collar Choke",
    9: "Ezekiel Choke",
    10: "D'Arce Choke",
    11: "Anaconda Choke",
    12: "Bow and Arrow Choke",
    13: "Heel Hook",
    14: "Kneebar",
    15: "Toe Hold",
    16: "Straight Ankle Lock",
    17: "Wrist Lock",
    18: "Baseball Bat Choke",
    19: "Loop Choke",
    20: "North-South Choke",
    21: "Scissor Sweep",
    22: "Hip Bump Sweep",
    23: "Flower Sweep (Pendulum Sweep)",
    24: "Butterfly Sweep",
    25: "X-Guard Sweep",
    26: "De La Riva Sweep",
    27: "Berimbolo",
    28: "Toreando Pass (Bullfighter Pass)",
    29: "Knee Slice Pass",
    30: "Over-Under Pass",
    31: "Stack Pass",
    32: "Long Step Pass",
    33: "Elbow-Knee Escape (Mount Escape)",
    34: "Upa Escape (Bridge and Roll)",
    35: "Shrimp Escape (Hip Escape)",
    36: "Back Control Escape",
    37: "Closed Guard Break",
    38: "Double Leg Takedown",
    39: "Single Leg Takedown",
    40: "O Goshi (Hip Toss)",
    41: "Arm Drag",
    42: "Snap Down",
    43: "Technical Stand-Up",
    44: "Guard Pull",
    45: "Sprawl",
    46: "Granby Roll",
    47: "Knee on Belly Transition",
    48: "Mount Transition",
    49: "Back Take from Closed Guard",
    50: "Old School Sweep (Half Guard)",
}


def get_random_technique():
    number = random.randint(1, 50)
    return number, BJJ_TECHNIQUES[number]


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
    message = f"🥋 Daily BJJ Technique #{number}: {technique}"
    send_to_slack(message)
    print("Sent:", message)
