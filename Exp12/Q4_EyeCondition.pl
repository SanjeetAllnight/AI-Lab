identify(S1, S2, S3, S4, conjunctivitis) :-
    S1 = redness,
    S2 = itching,
    S3 = watery_eyes,
    S4 = discharge.

identify(S1, S2, S3, S4, conjunctivitis) :-
    S1 = redness,
    S2 = swelling,
    S3 = discharge,
    S4 = irritation.

identify(S1, S2, S3, S4, conjunctivitis) :-
    S1 = itching,
    S2 = watery_eyes,
    S3 = burning,
    S4 = redness.

identify(S1, S2, S3, S4, dry_eye) :-
    S1 = dryness,
    S2 = burning,
    S3 = irritation,
    S4 = gritty_feeling.

identify(S1, S2, S3, S4, dry_eye) :-
    S1 = dryness,
    S2 = redness,
    S3 = blurry_vision,
    S4 = burning.

identify(S1, S2, S3, S4, dry_eye) :-
    S1 = dryness,
    S2 = eye_strain,
    S3 = gritty_feeling,
    S4 = irritation.

identify(S1, S2, S3, S4, cataract) :-
    S1 = cloudy_vision,
    S2 = blurred_vision,
    S3 = glare,
    S4 = poor_night_vision.

identify(S1, S2, S3, S4, cataract) :-
    S1 = cloudy_vision,
    S2 = faded_colors,
    S3 = glare,
    S4 = blurred_vision.

identify(S1, S2, S3, S4, cataract) :-
    S1 = poor_night_vision,
    S2 = faded_colors,
    S3 = cloudy_vision,
    S4 = difficulty_reading.

identify(S1, S2, S3, S4, eye_allergy) :-
    S1 = itching,
    S2 = redness,
    S3 = watery_eyes,
    S4 = sneezing.

identify(S1, S2, S3, S4, eye_allergy) :-
    S1 = itching,
    S2 = swelling,
    S3 = redness,
    S4 = burning.

identify(S1, S2, S3, S4, eye_allergy) :-
    S1 = watery_eyes,
    S2 = itching,
    S3 = irritation,
    S4 = sneezing.

start4 :-
    write('Enter first symptom: '),
    read(S1),
    write('Enter second symptom: '),
    read(S2),
    write('Enter third symptom: '),
    read(S3),
    write('Enter fourth symptom: '),
    read(S4),
    identify(S1, S2, S3, S4, Condition),
    write('Possible eye condition: '),
    write(Condition).