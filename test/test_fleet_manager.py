from fleet_manager.fleet_manager_tasks import sort_missions, update_state


def test_mission_priority_and_time_order():
    missions = [
        {"mission": "M1", "priority": 2, "time": "10:00"},
        {"mission": "M2", "priority": 1, "time": "10:02"},
        {"mission": "M3", "priority": 2, "time": "10:05"},
        {"mission": "M4", "priority": 1, "time": "10:01"}
    ]

    result = sort_missions(missions)

    assert [m["mission"] for m in result] == ["M4", "M2", "M1", "M3"]


def test_valid_state_transition():
    mission = {"mission_id": "M001", "state": "CREATED"}

    assert update_state(mission, "ASSIGNED") is True
    assert mission["state"] == "ASSIGNED"


def test_invalid_state_transition():
    mission = {"mission_id": "M002", "state": "CREATED"}

    assert update_state(mission, "COMPLETED") is False
    assert mission["state"] == "CREATED"


def test_cancellation_transition():
    mission = {"mission_id": "M003", "state": "ASSIGNED"}

    assert update_state(mission, "CANCELLED") is True


def test_failure_transition():
    mission = {"mission_id": "M004", "state": "TO_PICKUP"}

    assert update_state(mission, "FAILED") is True


def test_terminal_state_cannot_transition():
    mission = {"mission_id": "M005", "state": "COMPLETED"}

    assert update_state(mission, "ASSIGNED") is False
