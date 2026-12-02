"""Midnight Churro Toast: writes the recipe to /output/entry.txt."""

RECIPE = (
    "Midnight Churro Toast. 1 slice bread, butter, sugar, cinnamon, "
    "condensed milk. Melt butter in a pan and fry the bread golden on "
    "both sides. Toss hot in cinnamon sugar so it crackles onto every "
    "edge. Drizzle condensed milk over the top. Crunchy, buttery, "
    "sticky-sweet \u2014 a churro that took 3 minutes and one pan."
)

# The gate requires 1-600 characters of UTF-8 text: fail loudly if the
# recipe ever drifts out of range instead of submitting an invalid entry.
assert 1 <= len(RECIPE) <= 600, "recipe must be 1-600 characters"

with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(RECIPE)
