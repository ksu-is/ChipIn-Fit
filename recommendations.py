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

def get_meal_recommendation(energy, stress):
    if stress >= 7:
        return (
            "Quick Comfort & Protein: Scrambled eggs on sourdough toast with "
            "a side of fruit—takes 5 minutes and keeps digestion easy."
        )
    elif energy <= 4:
        return (
            "Fast Energy Boost: Blended oats with protein powder, peanut butter, "
            "and a banana for quick, budget-friendly carbs."
        )
    else:
        return (
            "Balanced Fuel: Ground beef or chicken over white jasmine rice with "
            "frozen mixed veggies—high protein, low cost, easy prep."
        )


def get_motivation_tip(stress):
    if stress >= 8:
        return "High stress today: take 5 slow breaths and just aim to show up. Consistency beats perfection."
    elif stress >= 5:
        return "Moderate stress: use your workout to burn off mental tension and reset your head."
    else:
        return "Low stress: great day to push your focus and build momentum for the week."