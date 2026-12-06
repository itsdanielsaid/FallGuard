"""Exercise an alert timer with synthetic, timestamped posture observations."""


def alert_times(observations, delay=3):
    """Return the first qualifying timestamp in each continuous down episode."""
    down_since = None
    alerted = False
    alerts = []
    for second, posture in observations:
        if posture != "down":
            down_since = None
            alerted = False
            continue
        if down_since is None:
            down_since = second
        if not alerted and second - down_since >= delay:
            alerts.append(second)
            alerted = True
    return alerts


if __name__ == "__main__":
    cases = [
        ("brief low posture", ["upright", "down", "down", "upright"], []),
        ("sustained low posture", ["upright"] + ["down"] * 5, [4]),
        ("tracking interrupted", ["down", "down", "unknown", "down", "down"], []),
    ]
    for name, postures, expected in cases:
        result = alert_times(enumerate(postures))
        assert result == expected, (name, result, expected)
        print(f"{name}: alert timestamps in seconds = {result}")
