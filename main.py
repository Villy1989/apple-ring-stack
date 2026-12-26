import os
from pathlib import Path

recipe = (
    "Fold 1 beaten egg and 180 ml milk into 150 g flour, 2 tsp baking powder "
    "and a pinch of salt, rest 10 min, ladle over thin apple rings in butter "
    "on medium-low and flip when bubbles pop and stay open."
)
if len(recipe) > 200 or recipe.count(".") != 1 or len(recipe.splitlines()) != 1:
    raise ValueError("The recipe must fit in a single sentence of 200 characters")
target = Path(os.getenv("MAKEFUN_OUTPUT_DIR", "/output"))
target.mkdir(exist_ok=True, parents=True)
(target / "entry.txt").write_text(recipe, encoding="utf-8")
