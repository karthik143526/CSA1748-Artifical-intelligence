
disease(diabetes).
disease(bp).
disease(fever).
disease(obesity).
disease(anaemia).

diet(diabetes, "Avoid sugar, eat wheat chapati, green vegetables, and salads.").
diet(bp, "Reduce salt, eat fruits, oats, vegetables, and drink plenty of water.").
diet(fever, "Eat light food like soup, fruits, rice, and drink warm fluids.").
diet(obesity, "Avoid junk food, eat low-calorie foods, salads, and drink more water.").
diet(anaemia, "Eat iron-rich food like spinach, beetroot, eggs, and dry fruits.").

suggest_diet(Disease, Diet) :-
    diet(Disease, Diet).
