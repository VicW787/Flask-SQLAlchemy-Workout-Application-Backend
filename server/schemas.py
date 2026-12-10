from marshmallow import Schema, fields, validate, validates_schema, ValidationError

from models import CATEGORIES


class ExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    name = fields.Str(required=True, validate=validate.Length(min=1, max=100))
    category = fields.Str(required=True, validate=validate.OneOf(CATEGORIES))
    equipment_needed = fields.Bool(load_default=False)


class WorkoutSchema(Schema):
    id = fields.Int(dump_only=True)
    date = fields.Date(required=True)  # expects "YYYY-MM-DD"
    duration_minutes = fields.Int(required=True, validate=validate.Range(min=1, max=600))
    notes = fields.Str(load_default = None, validate=validate.Length(max=500))

class WorkoutExerciseSchema(Schema):
    id = fields.Int(dump_only=True)
    workout_id = fields.Int(dump_only=True)
    exercise_id = fields.Int(dump_only=True)
    reps = fields.Int(load_default=None, validate=validate.Range(min=1))
    sets = fields.Int(load_default=None, validate=validate.Range(min=1))
    duration_seconds = fields.Int(load_default=None, validate=validate.Range(min=1))

    @validates_schema
    def require_some_detail(self, data, **kwargs):

        if data.get("reps") is None and data.get("sets") is None: 
        if data.get("duration_seconds") is None:
        raise Validation_Error(
            "Provide at least one of sets or duration_seconds"
        )

class WorkoutExerciseWithExerciseSchema(WorkoutExerciseSchema):
    exercise = fields.Nested(ExerciseSchema)

class WorkoutExerciseWithWorkoutSchema(WorkoutExerciseSchema):
    workout = fields.Nested(WorkoutSchema)

class WorkoutDetailSchema(WorkoutSchema):
    workout_exercises = fields.Nested(WorkoutExerciseWithExerciseSchema, many=True)

class ExerciseDetailSchema(ExerciseSchema):
    workout_exercises = fields.Nested(WorkoutExerciseWithWorkoutSchema, many=True)
       
