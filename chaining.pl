fact(a).
fact(b).
rule(c) :- fact(a), fact(b).
rule(d) :- fact(c).
forward :-
    rule(X),          
    \+ fact(X),        
    write('New fact added: '), write(X), nl,
    forward.           
forward.               
show_facts :-
    fact(X),
    write(X), nl,
    fail.
show_facts.
