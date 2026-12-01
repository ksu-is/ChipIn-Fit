def get_workout_recommendation(energy, minutes):
    if energy <= 3 or minutes < 15:
        intensity = "Low Intensity (Recovery)"
        plan = (
            f"{minutes}-minute gentle mobility flow, light stretching, "
            "and a relaxed walk to keep momentum without burning out."
        )
    elif energy <= 7:
        intensity = "Moderate Intensity (Steady)"
        if minutes < 30:
            plan = (
                f"{minutes}-minute bodyweight circuit: 3 rounds of push-ups, "
                "squats, lunges, and planks with 60s rest."
            )
        else:
            plan = (
                f"{minutes}-minute balanced strength & cardio session: "
                "20 mins resistance training + brisk incline walk or cooldown."
            )
    else:
        intensity = "High Intensity (Push Day)"
        if minutes < 30:
            plan = (
                f"{minutes}-minute HIIT finisher: 40s work / 20s rest "
                "alternating burpees, jump squats, mountain climbers, and push-ups."
            )
        else:
            plan = (
                f"{minutes}-minute heavy strength workout: compound lifts "
                "(squat, press, row) with progressive overload + core work."
            )

    return f"[{intensity}] {plan}"