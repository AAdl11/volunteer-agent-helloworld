# Mock volunteer-matching agent.
# Why a flat script with no deps: this is a hello-world harness meant to be
# read top-to-bottom and run anywhere, so external libraries would only add
# friction without adding clarity to the matching logic.


def check_distance(zipcode):
    # Why a hard-coded table instead of a geocoding call: keeps the demo
    # offline and deterministic so the test outcome can be reasoned about
    # without depending on network state.
    distances_km = {
        "94124": 0.5,   # Hunters Point itself — included so the anchor is visible.
        "94110": 6.0,   # Mission District; close enough to assign in-person roles.
        "94103": 7.5,
        "94117": 9.0,
        "94612": 14.0,  # Across the bay; treated as "far" by downstream logic.
    }
    # Why a generous fallback: an unknown zip should not silently masquerade
    # as nearby and trigger an in-person dispatch.
    return distances_km.get(zipcode, 25.0)


def match_role(age, description):
    # Why lowercase the free-text input here rather than at the call site:
    # role matching is the only consumer of `description`, so normalising
    # at the boundary keeps the rest of the pipeline unaware of casing.
    text = description.lower()

    # Why age 60 as the cutoff for low-energy → Home Visit Care:
    # the program pairs older volunteers with seated companionship work
    # so they are not asked to do physically demanding tasks.
    if age >= 60 and ("low energy" in text or "tired" in text or "limited mobility" in text):
        return "Home Visit Care"

    if "outdoor" in text or "active" in text:
        return "Park Cleanup"

    if "kids" in text or "tutor" in text or "teach" in text:
        return "After-School Tutoring"

    # Why a generic default rather than refusing to match: the agent's job
    # is to suggest *something* the coordinator can review, not to gatekeep.
    return "General Support"


def compose_recommendation(role, distance):
    # Why 10 km as the in-person threshold: roughly the radius within which
    # volunteers in past cohorts reliably showed up; beyond that, attrition
    # spikes and remote alternatives are preferred.
    if distance <= 10.0:
        next_action = f"Dispatch volunteer to on-site {role} shift."
        reason = (
            f"Volunteer is {distance} km from Hunters Point, within the "
            f"in-person radius, so {role} can be performed locally."
        )
    else:
        next_action = f"Offer remote-equivalent of {role} or refer to a closer site."
        reason = (
            f"Volunteer is {distance} km from Hunters Point, outside the "
            f"in-person radius, so a remote or alternate-site match is safer."
        )

    return {"role": role, "reason": reason, "next_action": next_action}


def run_agent(age, zip, description):
    # Why print reasoning before each call rather than after: the trace is
    # meant to mirror an agent's "think → act" loop so a reader can follow
    # the decision live, not reconstruct it from results.

    print(f"[trace] About to call check_distance({zip!r}) — need physical "
          f"distance to decide between in-person and remote roles.")
    distance = check_distance(zip)

    print(f"[trace] About to call match_role(age={age}, description={description!r}) — "
          f"need a role suited to the volunteer's profile before considering logistics.")
    role = match_role(age, description)

    print(f"[trace] About to call compose_recommendation(role={role!r}, "
          f"distance={distance}) — combining role and distance into a "
          f"single actionable recommendation for the coordinator.")
    recommendation = compose_recommendation(role, distance)

    print(f"[result] {recommendation}")
    return recommendation


if __name__ == "__main__":
    # Why this exact case is the smoke test: a 65-year-old with "low energy"
    # in the Mission must produce Home Visit Care; if it doesn't, either the
    # age threshold or the keyword list has regressed.
    result = run_agent(65, "94110", "low energy")
    assert result["role"] == "Home Visit Care", (
        f"Expected Home Visit Care, got {result['role']!r}"
    )
