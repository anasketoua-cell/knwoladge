% 1. KNOWLEDGE BASE (Specialization & its features)
specialization('Engineering', [mathematics, physics, design, problem_solving, analytical_thinking, technical_skills, logical, practical, hands_on, teamwork]).
specialization('Medicine', [biology, chemistry, healthcare, helping_people, observation, problem_solving, communication, patient, caring, responsible, teamwork, direct_contact]).
specialization('Computer Science', [technology, programming, mathematics, artificial_intelligence, logical_thinking, analytical_thinking, problem_solving, logical, curious, independent, computer_based]).
specialization('Business Administration', [business, management, marketing, finance, leadership, decision_making, communication, ambitious, social, organized, teamwork]).
specialization('Media', [communication, journalism, content_creation, public_speaking, creativity, persuasion, social, confident, expressive, teamwork, public_interaction]).
specialization('Arts & Design', [drawing, design, art, creativity, visual_thinking, innovation, creative, imaginative, independent, creative_environment]).
specialization('Biomedical Engineering', [biology, physics, technology, healthcare, analytical_thinking, technical_skills, problem_solving, logical, curious, research, hands_on]).
specialization('Bioinformatics', [biology, programming, data_analysis, technology, analytical_thinking, logical_thinking, research, curious, logical, independent, computer_based]).
specialization('Digital Marketing', [business, marketing, technology, content_creation, creativity, communication, analytical_thinking, social, ambitious, creative, computer_based, teamwork]).
specialization('Business Information Systems', [business, technology, data_analysis, management, analytical_thinking, problem_solving, technical_skills, logical, organized, computer_based, teamwork]).

% 2. RULES & INFERENCE
:- dynamic user_features/1.

recommend(Spec, Score, Matched) :-
    user_features(UList),
    specialization(Spec, SList),
    intersection(UList, SList, Matched),
    length(Matched, MCount),
    length(SList, SCount),
    Score is round((MCount / SCount) * 10000) / 100.

% 3. MAIN PREDICATE (Assert -> Infer -> Retract)
run(Features, SortedResults) :-
    assert(user_features(Features)),
    findall(Score - Spec - Matched, recommend(Spec, Score, Matched), Results),
    sort(1, @>=, Results, SortedResults),
    retract(user_features(Features)).
