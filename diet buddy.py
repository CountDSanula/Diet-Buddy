
import random

# ==========================================
# WEEKLY CALORIE AND DIET PLANNER
# ==========================================

print("\n========================================")
print("       WEEKLY DIET PLANNER")
print("========================================\n")


# ==========================================
# USER INPUT
# ==========================================

def get_number(prompt, minimum, maximum):
    while True:
        try:
            value = float(input(prompt))
            if minimum <= value <= maximum:
                return value
            print(f"Please enter a value between {minimum} and {maximum}.")
        except ValueError:
            print("Please enter a valid number.")


def get_choice(prompt, choices):
    while True:
        value = input(prompt).strip().lower()
        if value in choices:
            return value
        print("Invalid selection. Try again.")


print("Enter your measurements:\n")

units = get_choice(
    "Weight units (kg/lbs): ",
    ["kg", "lbs"]
)

weight = get_number(
    "Weight: ",
    20 if units == "kg" else 44,
    300 if units == "kg" else 660
)

if units == "lbs":
    weight *= 0.45359237

height_units = get_choice(
    "Height units (cm/in): ",
    ["cm", "in"]
)

height = get_number(
    "Height: ",
    100 if height_units == "cm" else 39,
    230 if height_units == "cm" else 91
)

if height_units == "in":
    height *= 2.54

age = get_number("Age: ", 18, 100)

cardio_hours = get_number(
    "Hours of cardio per week: ",
    0,
    40
)

sex = get_choice(
    "Sex for metabolic equation (male/female): ",
    ["male", "female"]
)

print("\nSelect your general daily activity level.")
print("1. Sedentary (mostly sitting)")
print("2. Lightly active (some walking)")
print("3. Moderately active (regular movement)")

activity = get_choice(
    "Choose 1, 2, or 3: ",
    ["1", "2", "3"]
)

activity_factors = {
    "1": 1.20,
    "2": 1.30,
    "3": 1.40
}

activity_factor = activity_factors[activity]


# ==========================================
# CALCULATE BASAL METABOLIC RATE
# ==========================================

# Mifflin-St Jeor equation

if sex == "male":
    bmr = (
        10 * weight +
        6.25 * height -
        5 * age + 5
    )
else:
    bmr = (
        10 * weight +
        6.25 * height -
        5 * age - 161
    )


# ==========================================
# ESTIMATE CARDIO CALORIES
# ==========================================

# Assumes moderate cardio at approximately 6 METs.
# Net calories account for resting energy expenditure.

CARDIO_MET = 6

weekly_cardio_calories = (
    (CARDIO_MET - 1) *
    weight *
    cardio_hours
)

daily_cardio_calories = weekly_cardio_calories / 7

maintenance_calories = (
    bmr * activity_factor +
    daily_cardio_calories
)

maintenance_calories = round(maintenance_calories)


# ==========================================
# DIETARY GOALS
# ==========================================

goals = {
    "Fat Loss": {
        "calories": 0.85,
        "protein": 2.0,
        "fat": 0.28
    },

    "Maintenance": {
        "calories": 1.00,
        "protein": 1.8,
        "fat": 0.30
    },

    "Muscle Gain": {
        "calories": 1.08,
        "protein": 2.0,
        "fat": 0.28
    },

    "Fat Gain": {
        "calories": 1.12,
        "protein": 1.6,
        "fat": 0.30
    }
}


# ==========================================
# MEAL DATABASE
# Calories, protein, carbohydrates, fat
# ==========================================

meals = {

    "Breakfast": [
        ("Oatmeal, Greek yogurt and berries", 450, 30, 65, 10),
        ("Eggs, whole wheat toast and avocado", 500, 27, 45, 23),
        ("Protein smoothie with banana and oats", 420, 35, 55, 9),
        ("Greek yogurt, granola and fruit", 400, 28, 55, 8),
        ("Egg white omelet and potatoes", 430, 35, 48, 10),
        ("Peanut butter oatmeal and milk", 480, 25, 60, 17),
        ("Cottage cheese, fruit and toast", 410, 32, 48, 9)
    ],

    "Lunch": [
        ("Chicken, rice and broccoli", 600, 45, 75, 12),
        ("Turkey sandwich and side salad", 550, 38, 60, 15),
        ("Tuna pasta salad", 580, 42, 65, 14),
        ("Salmon, quinoa and vegetables", 620, 40, 60, 22),
        ("Chicken burrito bowl", 650, 45, 80, 15),
        ("Lean beef and sweet potato", 620, 42, 65, 19),
        ("Turkey and avocado wrap", 570, 38, 58, 17)
    ],

    "Dinner": [
        ("Grilled salmon, rice and asparagus", 650, 42, 65, 22),
        ("Lean beef, potatoes and vegetables", 680, 45, 65, 24),
        ("Chicken pasta with tomato sauce", 650, 48, 75, 14),
        ("Turkey meatballs and rice", 620, 43, 70, 15),
        ("Grilled chicken and quinoa", 600, 48, 60, 14),
        ("Shrimp stir fry with rice", 580, 42, 75, 10),
        ("Lean steak and baked potato", 700, 48, 65, 25)
    ],

    "Snack": [
        ("Protein shake and banana", 250, 25, 30, 3),
        ("Greek yogurt and almonds", 280, 22, 20, 12),
        ("Cottage cheese and berries", 220, 25, 20, 4),
        ("Peanut butter toast", 280, 12, 30, 14),
        ("Protein bar and apple", 270, 20, 35, 7),
        ("Milk and mixed nuts", 300, 15, 20, 18),
        ("Hummus and whole grain crackers", 260, 9, 32, 11)
    ]
}


# ==========================================
# GENERATE WEEKLY MEAL PLAN
# ==========================================

def generate_plan(goal, settings):

    calories = round(
        maintenance_calories * settings["calories"]
    )

    protein = round(
        weight * settings["protein"]
    )

    fat = round(
        calories * settings["fat"] / 9
    )

    carbs = round(
        (calories - protein * 4 - fat * 9) / 4
    )

    # Prevent negative carbohydrate targets
    carbs = max(0, carbs)

    print("\n" + "=" * 55)
    print(f"             {goal.upper()} PLAN")
    print("=" * 55)

    print(f"Daily calories: {calories} kcal")
    print(f"Protein:        {protein} g")
    print(f"Carbohydrates:  {carbs} g")
    print(f"Fat:            {fat} g")

    print("\nWEEKLY MEAL SCHEDULE")
    print("-" * 55)

    days = [
        "Monday", "Tuesday", "Wednesday",
        "Thursday", "Friday", "Saturday", "Sunday"
    ]

    for day_index, day in enumerate(days):

        print(f"\n{day}")
        print("-" * 35)

        selected_meals = []

        for category in [
            "Breakfast", "Lunch", "Dinner", "Snack"
        ]:

            meal = meals[category][day_index]

            selected_meals.append(meal)

        base_calories = sum(
            meal[1] for meal in selected_meals
        )

        # Scale portions to match the daily calorie target
        scale = calories / base_calories

        daily_p = 0
        daily_c = 0
        daily_f = 0

        for category, meal in zip(
            ["Breakfast", "Lunch", "Dinner", "Snack"],
            selected_meals
        ):

            name, kcal, p, c, f = meal

            adjusted_calories = round(kcal * scale)

            daily_p += p * scale
            daily_c += c * scale
            daily_f += f * scale

            print(
                f"{category}: {name} "
                f"({adjusted_calories} kcal)"
            )

        print(
            f"Daily total: approximately {calories} kcal"
        )

        print(
            f"Macros: {round(daily_p)}g protein | "
            f"{round(daily_c)}g carbs | "
            f"{round(daily_f)}g fat"
        )


# ==========================================
# DISPLAY USER INFORMATION
# ==========================================

print("\n\n========================================")
print("       YOUR METABOLIC ESTIMATES")
print("========================================")

print(f"Weight: {weight:.1f} kg")
print(f"Height: {height:.1f} cm")
print(f"Age: {age:.0f}")
print(f"Cardio per week: {cardio_hours:.1f} hours")

print(f"\nEstimated BMR: {round(bmr)} kcal/day")
print(
    f"Estimated maintenance: "
    f"{maintenance_calories} kcal/day"
)

print("\nGenerating all four dietary plans...")


# ==========================================
# GENERATE ALL FOUR PLANS
# ==========================================

for goal, settings in goals.items():
    generate_plan(goal, settings)


print("\n========================================")
print("       ALL PLANS GENERATED")
print("========================================")
