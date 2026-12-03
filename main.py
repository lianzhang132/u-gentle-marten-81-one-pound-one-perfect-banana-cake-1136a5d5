"""One Pound, One Perfect Banana Cake.

Writes the recipe to /output/entry.txt (UTF-8, at most 1000 chars).
"""
import os

RECIPE = """One-Pound Banana Cake - 454 g each of flour, butter, sugar, eggs and very ripe bananas.

Cream 454 g soft butter with 454 g sugar until pale and fluffy, about 4 minutes. Beat in 4 large eggs (about 454 g) one at a time, then 1 tsp vanilla. Mash 454 g very ripe bananas with 2 tbsp lemon juice and fold in. Sift 454 g flour with 1 tsp baking soda and 1/2 tsp salt; fold in gently with 120 ml buttermilk. Pour into a greased 23 cm tin. Bake 50-55 minutes at 175 C until a skewer comes out clean. Cool 15 minutes in the tin, then turn out.

Variations: (1) brown butter with chopped walnuts folded in; (2) a cinnamon-sugar crumble on top before baking.

Tips: (1) Use black-spotted bananas - underripe ones bake dry. (2) Stop folding as soon as the flour disappears, or the crumb turns tough. (3) Start checking at 50 minutes; five extra minutes dry it out.

Serve warm, or cool and wrap: it keeps 3 days, and slices freeze for a month."""

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(RECIPE)
