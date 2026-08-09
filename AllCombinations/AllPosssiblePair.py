from itertools import combinations    # ye python ke built-in module itertools see combinatioons function import krta hai.
letters=['L','A','v','k','u','s','h']
print("The all possible char with 2 at a time is:",list(combinations(letters,2)))   # in combination we pass letter and no.of element pair.
print("The allpossible char with 4 at a time is :",list(combinations(letters,4)))
print("The all possible char with 1 at a time is:",list(combinations(letters,1)))
print("The allpossible char with 3 at a time is :",list(combinations(letters,3)))