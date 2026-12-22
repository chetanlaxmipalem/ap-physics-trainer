import random

G = 9.8
LEVELS = {1: "easy", 2: "medium", 3: "hard"}


# Each problem function returns: question, answer, unit, steps

def kinematics_problem(level=1):
    v0 = random.randint(2, 20)
    a = random.randint(1, 5)
    t = random.randint(2, 10)

    if level == 1:
        answer = v0 + a * t
        question = "A car moving at " + str(v0) + " m/s accelerates at " + str(a) + " m/s^2 for " + str(t) + " seconds. What is its final speed?"
        steps = ["Use v = v0 + a*t",
                 "v = " + str(v0) + " + " + str(a) + " * " + str(t)]
        return question, answer, "m/s", steps

    if level == 2:
        answer = v0 * t + 0.5 * a * t**2
        question = "A car moving at " + str(v0) + " m/s accelerates at " + str(a) + " m/s^2 for " + str(t) + " seconds. How far does it travel?"
        steps = ["Use d = v0*t + 0.5*a*t^2",
                 "d = " + str(v0) + "*" + str(t) + " + 0.5*" + str(a) + "*" + str(t) + "^2"]
        return question, answer, "m", steps

    answer = v0**2 / (2 * a)
    question = "A car moving at " + str(v0) + " m/s brakes at " + str(a) + " m/s^2 until it stops. How far does it travel?"
    steps = ["Time isn't given, so use v^2 = v0^2 - 2*a*d with v = 0",
             "d = v0^2 / (2*a) = " + str(v0) + "^2 / (2*" + str(a) + ")"]
    return question, answer, "m", steps


def projectile_problem(level=1):
    velocity = random.randint(5, 20)
    height = random.randint(5, 30)
    time = (2 * height / G) ** 0.5
    start = "A ball is launched horizontally at " + str(velocity) + " m/s from a height of " + str(height) + " meters. "
    time_steps = ["Vertical motion sets the time: h = 0.5*g*t^2",
                  "t = sqrt(2*" + str(height) + " / 9.8) = " + str(round(time, 3)) + " s"]

    if level == 1:
        return start + "How long is it in the air?", time, "s", time_steps

    if level == 2:
        answer = velocity * time
        steps = time_steps + ["Horizontal speed never changes: d = " + str(velocity) + " * " + str(round(time, 3))]
        return start + "How far does it travel horizontally before hitting the ground?", answer, "m", steps

    vy = G * time
    answer = (velocity**2 + vy**2) ** 0.5
    steps = time_steps + ["Vertical speed at the ground: vy = 9.8*t = " + str(round(vy, 3)) + " m/s",
                          "Combine both: v = sqrt(" + str(velocity) + "^2 + " + str(round(vy, 3)) + "^2)"]
    return start + "How fast is it moving when it hits the ground?", answer, "m/s", steps


# Add a new unit by writing a function like the ones above and listing it here.
TOPICS = {"kinematics": kinematics_problem, "projectile": projectile_problem}


def read_answer(text):
    """Split '12.5 m/s' into 12.5 and 'm/s'. Returns None if there's no number."""
    parts = text.strip().split(maxsplit=1)
    try:
        number = float(parts[0])
    except (IndexError, ValueError):
        return None
    if number != number or number in (float("inf"), float("-inf")):
        return None
    unit = parts[1].replace(" ", "").lower() if len(parts) == 2 else ""
    return number, unit


def check(text, answer, unit):
    """Return 'correct', 'wrong number', 'wrong unit' or 'not a number'."""
    result = read_answer(text)
    if result is None:
        return "not a number"
    number, given_unit = result
    # Within 2% is right, so rounding is fine for small and large answers.
    if abs(number - answer) > abs(answer) * 0.02:
        return "wrong number"
    if given_unit != unit:
        return "wrong unit"
    return "correct"


def ask(problem, show_steps=True):
    question, answer, unit, steps = problem
    print("\n" + question)
    result = "not a number"
    while result == "not a number":
        result = check(input("Your answer with its unit (like 12.5 m): "), answer, unit)
        if result == "not a number":
            print("Start with a number, then a space and the unit.")

    if show_steps:
        print(result.capitalize() + ".")
        if result != "correct":
            for step in steps:
                print("  " + step)
            print("  Answer: " + str(round(answer, 2)) + " " + unit)
    return result == "correct"


def practice(rounds, topic="mixed", level=1, test_mode=False):
    counter = 0
    missed = []

    for i in range(rounds):
        name = random.choice(list(TOPICS)) if topic == "mixed" else topic
        problem = TOPICS[name](level)
        if ask(problem, show_steps=not test_mode):
            counter = counter + 1
        else:
            missed.append(problem)

    print("\n" + str(counter), "out of", rounds)
    if test_mode:
        for question, answer, unit, steps in missed:
            print("\nMissed: " + question)
            for step in steps:
                print("  " + step)
            print("  Answer: " + str(round(answer, 2)) + " " + unit)
    return counter


def choose(prompt, options):
    while True:
        choice = input(prompt + " (" + "/".join(options) + "): ").strip().lower()
        if choice in options:
            return choice
        print("Please pick one from the list.")


def main():
    topic = choose("Topic", list(TOPICS) + ["mixed"])
    level = int(choose("Level: 1 easy, 2 medium, 3 hard", ["1", "2", "3"]))
    mode = choose("Mode: practice shows steps right away, test waits until the end", ["practice", "test"])
    practice(10 if mode == "test" else 5, topic, level, mode == "test")


if __name__ == "__main__":
    main()
