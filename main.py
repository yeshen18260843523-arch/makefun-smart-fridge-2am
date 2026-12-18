"""Dispatch from a smart fridge that has seen one 'glass of water' too many."""

import os

visit_count = "fourth"
clock_reading = "2:07 a.m."
alibi = "'water'"
endangered_dish = "leftover lasagna"


def group_chat_alert() -> str:
    # The fridge reports like a concerned relative, not an appliance.
    return (
        f"Family update, {clock_reading}: this is his {visit_count} visit for {alibi} — "
        f"the {endangered_dish} has requested witness protection."
    )


def deliver(message: str) -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(message)
    print(message)


if __name__ == "__main__":
    alert = group_chat_alert()
    assert len(alert) <= 160 and "fourth visit" in alert and alert.endswith("protection.")
    deliver(alert)
