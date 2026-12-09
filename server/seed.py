from app import app
from datetime import date
from models import db, Exercise, Workout, WorkoutExercise


with app.app_context():


    print("Clearing old data..")
    WorkoutExercise.query.delete()
    Workout.query.delete()
    Exercise.query.delete()

    print("Creating exercises...")
    squat = Exercise(name="squat", category="strength", equipment_needed=True)
    pushup = Exercise(name="push-up", category="strength", equipment_needed=False)
    db.session.add_all([squat, pushup])

    print("Creating workouts...")
    leg_day = Workout(date=date(2026, 12, 1), duration_minutes=60, notes="Heavy leg day")
    full_body = Workout(date=date(2026, 12, 5), duration_minutes=45, notes=None)
    db.session.add_all([leg_day, full_body])
    db.session.commit()

    print("Linking exercises to workouts...")
    links = [
        WorkoutExercise(workout_id=leg_day.id, exercise_id=squat.id, reps=8, sets=4),
        WorkoutExercise(workout_id=leg_day.id, exercise_id=plank.id, duration_seconds=60, sets=3)
    ]
    db.session.add_all(links)
    db.session.commit()

    print(Done seeding!)
