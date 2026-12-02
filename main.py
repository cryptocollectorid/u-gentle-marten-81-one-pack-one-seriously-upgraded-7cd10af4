#!/usr/bin/env python3
"""One Pack, One Seriously Upgraded Bowl.

Writes the complete upgraded instant-noodle recipe to /output/entry.txt.
One single pack of instant noodles, upgraded with exact amounts, timed
steps, two variations and three tips. No network, no secrets, stdlib only.
"""

import os

RECIPE = """One Pack, One Seriously Upgraded Bowl

Broth boost: 1 tsp soy sauce, 1 tsp sesame oil, 1/2 tsp chilli crisp, 1 tsp peanut butter, juice of 1/2 lime. Protein: 2 rashers bacon, chopped. Veg: 4 spring onions, sliced; 40 g spinach. Egg: 1 egg. Toppings: 1 tsp sesame seeds, chilli flakes.

1. Boil 500 ml water, 2 min on high heat; add the noodles, cook 2 min.
2. Whisk broth boost and seasoning sachet in a wide bowl.
3. Fry bacon in a dry pan, medium-high, 3 min, until crisp.
4. Add spinach to the noodle pan for the last 30 seconds.
5. Drain, keeping 100 ml water; toss noodles into the bowl.
6. Top with bacon, spinach, spring onions, seeds, flakes and a fried egg, sunny-side up, 2 min in the bacon fat.

Variations: (1) Prawns: swap bacon for 80 g, fried 2 min. (2) Meat-free: 60 g mushrooms fried in butter.

Tips: (1) Keep some starchy water - it is the sauce. (2) Undercook noodles by 30 seconds; they finish in the hot broth, never soggy. (3) Season last: lime or chilli before more salt.
"""

def main() -> None:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(f"Wrote {path} ({len(RECIPE.encode('utf-8'))} bytes, "
          f"{len(RECIPE)} characters)")

if __name__ == "__main__":
    main()
