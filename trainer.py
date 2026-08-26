import random

def kinematics_problem():
    v0 = random.randint(2, 20)
    a = random.randint(1, 5)
    t = random.randint(2, 10)
    answer = v0 * t + 0.5 * a * t**2
    question = "A car moving at " + str(v0) + " m/s accelerates at " + str(a) + " m/s^2 for " + str(t) + " s. How far does it travel, in meters?"
    return question, answer

def ask(question, answer):
    print(question)
    guess = float(input("Your answer: "))
    return abs(guess - answer) <= 0.5

def practice(rounds):
    counter = 0
    
    for i in range(rounds):
        question, answer = kinematics_problem()
        if ask(question, answer):
            counter = counter + 1
    
    print(counter, "out of", rounds)

practice(5)
