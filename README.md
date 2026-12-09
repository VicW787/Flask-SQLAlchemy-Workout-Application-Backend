# Flask-SQLAlchemy-Workout-Application-Backend

## Workout Tracker API

A backend API for a workout tracking app used by personal trainers, built with Flask, SQLAlchemy, and Marshmallow.

## Description 
Trainers can create **workouts** and reusable **exercises**, then attach exercises to workouts with the number of reps, sets, or the duration. The same exercise (for example "Squat") can be used in many workouts.

How the data fits together:

- A **Workout** has many **WorkoutExercises**
- An **Exercise** has many **WorkoutExercises**
- **WorkoutExercise** is the join table. It belongs to one workout and one exercise, and stores `reps`, `sets`, and `duration_seconds`
- A workout has many exercises (and an exercise has many workouts) *through* WorkoutExercises

### Project structure

```
server/

  app.py        routes (the API endpoints)

  models.py     database tables, relationships, constraints, model validations

  schemas.py        Marshmallow schemas for serializing output and validating input

  seed.py       resets the database and adds example data
```

### Validations

| Level | Where | Examples |
|---|---|---|
| Table constraints | `models.py` (`__table_args__`, `unique`, `nullable`) | exercise name unique and not empty, `duration_minutes > 0`, reps/sets/duration > 0 |
| Model validations | `models.py` (`@validates`) | name not blank, category must be in the allowed list, duration must be a positive whole number |
| Schema validations | `schemas.py` | date must be `YYYY-MM-DD`, duration 1-600 minutes, category must be in the list, a workout exercise needs reps, sets, or duration |
