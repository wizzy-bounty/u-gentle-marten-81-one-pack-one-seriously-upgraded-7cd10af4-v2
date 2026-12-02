import os

TEXT = """One-Pack Dan Dan Peanut Noodles
Need: 1 pack noodles (85g) + seasoning; sauce: 1 tbsp peanut butter, 1 tsp soy sauce, 1 tsp rice vinegar, 1 tsp chilli oil, 1/2 tsp sugar; protein: 80g minced pork; veg: 60g cucumber sticks, 30g sprouts; egg: 1 egg; toppings: 1 tbsp crushed peanuts, 1 sliced spring onion, 1/2 tsp sesame.
1) Pan, medium-high heat: fry pork 4 min until crisp-edged; fry egg in same pan 2 min. Set aside.
2) Boil 500ml water; cook noodles 2.5 min, sprouts in for final 30 sec. Save 3 tbsp water, drain.
3) Bowl: stir sauce, half the seasoning and hot water until glossy.
4) Toss noodles and sprouts in sauce 30 sec; top with pork, egg, cucumber, peanuts, spring onion, sesame. Serve now.
Variations: swap pork for 80g minced chicken; or 60g crumbled tofu plus 1 tsp soy sauce.
Tips: undercook noodles 30 sec to finish in sauce; add water 1 tbsp at a time so sauce coats, not pools; vinegar balances peanut richness, cucumber and peanuts last for crunch — rich, balanced, never soggy."""


def resolve_output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def resolve_output_path(output_dir):
    return os.path.join(output_dir, "entry.txt")


def write_entry():
    output_dir = resolve_output_dir()
    os.makedirs(output_dir, exist_ok=True)
    assert 1 <= len(TEXT) <= 1000
    assert TEXT.strip()
    with open(resolve_output_path(output_dir), "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    write_entry()
