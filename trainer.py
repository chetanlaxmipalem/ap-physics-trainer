import random

def kinematics_problem():
    v0 = random.randint(2, 20)
    a = random.randint(1, 5)
    t = random.randint(2, 10)

    answer = v0 * t + 0.5 * a * t**2

    question = "A car moving at " + str(v0) + " m/s accelerates at " + str(a) + " m/s^2 for " + str(t) + " seconds. How far does it travel, in meters?"

    return question, answer


def projectile_problem():
    velocity = random.randint(5, 20)
    height = random.randint(5, 30)

    time = (2 * height / 9.8) ** 0.5
    answer = velocity * time

    question = "A ball is launched horizontally at " + str(velocity) + " m/s from a height of " + str(height) + " meters. How far does it travel horizontally before hitting the ground?"

    return question, answer


def ask(question, answer):
    print(question)
    guess = float(input("Your answer: "))

    return abs(guess - answer) <= 0.5


def practice(rounds):
    counter = 0

    for i in range(rounds):

        topic = random.randint(1, 2)

        if topic == 1:
            question, answer = kinematics_problem()
        else:
            question, answer = projectile_problem()

        if ask(question, answer):
            counter = counter + 1

    print(counter, "out of", rounds)


practice(5)
