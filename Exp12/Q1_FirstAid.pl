recommend(Injury, Severity, S1, S2, Advice) :-
    Injury = cut,
    Severity = mild,
    S1 = bleeding,
    S2 = small,
    Advice = clean_and_cover_wound.

recommend(Injury, Severity, S1, S2, Advice) :-
    Injury = cut,
    Severity = severe,
    S1 = heavy_bleeding,
    S2 = deep,
    Advice = apply_pressure_and_seek_medical_help.

recommend(Injury, Severity, S1, S2, Advice) :-
    Injury = cut,
    Severity = moderate,
    S1 = redness,
    S2 = swelling,
    Advice = clean_wound_and_seek_medical_advice.

recommend(Injury, Severity, S1, S2, Advice) :-
    Injury = burn,
    Severity = mild,
    S1 = redness,
    S2 = small,
    Advice = cool_with_running_water.

recommend(Injury, Severity, S1, S2, Advice) :-
    Injury = burn,
    Severity = moderate,
    S1 = blisters,
    S2 = small,
    Advice = cool_with_water_and_seek_medical_help.

recommend(Injury, Severity, S1, S2, Advice) :-
    Injury = burn,
    Severity = severe,
    S1 = large_area,
    S2 = deep_damage,
    Advice = seek_emergency_medical_help.

recommend(Injury, Severity, S1, S2, Advice) :-
    Injury = sprain,
    Severity = mild,
    S1 = slight_swelling,
    S2 = walking,
    Advice = rest_and_apply_ice.

recommend(Injury, Severity, S1, S2, Advice) :-
    Injury = sprain,
    Severity = moderate,
    S1 = swelling,
    S2 = pain,
    Advice = support_joint_and_seek_medical_advice.

recommend(Injury, Severity, S1, S2, Advice) :-
    Injury = sprain,
    Severity = severe,
    S1 = deformity,
    S2 = unable_walk,
    Advice = immobilize_and_seek_emergency_help.

recommend(Injury, Severity, S1, S2, Advice) :-
    Injury = fever,
    Severity = mild,
    S1 = low_fever,
    S2 = no_symptoms,
    Advice = rest_and_drink_fluids.

recommend(Injury, Severity, S1, S2, Advice) :-
    Injury = fever,
    Severity = moderate,
    S1 = body_pain,
    S2 = headache,
    Advice = rest_and_consult_doctor.

recommend(Injury, Severity, S1, S2, Advice) :-
    Injury = fever,
    Severity = severe,
    S1 = breathing_problem,
    S2 = confusion,
    Advice = seek_emergency_medical_help.

start1 :-
    write('Enter injury (cut/burn/sprain/fever): '),
    read(Injury),
    write('Enter severity (mild/moderate/severe): '),
    read(Severity),
    write('Enter first symptom: '),
    read(S1),
    write('Enter second symptom: '),
    read(S2),
    recommend(Injury, Severity, S1, S2, Advice),
    write('First aid recommendation: '),
    write(Advice).