exercise(Goal, Level, Stamina, Limitation, walking) :-
    Goal = weight_loss,
    Level = beginner,
    Stamina = low,
    Limitation = no.

exercise(Goal, Level, Stamina, Limitation, jogging) :-
    Goal = weight_loss,
    Level = intermediate,
    Stamina = moderate,
    Limitation = no.

exercise(Goal, Level, Stamina, Limitation, running) :-
    Goal = weight_loss,
    Level = advanced,
    Stamina = high,
    Limitation = no.

exercise(Goal, Level, Stamina, Limitation, bodyweight_exercises) :-
    Goal = muscle_gain,
    Level = beginner,
    Stamina = low,
    Limitation = no.

exercise(Goal, Level, Stamina, Limitation, resistance_training) :-
    Goal = muscle_gain,
    Level = intermediate,
    Stamina = moderate,
    Limitation = no.

exercise(Goal, Level, Stamina, Limitation, weight_training) :-
    Goal = muscle_gain,
    Level = advanced,
    Stamina = high,
    Limitation = no.

exercise(Goal, Level, Stamina, Limitation, stretching) :-
    Goal = flexibility,
    Level = beginner,
    Stamina = low,
    Limitation = no.

exercise(Goal, Level, Stamina, Limitation, yoga) :-
    Goal = flexibility,
    Level = intermediate,
    Stamina = moderate,
    Limitation = no.

exercise(Goal, Level, Stamina, Limitation, advanced_yoga) :-
    Goal = flexibility,
    Level = advanced,
    Stamina = high,
    Limitation = no.

exercise(Goal, Level, Stamina, Limitation, brisk_walking) :-
    Goal = general_fitness,
    Level = beginner,
    Stamina = low,
    Limitation = no.

exercise(Goal, Level, Stamina, Limitation, cycling) :-
    Goal = general_fitness,
    Level = intermediate,
    Stamina = moderate,
    Limitation = no.

exercise(Goal, Level, Stamina, Limitation, swimming) :-
    Goal = general_fitness,
    Level = advanced,
    Stamina = high,
    Limitation = no.

start3 :-
    write('Enter fitness goal (weight_loss/muscle_gain/flexibility/general_fitness): '),
    read(Goal),
    write('Enter fitness level (beginner/intermediate/advanced): '),
    read(Level),
    write('Enter stamina (low/moderate/high): '),
    read(Stamina),
    write('Do you have physical limitations? (yes/no): '),
    read(Limitation),
    exercise(Goal, Level, Stamina, Limitation, Activity),
    write('Recommended exercise: '),
    write(Activity).