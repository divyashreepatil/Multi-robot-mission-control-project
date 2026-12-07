allowed_transitions = {
    "CREATED": ["ASSIGNED", "CANCELLED", "FAILED"],
    "ASSIGNED": ["TO_PICKUP", "CANCELLED", "FAILED"],
    "TO_PICKUP": ["LOADING", "CANCELLED", "FAILED"],
    "LOADING": ["TO_DROP", "CANCELLED", "FAILED"],
    "TO_DROP": ["COMPLETED", "CANCELLED", "FAILED"],
    "COMPLETED": [],
    "FAILED": [],
    "CANCELLED": []
}


def sort_missions(missions):
    return sorted(missions, key=lambda x: (x["priority"], x["time"]))


def update_state(mission, new_state):
    current_state = mission["state"]

    if new_state in allowed_transitions.get(current_state, []):
        mission["state"] = new_state
        return True

    return False
