

banana(on_box).
monkey(at_floor).
box(at_floor).

can_get_banana :-
    monkey(at_floor),
    box(at_floor),
    banana(on_box),
    write('Monkey climbs the box and gets the banana!').
