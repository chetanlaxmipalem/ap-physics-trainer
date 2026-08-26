import random

def kinematics_problem():
    v0 = random.randint(2, 20)      # starting speed, m/s
    a = random.randint(1, 5)       # acceleration, m/s^2
    t = random.randint(2, 10)      # time, s
    answer = v0 * t + 0.5 * a * t**2
    question = f"A car moving at {v0} m/s accelerates at {a} m/s^2 for {t} s. How far does it travel, in meters?"
    return question, answer

def ask(question, answer):
    print(question)
    guess = float(input("Your answer (meters): "))
    correct = abs(guess - answer) <= 0.5
    if correct:
        print("Correct!\n")
    else:
        print(f"Not quite. The answer was {answer:.1f} m.\n")
    return correct

def practice(rounds):
    score = 0
    for i in range(rounds):
        print(f"--- Question {i + 1} of {rounds} ---")
        question, answer = kinematics_problem()
        if ask(question, answer):
            score += 1
    print(f"Score: {score}/{rounds}")

if __name__ == "__main__":
    practice(5)
