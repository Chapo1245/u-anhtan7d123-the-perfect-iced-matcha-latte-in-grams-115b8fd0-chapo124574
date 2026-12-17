import os

RECIPE = """Iced Matcha Latte
4g ceremonial matcha, 60g water (75°C), 150g cold whole milk, 10g honey, 80g ice.
1. Sift matcha into a bowl; add water and whisk fast in a W motion for 20 seconds until frothy. Stir in honey while warm so it dissolves.
2. Fill a glass with ice, pour in milk.
3. Pour matcha slowly over a spoon onto the milk for a clean green layer; stir to drink.
Tip: 75°C water, never boiling—hotter makes matcha bitter."""


def main():
    assert 1 <= len(RECIPE) <= 500
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(RECIPE)


if __name__ == "__main__":
    main()
