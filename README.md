# AP Physics Trainer

A command-line Python trainer that makes random AP Physics 1 practice problems and checks your answers.

## Run it

```
python3 trainer.py
```

Pick a topic, a level from 1 to 3, and a mode. Practice mode shows the steps after each miss. Test mode gives 10 questions and shows the steps at the end.

Answers need a unit, like `12.5 m/s`. Anything within 2% counts as right, so rounding is fine.

## Topics so far

- Kinematics: final speed, distance, stopping distance
- Projectiles: time in the air, range, landing speed

To add a unit, write a problem function and list it in `TOPICS`.

## Test it

```
python3 -m unittest
```

## How this was made

Chetan runs this project and built it with AI help. Version 1 had two problem types and a score. Version 2 added levels, worked steps, unit checking, test mode and automated tests.
