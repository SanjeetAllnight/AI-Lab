identify(S1, S2, S3, S4, iron) :-
    S1 = fatigue,
    S2 = pale_skin,
    S3 = dizziness,
    S4 = weakness.

identify(S1, S2, S3, S4, iron) :-
    S1 = fatigue,
    S2 = hair_loss,
    S3 = breathlessness,
    S4 = dizziness.

identify(S1, S2, S3, S4, iron) :-
    S1 = fatigue,
    S2 = pale_skin,
    S3 = hair_loss,
    S4 = weakness.

identify(S1, S2, S3, S4, vitamin_d) :-
    S1 = bone_pain,
    S2 = weak_bones,
    S3 = muscle_weakness,
    S4 = fatigue.

identify(S1, S2, S3, S4, vitamin_d) :-
    S1 = bone_pain,
    S2 = fractures,
    S3 = muscle_pain,
    S4 = fatigue.

identify(S1, S2, S3, S4, vitamin_d) :-
    S1 = weak_bones,
    S2 = bone_pain,
    S3 = cramps,
    S4 = weakness.

identify(S1, S2, S3, S4, vitamin_c) :-
    S1 = bleeding_gums,
    S2 = slow_healing,
    S3 = bruising,
    S4 = joint_pain.

identify(S1, S2, S3, S4, vitamin_c) :-
    S1 = bleeding_gums,
    S2 = bruising,
    S3 = dry_skin,
    S4 = fatigue.

identify(S1, S2, S3, S4, vitamin_c) :-
    S1 = bleeding_gums,
    S2 = slow_healing,
    S3 = joint_pain,
    S4 = fatigue.

identify(S1, S2, S3, S4, vitamin_b12) :-
    S1 = numbness,
    S2 = tingling,
    S3 = weakness,
    S4 = fatigue.

identify(S1, S2, S3, S4, vitamin_b12) :-
    S1 = numbness,
    S2 = memory_loss,
    S3 = balance_problem,
    S4 = fatigue.

identify(S1, S2, S3, S4, vitamin_b12) :-
    S1 = numbness,
    S2 = tingling,
    S3 = memory_loss,
    S4 = weakness.

start2 :-
    write('Enter first symptom: '),
    read(S1),
    write('Enter second symptom: '),
    read(S2),
    write('Enter third symptom: '),
    read(S3),
    write('Enter fourth symptom: '),
    read(S4),
    identify(S1, S2, S3, S4, Vitamin),
    write('Possible nutritional deficiency: '),
    write(Vitamin).