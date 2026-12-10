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

Allowed categories: `strength`, `cardio`, `flexibility`, `balance`, `other`.
## Installation
You need Python 3, Git, and Pipenv.
1. Clone the repo and enter it:
   ```
   git clone git@github.com:YOUR-USERNAME/YOUR-REPO-NAME.git
   cd YOUR-REPO-NAME
   ```
2. Install the packages and open the virtual environment:
   ```
   pipenv install
   pipenv shell
   ```
3. Go into the server folder and set up the database:
   ```
   cd server
   export FLASK_APP=app.py
   flask db upgrade
   ```
4. Add the example data (safe to run again at any time, it resets the data):
   ```
   python seed.py
   ```

## Running the app

From the `server` folder, with the virtual environment active:

```
flask run -p 5555
```
or `python app.py`. The API is at `http://127.0.0.1:5555`.


| Method | URL | What it does |
|---|---|---|
| GET | `/workouts` | List all workouts |
| GET | `/workouts/<id>` | Show one workout with its exercises, including reps/sets/duration |
| POST | `/workouts` | Create a workout |
| DELETE | `/workouts/<id>` | Delete a workout and its WorkoutExercises |
| GET | `/exercises` | List all exercises |
| GET | `/exercises/<id>` | Show one exercise and the workouts it appears in |
| POST | `/exercises` | Create an exercise |
| DELETE | `/exercises/<id>` | Delete an exercise and its WorkoutExercises |
| POST | `/workouts/<workout_id>/exercises/<exercise_id>/workout_exercises` | Add an exercise to a workout with reps/sets/duration |
Create an exercise:
```json
{ "name": "push-up", "category": "strength", "equipment_needed": false }
```

Add an exercise to a workout:
```json
{ "reps": 10, "sets": 3 }
```
or
```json
{ "duration_seconds": 60 }
```
### Status codes

- `200` success, `201` created, `204` deleted
- `400` bad data (response includes what was wrong)
- `404` workout or exercise not found

### Try it with curl

```
curl http://127.0.0.1:5555/workouts
```
