import json
import os
import re
import random
import tkinter as tk
from pathlib import Path
from tkinter import ttk, messagebox, filedialog

APP_NAME = "Recipe Studio"
DATA_DIR = Path(os.environ.get("APPDATA", str(Path.home()))) / "RecipeStudio"
DATA_FILE = DATA_DIR / "recipes.json"

# Starter cookbook: recipes are editable and saved locally after the first run.
STARTER_RECIPES = [
    {
        "id": "it_spaghetti_pomodoro", "name": "Spaghetti al Pomodoro", "country": "Italy", "flag": "🇮🇹",
        "category": "Main course", "prep": 10, "cook": 20, "servings": 4, "difficulty": "Easy",
        "description": "A simple Italian pasta with tomato, garlic and fresh basil.",
        "ingredients": [
            {"amount": 400, "unit": "g", "name": "spaghetti"},
            {"amount": 2, "unit": "tbsp", "name": "olive oil"},
            {"amount": 2, "unit": "cloves", "name": "garlic, finely sliced"},
            {"amount": 400, "unit": "g", "name": "chopped tomatoes"},
            {"amount": 1, "unit": "handful", "name": "fresh basil leaves"},
            {"amount": None, "unit": "", "name": "salt and black pepper to taste"},
            {"amount": 40, "unit": "g", "name": "grated Parmesan (optional)"},
        ],
        "steps": ["Bring a large pot of salted water to a boil.", "Cook the spaghetti according to the packet instructions until al dente. Save a little pasta water before draining.", "While the pasta cooks, warm the olive oil in a pan over medium-low heat. Add the garlic and cook briefly without browning it.", "Add the chopped tomatoes. Simmer for 12–15 minutes, stirring now and then.", "Stir in the basil. Add the drained spaghetti and a splash of pasta water, then toss until coated.", "Season to taste and serve with Parmesan if you like."],
    },
    {
        "id": "it_risotto", "name": "Risotto alla Milanese", "country": "Italy", "flag": "🇮🇹",
        "category": "Main course", "prep": 10, "cook": 30, "servings": 4, "difficulty": "Medium",
        "description": "Creamy saffron risotto from Milan, finished with butter and cheese.",
        "ingredients": [
            {"amount": 320, "unit": "g", "name": "Arborio or Carnaroli rice"},
            {"amount": 1, "unit": "small", "name": "onion, finely chopped"},
            {"amount": 1, "unit": "tbsp", "name": "olive oil"},
            {"amount": 30, "unit": "g", "name": "butter, plus a little extra to finish"},
            {"amount": 900, "unit": "ml", "name": "warm vegetable stock"},
            {"amount": 1, "unit": "pinch", "name": "saffron threads"},
            {"amount": 50, "unit": "g", "name": "grated Parmesan"},
            {"amount": None, "unit": "", "name": "salt and black pepper to taste"},
        ],
        "steps": ["Warm the vegetable stock in a saucepan. Add the saffron and let it infuse.", "In a second pan, gently cook the onion in olive oil and butter until soft.", "Add the rice and stir for about one minute so the grains are coated.", "Add warm stock one ladle at a time, stirring often. Let each addition absorb before adding more.", "Continue for about 18–20 minutes, until the rice is creamy and tender but still has a slight bite.", "Turn off the heat. Stir in Parmesan and a small knob of butter. Season and rest for two minutes before serving."],
    },
    {
        "id": "fr_ratatouille", "name": "Ratatouille", "country": "France", "flag": "🇫🇷",
        "category": "Main course", "prep": 20, "cook": 40, "servings": 4, "difficulty": "Medium",
        "description": "A Provençal vegetable dish with tomato, courgette, aubergine and herbs.",
        "ingredients": [
            {"amount": 1, "unit": "medium", "name": "aubergine, diced"},
            {"amount": 2, "unit": "medium", "name": "courgettes, diced"},
            {"amount": 1, "unit": "", "name": "red bell pepper, diced"},
            {"amount": 1, "unit": "", "name": "yellow bell pepper, diced"},
            {"amount": 1, "unit": "", "name": "onion, chopped"},
            {"amount": 3, "unit": "", "name": "tomatoes, chopped"},
            {"amount": 2, "unit": "tbsp", "name": "olive oil"},
            {"amount": 2, "unit": "cloves", "name": "garlic, minced"},
            {"amount": 1, "unit": "tsp", "name": "dried thyme"},
            {"amount": None, "unit": "", "name": "salt and pepper to taste"},
        ],
        "steps": ["Prepare all vegetables and keep them in separate piles.", "Heat half the olive oil in a large pan. Cook the aubergine until lightly browned, then remove it.", "Add the remaining oil and cook the courgettes and peppers until just softened. Remove them too.", "Cook the onion until soft. Add garlic and thyme and stir for 30 seconds.", "Add the tomatoes and return all the vegetables to the pan. Season lightly.", "Cover and simmer gently for 20–25 minutes, stirring occasionally, until tender. Taste and adjust the seasoning."],
    },
    {
        "id": "fr_crepes", "name": "French Crêpes", "country": "France", "flag": "🇫🇷",
        "category": "Dessert", "prep": 10, "cook": 20, "servings": 4, "difficulty": "Easy",
        "description": "Thin French pancakes that can be served with fruit, lemon or chocolate spread.",
        "ingredients": [
            {"amount": 125, "unit": "g", "name": "plain flour"},
            {"amount": 2, "unit": "", "name": "eggs"},
            {"amount": 300, "unit": "ml", "name": "milk"},
            {"amount": 1, "unit": "tbsp", "name": "melted butter"},
            {"amount": 1, "unit": "tsp", "name": "sugar (optional)"},
            {"amount": 1, "unit": "pinch", "name": "salt"},
        ],
        "steps": ["Put the flour and salt in a bowl. Make a well in the centre and add the eggs.", "Whisk while gradually adding the milk until you have a smooth, thin batter. Mix in the melted butter.", "Let the batter rest for 15–20 minutes if you have time.", "Lightly grease a non-stick pan and warm it over medium heat.", "Pour in a small amount of batter and tilt the pan to make a thin layer.", "Cook until the edge lifts and the underside is lightly golden. Flip carefully and cook the other side. Repeat."],
    },
    {
        "id": "al_tave_kosi", "name": "Tavë Kosi me Pulë", "country": "Albania / Kosovo", "flag": "🇦🇱",
        "category": "Main course", "prep": 20, "cook": 45, "servings": 4, "difficulty": "Medium",
        "description": "A chicken version inspired by the Albanian baked yogurt dish, Tavë Kosi.",
        "ingredients": [
            {"amount": 600, "unit": "g", "name": "boneless chicken thighs, cut into pieces"},
            {"amount": 150, "unit": "g", "name": "rice"},
            {"amount": 500, "unit": "g", "name": "plain yogurt"},
            {"amount": 2, "unit": "", "name": "eggs"},
            {"amount": 2, "unit": "tbsp", "name": "flour"},
            {"amount": 2, "unit": "cloves", "name": "garlic, minced"},
            {"amount": 30, "unit": "g", "name": "butter"},
            {"amount": 1, "unit": "tsp", "name": "dried oregano"},
            {"amount": None, "unit": "", "name": "salt and black pepper to taste"},
        ],
        "steps": ["Heat the oven to 190°C. Cook the rice according to its packet instructions until almost tender, then drain.", "Season the chicken. In a pan, melt half the butter and brown the chicken pieces on all sides. Cook through, then set aside.", "In a bowl, whisk the yogurt, eggs, flour, garlic and oregano until smooth.", "Spread the rice in a baking dish and arrange the chicken on top.", "Pour the yogurt mixture over the chicken and rice. Dot with the remaining butter.", "Bake for 25–30 minutes until set and golden on top. Check the chicken is thoroughly cooked before serving."],
    },
    {
        "id": "tr_menemen", "name": "Menemen", "country": "Türkiye", "flag": "🇹🇷",
        "category": "Breakfast", "prep": 10, "cook": 15, "servings": 2, "difficulty": "Easy",
        "description": "A Turkish breakfast of soft eggs cooked with tomatoes and peppers.",
        "ingredients": [
            {"amount": 2, "unit": "", "name": "tomatoes, diced"},
            {"amount": 1, "unit": "", "name": "green pepper, diced"},
            {"amount": 3, "unit": "", "name": "eggs"},
            {"amount": 1, "unit": "tbsp", "name": "olive oil or butter"},
            {"amount": 1, "unit": "pinch", "name": "chilli flakes (optional)"},
            {"amount": None, "unit": "", "name": "salt and pepper to taste"},
        ],
        "steps": ["Warm the oil or butter in a small frying pan over medium heat.", "Add the pepper and cook for 3–4 minutes until softened.", "Add the tomatoes and cook until they release their juices and become saucy, about 5–7 minutes.", "Beat the eggs lightly and pour them into the pan. Stir gently until softly set.", "Season with salt, pepper and chilli flakes if using. Serve warm with bread."],
    },
    {
        "id": "tr_lentil_soup", "name": "Mercimek Çorbası", "country": "Türkiye", "flag": "🇹🇷",
        "category": "Soup", "prep": 10, "cook": 30, "servings": 4, "difficulty": "Easy",
        "description": "A smooth Turkish red lentil soup with cumin and lemon.",
        "ingredients": [
            {"amount": 200, "unit": "g", "name": "red lentils, rinsed"},
            {"amount": 1, "unit": "", "name": "onion, chopped"},
            {"amount": 1, "unit": "", "name": "carrot, chopped"},
            {"amount": 1, "unit": "tbsp", "name": "olive oil"},
            {"amount": 1, "unit": "tsp", "name": "ground cumin"},
            {"amount": 1, "unit": "litre", "name": "vegetable stock or water"},
            {"amount": 0.5, "unit": "", "name": "lemon, for serving"},
            {"amount": None, "unit": "", "name": "salt and pepper to taste"},
        ],
        "steps": ["Heat the olive oil in a saucepan. Add the onion and carrot and cook for 4–5 minutes.", "Stir in the cumin and rinsed lentils.", "Pour in the stock or water. Bring to a boil, then lower the heat.", "Simmer for 20–25 minutes until the lentils and carrot are very soft.", "Blend carefully until smooth, adding a little water if the soup is too thick.", "Season and serve with lemon. Ask an adult to help when blending hot soup."],
    },
    {
        "id": "jp_teriyaki", "name": "Chicken Teriyaki", "country": "Japan", "flag": "🇯🇵",
        "category": "Main course", "prep": 10, "cook": 20, "servings": 4, "difficulty": "Easy",
        "description": "Chicken glazed in a sweet-savoury soy sauce, served with rice.",
        "ingredients": [
            {"amount": 500, "unit": "g", "name": "boneless chicken thighs"},
            {"amount": 3, "unit": "tbsp", "name": "soy sauce"},
            {"amount": 2, "unit": "tbsp", "name": "honey or sugar"},
            {"amount": 2, "unit": "tbsp", "name": "water"},
            {"amount": 1, "unit": "tsp", "name": "grated fresh ginger"},
            {"amount": 1, "unit": "clove", "name": "garlic, minced"},
            {"amount": 1, "unit": "tbsp", "name": "cornflour mixed with 1 tbsp cold water (optional)"},
            {"amount": 300, "unit": "g", "name": "rice, to serve"},
        ],
        "steps": ["Cook the rice according to the packet instructions.", "Mix the soy sauce, honey, water, ginger and garlic in a small bowl.", "Cook the chicken in a lightly oiled pan over medium heat, turning until browned and cooked through.", "Pour the sauce into the pan and simmer gently for 2–3 minutes, turning the chicken to coat it.", "For a thicker glaze, stir in the cornflour mixture and simmer briefly.", "Slice the chicken and serve with rice. Check that the chicken is thoroughly cooked."],
    },
    {
        "id": "mx_chicken_tacos", "name": "Chicken Tacos", "country": "Mexico", "flag": "🇲🇽",
        "category": "Main course", "prep": 15, "cook": 15, "servings": 4, "difficulty": "Easy",
        "description": "Soft or crisp tacos filled with seasoned chicken and fresh toppings.",
        "ingredients": [
            {"amount": 450, "unit": "g", "name": "chicken breast, thinly sliced"},
            {"amount": 1, "unit": "tsp", "name": "ground cumin"},
            {"amount": 1, "unit": "tsp", "name": "paprika"},
            {"amount": 0.5, "unit": "tsp", "name": "garlic powder"},
            {"amount": 1, "unit": "tbsp", "name": "olive oil"},
            {"amount": 8, "unit": "small", "name": "tortillas"},
            {"amount": 1, "unit": "cup", "name": "shredded lettuce"},
            {"amount": 1, "unit": "", "name": "tomato, diced"},
            {"amount": 1, "unit": "", "name": "lime, cut into wedges"},
        ],
        "steps": ["Mix the cumin, paprika and garlic powder in a small bowl.", "Coat the chicken with the seasoning and a little olive oil.", "Cook the chicken in a hot pan, turning until browned and fully cooked (74°C in the thickest piece).", "Warm the tortillas according to the packet instructions.", "Fill the tortillas with chicken, lettuce and tomato. Finish with lime juice and any favourite toppings."],
    },
    {
        "id": "in_chana_masala", "name": "Chana Masala", "country": "India", "flag": "🇮🇳",
        "category": "Main course", "prep": 10, "cook": 25, "servings": 4, "difficulty": "Easy",
        "description": "Chickpeas simmered in a warmly spiced tomato and onion sauce.",
        "ingredients": [
            {"amount": 2, "unit": "cans", "name": "chickpeas, drained and rinsed"},
            {"amount": 1, "unit": "", "name": "onion, finely chopped"},
            {"amount": 2, "unit": "cloves", "name": "garlic, minced"},
            {"amount": 1, "unit": "tsp", "name": "grated ginger"},
            {"amount": 400, "unit": "g", "name": "chopped tomatoes"},
            {"amount": 1, "unit": "tsp", "name": "ground cumin"},
            {"amount": 1, "unit": "tsp", "name": "ground coriander"},
            {"amount": 0.5, "unit": "tsp", "name": "turmeric"},
            {"amount": 1, "unit": "tbsp", "name": "oil"},
            {"amount": None, "unit": "", "name": "salt and lemon juice to taste"},
        ],
        "steps": ["Heat the oil in a saucepan. Cook the onion until soft and lightly golden.", "Add the garlic and ginger and stir for 30 seconds.", "Stir in cumin, coriander and turmeric.", "Add the tomatoes and simmer for 5 minutes until the sauce thickens slightly.", "Add the chickpeas and a small splash of water. Simmer for 10–15 minutes.", "Season with salt and lemon juice. Serve with rice or flatbread."],
    },
    {
        "id": "gr_greek_salad", "name": "Horiatiki (Greek Salad)", "country": "Greece", "flag": "🇬🇷",
        "category": "Salad", "prep": 15, "cook": 0, "servings": 4, "difficulty": "Easy",
        "description": "A Greek village salad with tomato, cucumber, olives and feta.",
        "ingredients": [
            {"amount": 3, "unit": "", "name": "ripe tomatoes, cut into wedges"},
            {"amount": 1, "unit": "", "name": "cucumber, sliced"},
            {"amount": 0.5, "unit": "", "name": "red onion, thinly sliced"},
            {"amount": 100, "unit": "g", "name": "Kalamata olives"},
            {"amount": 150, "unit": "g", "name": "feta cheese"},
            {"amount": 2, "unit": "tbsp", "name": "olive oil"},
            {"amount": 1, "unit": "tsp", "name": "dried oregano"},
        ],
        "steps": ["Place the tomatoes, cucumber and red onion in a serving bowl.", "Add the olives and place the feta on top.", "Drizzle with olive oil and sprinkle with oregano.", "Serve fresh, with bread if you like."],
    },
    {
        "id": "us_pancakes", "name": "Fluffy American Pancakes", "country": "United States", "flag": "🇺🇸",
        "category": "Breakfast", "prep": 10, "cook": 15, "servings": 4, "difficulty": "Easy",
        "description": "Soft, fluffy breakfast pancakes that are great with fruit or maple syrup.",
        "ingredients": [
            {"amount": 200, "unit": "g", "name": "plain flour"},
            {"amount": 2, "unit": "tbsp", "name": "sugar"},
            {"amount": 2, "unit": "tsp", "name": "baking powder"},
            {"amount": 1, "unit": "", "name": "egg"},
            {"amount": 250, "unit": "ml", "name": "milk"},
            {"amount": 2, "unit": "tbsp", "name": "melted butter or neutral oil"},
            {"amount": 1, "unit": "pinch", "name": "salt"},
        ],
        "steps": ["Mix the flour, sugar, baking powder and salt in a bowl.", "In another bowl, whisk the egg, milk and melted butter.", "Pour the wet mixture into the dry ingredients and stir just until combined. A few small lumps are fine.", "Warm a lightly greased pan over medium heat.", "Add small ladles of batter. When bubbles appear and the edges look set, flip and cook the other side.", "Serve with fruit, yogurt or maple syrup."],
    },
]

# A few entries above use compact dictionaries; normalise them before displaying.
def guess_equipment(recipe):
    """Suggest practical kitchen equipment when an older recipe has no equipment list."""
    name = str(recipe.get("name", "")).casefold()
    category = str(recipe.get("category", "")).casefold()
    method = " ".join(str(step) for step in recipe.get("steps", [])).casefold()
    text = f"{name} {category} {method}"
    tools = ["Mixing bowl", "Cutting board"]

    def add(*items):
        for item in items:
            if item not in tools:
                tools.append(item)

    if any(word in text for word in ("soup", "stew", "tagine", "wot", "dhal", "lentil", "minestrone", "borscht", "pho", "caldo verde", "koshari")):
        add("Large pot", "Wooden spoon", "Ladle")
        if any(word in text for word in ("blend", "smooth", "puree")):
            add("Blender or immersion blender")
    elif any(word in text for word in ("pasta", "spaghetti", "noodle", "pancit", "pad thai")):
        add("Large pot", "Colander", "Frying pan or wok", "Wooden spoon or tongs")
    elif any(word in text for word in ("rice", "paella", "risotto", "bibimbap", "onigiri", "nasi", "jollof")):
        add("Medium or large pot", "Frying pan", "Wooden spoon")
    elif any(word in text for word in ("salad", "tabbouleh", "guacamole", "spring roll")):
        add("Mixing bowl", "Spoon")
    elif any(word in text for word in ("pancake", "crepe", "crêpe", "menemen", "omelette", "tortilla española", "waffle", "poffertjes")):
        add("Mixing bowl", "Whisk", "Frying pan")
        if "waffle" in text:
            add("Waffle iron")
    elif any(word in text for word in ("bread", "bun", "cake", "lamington", "pavlova", "strudel", "pie", "empanada", "khachapuri", "spanakopita", "pão de queijo")):
        add("Mixing bowl", "Measuring cups and spoons", "Oven", "Baking tray or dish")
    elif any(word in text for word in ("fondue",)):
        add("Fondue pot", "Fondue forks", "Small bowls")
    elif any(word in text for word in ("falafel", "samosa", "pierogi", "kimbap", "adobo", "teriyaki", "karahi", "meatball", "chicken", "tacos", "poutine")):
        add("Frying pan", "Mixing bowl", "Wooden spoon or spatula")
    else:
        add("Mixing bowl", "Frying pan or saucepan", "Wooden spoon or spatula")

    if any(word in text for word in ("bake", "oven", "roast", "baking")) and "Oven" not in tools:
        add("Oven", "Baking tray or dish")
    if any(word in text for word in ("whisk", "batter", "dough", "mix")):
        add("Mixing bowl", "Whisk")
    return tools


def normalise_recipe(recipe):
    fixed = dict(recipe)
    clean_ingredients = []
    for item in fixed.get("ingredients", []):
        if isinstance(item, str):
            item = parse_ingredient_line(item)
        if not item:
            continue
        amount = item.get("amount")
        unit = item.get("unit", "")
        name = item.get("name", "")
        clean_ingredients.append({"amount": amount, "unit": unit or "", "name": name})
    fixed["ingredients"] = clean_ingredients
    equipment = fixed.get("equipment")
    if isinstance(equipment, str):
        equipment = [line.strip() for line in equipment.splitlines() if line.strip()]
    if not isinstance(equipment, list) or not equipment:
        equipment = guess_equipment(fixed)
    fixed["equipment"] = [str(item).strip() for item in equipment if str(item).strip()]
    fixed.setdefault("favorite", False)
    fixed.setdefault("custom", False)
    return fixed


def nice_number(value):
    if abs(value - round(value)) < 0.01:
        return str(int(round(value)))
    return f"{value:.1f}".rstrip("0").rstrip(".")


def parse_ingredient_line(line):
    line = line.strip()
    if not line:
        return None
    match = re.match(r"^(\d+(?:\.\d+)?|\d+/\d+)\s+(.*)$", line)
    if not match:
        return {"amount": None, "unit": "", "name": line}
    raw_amount, remainder = match.groups()
    if "/" in raw_amount:
        numerator, denominator = raw_amount.split("/", 1)
        amount = float(numerator) / float(denominator)
    else:
        amount = float(raw_amount)
    pieces = remainder.split(maxsplit=1)
    known_units = {"g", "kg", "ml", "l", "tbsp", "tsp", "cup", "cups", "clove", "cloves", "piece", "pieces", "small", "medium", "large", "pinch", "handful", "can", "cans", "litre", "litres", "slice", "slices"}
    if pieces and pieces[0].lower() in known_units:
        unit = pieces[0]
        name = pieces[1] if len(pieces) > 1 else "ingredient"
    else:
        unit = ""
        name = remainder
    return {"amount": amount, "unit": unit, "name": name}


# Expanded world collection: added on upgrade without overwriting personal recipes.
# Each ingredient is written as a human-readable line and converted to the app's
# normal ingredient structure, so serving-size scaling continues to work.
EXTRA_RECIPE_DATA = [
    (
        "es_tortilla", "Tortilla Española", "Spain", "🇪🇸", "Main course", 15, 30, 4, "Medium",
        "A classic Spanish potato and onion omelette, served warm or at room temperature.",
        ["500 g potatoes, peeled and thinly sliced", "1 onion, thinly sliced", "6 eggs", "3 tbsp olive oil", "salt and pepper to taste"],
        ["Pat the sliced potatoes dry. Warm the olive oil in a non-stick pan over medium-low heat.", "Add the potatoes and onion. Cook gently, turning often, until tender but not deeply browned.", "Whisk the eggs with salt and pepper in a large bowl.", "Lift the potatoes and onion into the eggs and leave for 5 minutes. Keep a little oil in the pan.", "Pour the mixture into the pan. Cook over low heat until the edges set and the centre is nearly firm.", "With an adult's help, place a large plate over the pan, invert the tortilla, then slide it back into the pan to cook the other side until set."],
    ),
    (
        "es_paella", "Vegetable Paella", "Spain", "🇪🇸", "Main course", 15, 35, 4, "Medium",
        "A colourful saffron rice dish with vegetables and a lightly toasted base.",
        ["300 g short-grain paella rice", "1 red bell pepper, sliced", "150 g green beans, trimmed", "150 g peas", "1 onion, chopped", "2 cloves garlic, minced", "800 ml warm vegetable stock", "1 pinch saffron or 1 tsp smoked paprika", "2 tbsp olive oil", "1 lemon, cut into wedges", "salt to taste"],
        ["Warm the stock and stir in the saffron or paprika.", "Heat olive oil in a wide, shallow pan. Cook the onion and pepper until softened.", "Add garlic and green beans; cook for 2 minutes.", "Stir in the rice until coated, then pour in the warm stock. Spread the rice evenly and do not stir again.", "Simmer gently for about 15 minutes. Add peas and cook until the rice is tender and the liquid is absorbed.", "Rest for 5 minutes, then serve with lemon wedges."],
    ),
    (
        "pt_caldo_verde", "Caldo Verde", "Portugal", "🇵🇹", "Soup", 15, 30, 4, "Easy",
        "A comforting Portuguese potato soup finished with finely sliced greens.",
        ["500 g potatoes, peeled and diced", "1 onion, chopped", "2 cloves garlic", "1 litre vegetable stock", "150 g kale or collard greens, finely sliced", "2 tbsp olive oil", "salt and black pepper to taste"],
        ["Warm the olive oil in a saucepan and soften the onion for 5 minutes.", "Add the garlic, potatoes and stock. Bring to a boil, then simmer until the potatoes are soft.", "Blend the soup until smooth, taking care with the hot liquid.", "Return the soup to low heat. Stir in the sliced greens and simmer for 5–7 minutes until tender.", "Season and serve with a little olive oil."],
    ),
    (
        "uk_shepherds_pie", "Cottage Pie", "United Kingdom", "🇬🇧", "Main course", 25, 45, 6, "Medium",
        "A comforting beef and vegetable filling under a golden mashed-potato topping.",
        ["500 g lean ground beef", "1 onion, diced", "2 carrots, diced", "100 g peas", "2 tbsp tomato paste", "250 ml beef stock", "1 tsp dried thyme", "800 g potatoes, peeled and cubed", "40 g butter", "80 ml milk", "salt and pepper to taste"],
        ["Heat the oven to 200°C. Boil the potatoes until tender, then drain and mash with butter and milk.", "Meanwhile, cook the onion and carrots in a pan until softened.", "Add the beef and cook until browned. Drain excess fat if needed.", "Stir in tomato paste, stock, thyme and peas. Simmer until thickened, about 8–10 minutes.", "Spoon the filling into an ovenproof dish and spread the mash over the top. Roughen the surface with a fork.", "Bake for 20–25 minutes until bubbling and golden. Check the centre is piping hot before serving."],
    ),
    (
        "de_spaetzle", "Käsespätzle", "Germany", "🇩🇪", "Main course", 20, 20, 4, "Medium",
        "Soft little egg noodles layered with melted cheese and sweet onions.",
        ["250 g plain flour", "3 eggs", "100 ml water", "1 pinch salt", "150 g grated Emmental cheese", "2 onions, thinly sliced", "2 tbsp butter", "black pepper to taste"],
        ["Mix flour, eggs, water and salt into a thick, stretchy batter. Rest for 10 minutes.", "Bring a large pot of salted water to a gentle boil.", "Push small portions of batter through a spaetzle maker or colander into the water. Cook until the noodles float, then lift out with a slotted spoon.", "In a pan, cook the onions slowly in butter until soft and golden.", "Layer the hot spaetzle with grated cheese in a warm ovenproof dish until the cheese melts.", "Top with the onions and black pepper. Serve warm."],
    ),
    (
        "pl_pierogi", "Potato & Cheese Pierogi", "Poland", "🇵🇱", "Main course", 45, 20, 4, "Medium",
        "Tender dumplings filled with potato and cheese, served with buttery onions.",
        ["300 g plain flour", "1 egg", "150 ml warm water", "1 tbsp oil", "400 g potatoes, peeled", "150 g farmer cheese or cottage cheese", "1 onion, finely chopped", "2 tbsp butter", "salt and pepper to taste"],
        ["Boil the potatoes until tender. Drain and mash with the cheese, half the onion, salt and pepper.", "Mix flour, egg, warm water and oil into a soft dough. Knead briefly, cover and rest for 20 minutes.", "Roll the dough thinly and cut circles using a glass or cutter.", "Place a teaspoon of filling in each circle. Fold over and press the edges firmly closed.", "Cook in batches in simmering salted water. When the pierogi float, cook 2 more minutes, then lift out.", "Cook the remaining onion in butter until golden and spoon over the pierogi."],
    ),
    (
        "se_meatballs", "Swedish-Style Meatballs", "Sweden", "🇸🇪", "Main course", 20, 25, 4, "Medium",
        "Tender beef meatballs with a creamy pan sauce and a hint of allspice.",
        ["400 g lean ground beef", "1 small onion, finely grated", "50 g breadcrumbs", "60 ml milk", "1 egg", "0.25 tsp ground allspice", "1 tbsp butter", "200 ml beef stock", "100 ml cream", "1 tsp flour", "salt and pepper to taste"],
        ["Mix breadcrumbs and milk and leave for 5 minutes.", "Add beef, onion, egg, allspice, salt and pepper. Mix gently and shape into small meatballs.", "With an adult's help, heat butter in a large pan. Brown the meatballs in batches, then cook through. Set aside.", "Stir flour into the pan drippings, then gradually whisk in stock and cream.", "Simmer until the sauce thickens. Return the meatballs and simmer gently for 3–4 minutes.", "Serve with potatoes, cucumber or lingonberry jam."],
    ),
    (
        "lb_tabbouleh", "Tabbouleh", "Lebanon", "🇱🇧", "Salad", 25, 0, 4, "Easy",
        "A bright parsley salad with bulgur, tomato, mint, lemon and olive oil.",
        ["50 g fine bulgur wheat", "2 large bunches parsley, finely chopped", "2 tomatoes, finely diced", "0.5 cucumber, finely diced", "3 spring onions, sliced", "10 mint leaves, chopped", "3 tbsp lemon juice", "4 tbsp olive oil", "salt to taste"],
        ["Place the bulgur in a bowl and cover with hot water. Leave until tender, then drain very well and cool.", "Finely chop the parsley and mint. Dice the tomatoes and cucumber.", "Combine the bulgur, herbs, vegetables and spring onions in a large bowl.", "Whisk lemon juice, olive oil and salt together.", "Dress the salad, toss gently and let it stand for 10 minutes before serving."],
    ),
    (
        "ma_tagine", "Moroccan Vegetable Tagine", "Morocco", "🇲🇦", "Main course", 20, 40, 4, "Easy",
        "Slow-simmered vegetables, chickpeas and warm spices in a fragrant tomato sauce.",
        ["1 onion, chopped", "2 carrots, sliced", "1 courgette, cubed", "1 red pepper, chopped", "1 can chickpeas, drained", "400 g chopped tomatoes", "250 ml vegetable stock", "1 tsp ground cumin", "1 tsp ground ginger", "0.5 tsp cinnamon", "2 tbsp olive oil", "salt to taste"],
        ["Heat the olive oil in a heavy pot. Soften the onion for 5 minutes.", "Stir in cumin, ginger and cinnamon for 30 seconds.", "Add carrots, courgette and pepper. Stir to coat in the spices.", "Add tomatoes, stock and chickpeas. Bring to a gentle simmer.", "Cover and cook for 25–30 minutes until the vegetables are tender and the sauce is rich.", "Season and serve with couscous or flatbread."],
    ),
    (
        "et_misir_wot", "Misir Wot (Spiced Red Lentils)", "Ethiopia", "🇪🇹", "Main course", 10, 35, 4, "Easy",
        "Red lentils gently cooked with onion, garlic and warming berbere-style spices.",
        ["250 g red lentils, rinsed", "2 onions, finely chopped", "2 cloves garlic, minced", "1 tbsp grated ginger", "2 tbsp oil", "1 tbsp mild berbere spice blend", "400 ml vegetable stock", "200 g chopped tomatoes", "salt to taste"],
        ["Cook the onions slowly in oil until very soft and lightly golden.", "Add garlic, ginger and the spice blend. Stir for 1 minute.", "Add tomatoes and cook for 5 minutes until thickened.", "Stir in lentils and stock. Bring to a gentle boil.", "Simmer for 20–25 minutes, stirring often, until the lentils are soft and thick. Add a splash of water if needed.", "Season and serve with flatbread or rice."],
    ),
    (
        "th_pad_thai", "Vegetable Pad Thai", "Thailand", "🇹🇭", "Main course", 20, 15, 3, "Medium",
        "Rice noodles tossed with a tangy tamarind sauce, egg, tofu and crunchy peanuts.",
        ["200 g flat rice noodles", "150 g firm tofu, cubed", "2 eggs", "100 g bean sprouts", "2 spring onions, sliced", "2 tbsp tamarind paste", "1 tbsp soy sauce", "1 tbsp brown sugar", "2 tbsp oil", "30 g peanuts, chopped", "1 lime"],
        ["Soak the rice noodles according to the packet instructions, then drain.", "Mix tamarind, soy sauce and sugar with 2 tablespoons of water.", "Heat oil in a wok or large pan. Cook tofu until lightly golden, then move it to one side.", "Add the eggs and scramble until just set.", "Add noodles and sauce. Toss over medium-high heat until the noodles are tender and coated.", "Stir in bean sprouts and spring onions. Serve with peanuts and lime."],
    ),
    (
        "vn_pho_ga", "Pho Gà (Vietnamese Chicken Noodle Soup)", "Vietnam", "🇻🇳", "Soup", 15, 50, 4, "Medium",
        "A fragrant chicken broth with rice noodles, herbs and fresh lime.",
        ["1.2 litres chicken stock", "300 g cooked chicken, shredded", "200 g rice noodles", "1 onion, halved", "1 thumb fresh ginger, sliced", "1 cinnamon stick", "2 star anise", "2 tbsp fish sauce", "1 lime", "1 handful coriander and mint", "2 spring onions, sliced"],
        ["With an adult's help, char the onion and ginger lightly in a dry pan to bring out their aroma.", "Add stock, onion, ginger, cinnamon and star anise to a saucepan. Simmer gently for 30–35 minutes.", "Strain out the aromatics. Season the broth with fish sauce.", "Prepare the rice noodles according to the packet instructions and divide among bowls.", "Add shredded chicken and ladle the hot broth over the noodles.", "Finish with herbs, spring onions and lime. Check the broth is piping hot."],
    ),
    (
        "cn_egg_fried_rice", "Egg Fried Rice", "China", "🇨🇳", "Main course", 10, 10, 3, "Easy",
        "Quick wok-fried rice with egg, peas, spring onion and a little soy sauce.",
        ["450 g cold cooked rice", "2 eggs", "100 g peas", "2 spring onions, sliced", "1 clove garlic, minced", "1.5 tbsp soy sauce", "1 tbsp neutral oil", "1 tsp sesame oil (optional)"],
        ["Use rice that has been cooled promptly and kept refrigerated. Break up any clumps before cooking.", "Beat the eggs. Heat half the oil in a wok or large pan and scramble the eggs until just set. Remove them.", "Add the remaining oil. Stir-fry garlic and peas for 1–2 minutes.", "Add the cold rice and stir-fry until steaming hot throughout.", "Return the egg to the pan. Add soy sauce and spring onions and toss well.", "Finish with sesame oil if using and serve immediately."],
    ),
    (
        "kr_bibimbap", "Bibimbap", "South Korea", "🇰🇷", "Main course", 25, 20, 2, "Medium",
        "A Korean rice bowl topped with colourful vegetables, egg and a mild gochujang sauce.",
        ["300 g cooked rice", "1 carrot, cut into matchsticks", "150 g spinach", "100 g mushrooms, sliced", "0.5 cucumber, sliced", "2 eggs", "1 tbsp gochujang", "1 tsp soy sauce", "1 tsp sesame oil", "1 tsp sesame seeds"],
        ["Prepare the rice and keep it warm.", "Cook carrots and mushrooms separately in a lightly oiled pan until tender.", "Wilt the spinach briefly, then season with a little soy sauce and sesame oil.", "Mix gochujang with 1 tablespoon water to make a spoonable sauce.", "Fry the eggs until the whites are set and the yolks are cooked to your preference.", "Divide rice between bowls. Arrange vegetables and egg on top. Add sauce and sesame seeds."],
    ),
    (
        "id_nasi_goreng", "Nasi Goreng", "Indonesia", "🇮🇩", "Main course", 10, 15, 3, "Easy",
        "Indonesian-style fried rice with sweet soy, vegetables and egg.",
        ["450 g cold cooked rice", "2 eggs", "1 carrot, diced", "100 g green beans, sliced", "2 spring onions", "1.5 tbsp kecap manis or sweet soy sauce", "1 clove garlic, minced", "1 tbsp oil", "1 lime"],
        ["Beat one egg and cook it as a thin omelette. Roll and slice it; set aside.", "Heat oil in a large pan. Cook garlic, carrot and green beans until tender-crisp.", "Add the cold rice and stir-fry until steaming hot throughout.", "Stir in sweet soy sauce and sliced spring onions.", "Serve topped with the sliced omelette and lime. Keep chilled rice refrigerated until cooking."],
    ),
    (
        "ph_chicken_adobo", "Chicken Adobo", "Philippines", "🇵🇭", "Main course", 10, 40, 4, "Easy",
        "Chicken simmered in a savoury blend of vinegar, soy, garlic and bay leaf.",
        ["600 g boneless chicken thighs", "80 ml soy sauce", "80 ml vinegar", "5 cloves garlic, crushed", "2 bay leaves", "1 tsp whole black peppercorns", "150 ml water", "1 tbsp oil", "300 g rice, to serve"],
        ["Mix chicken, soy sauce, vinegar, garlic, bay leaves and peppercorns in a bowl. Marinate for 15 minutes if time allows.", "Lift the chicken out of the marinade. Brown it in oil in a heavy pot.", "Pour in the marinade and water. Bring to a boil, then lower the heat.", "Cover and simmer for 25–30 minutes, turning the chicken once, until fully cooked.", "Remove the lid and simmer briefly to reduce the sauce. Check the chicken is thoroughly cooked.", "Serve with freshly cooked rice."],
    ),
    (
        "br_pao_de_queijo", "Pão de Queijo", "Brazil", "🇧🇷", "Bread", 15, 25, 6, "Easy",
        "Chewy Brazilian cheese bread bites made with tapioca starch.",
        ["250 g tapioca starch", "120 ml milk", "60 ml oil", "1 egg", "100 g grated Parmesan or hard cheese", "0.5 tsp salt"],
        ["Heat the oven to 190°C and line a baking tray.", "Warm milk, oil and salt in a small saucepan until steaming, then remove from the heat.", "Carefully pour the warm liquid over the tapioca starch and stir. Let it cool until safe to handle.", "Mix in the egg and grated cheese until a sticky dough forms.", "With lightly oiled hands, shape small balls and place them on the tray.", "Bake for 20–25 minutes until puffed and lightly golden. Cool slightly before eating."],
    ),
    (
        "ar_empanadas", "Beef Empanadas", "Argentina", "🇦🇷", "Snack", 35, 25, 6, "Medium",
        "Golden baked pastry pockets filled with seasoned beef, onion and egg.",
        ["12 small empanada pastry rounds", "300 g lean ground beef", "1 onion, finely chopped", "1 tsp paprika", "0.5 tsp ground cumin", "1 boiled egg, chopped", "1 tbsp oil", "1 egg, beaten for brushing", "salt and pepper to taste"],
        ["Heat the oven to 200°C and line a baking tray.", "Cook the onion in oil until soft. Add beef, paprika, cumin, salt and pepper; cook until browned.", "Let the filling cool, then fold in the chopped boiled egg.", "Place a spoonful of filling in the centre of each pastry round.", "Moisten the edge, fold over and press firmly closed. Crimp with a fork.", "Brush with beaten egg and bake for 18–22 minutes until golden. Allow to cool slightly before serving."],
    ),
    (
        "pe_lomo_saltado", "Lomo Saltado", "Peru", "🇵🇪", "Main course", 15, 15, 3, "Medium",
        "A Peruvian stir-fry of beef, onion and tomato served with rice and potatoes.",
        ["350 g beef steak, sliced into strips", "1 red onion, thickly sliced", "2 tomatoes, thickly sliced", "1 yellow pepper, sliced", "2 tbsp soy sauce", "1 tbsp vinegar", "1 clove garlic, minced", "2 tbsp oil", "300 g cooked rice", "250 g oven-baked potato wedges", "fresh coriander"],
        ["Prepare the rice and potato wedges before starting the quick stir-fry.", "Heat a large pan until hot. Add half the oil and sear the beef in batches; set aside.", "Add remaining oil, onion and pepper. Stir-fry for 2 minutes.", "Add tomato and garlic and cook briefly so the tomato keeps its shape.", "Return beef to the pan. Add soy sauce and vinegar and toss until hot.", "Serve with rice and potato wedges, finished with coriander."],
    ),
    (
        "ca_poutine", "Poutine", "Canada", "🇨🇦", "Main course", 15, 30, 4, "Easy",
        "Crispy potato fries topped with cheese curds and warm brown gravy.",
        ["700 g potatoes, cut into fries", "150 g cheese curds or small mozzarella pieces", "2 tbsp butter", "2 tbsp flour", "500 ml beef or vegetable stock", "1 tsp Worcestershire sauce (optional)", "2 tbsp oil", "salt and pepper to taste"],
        ["Heat the oven to 220°C. Toss potato fries with oil and spread on a tray.", "Bake for 25–30 minutes, turning once, until crisp and golden.", "For the gravy, melt butter in a saucepan. Stir in flour and cook for 1 minute.", "Gradually whisk in stock and Worcestershire sauce if using. Simmer until smooth and thickened.", "Place hot fries in serving bowls, scatter over cheese curds and pour over hot gravy.", "Serve immediately while the cheese begins to soften."],
    ),
    (
        "au_lamingtons", "Lamingtons", "Australia", "🇦🇺", "Dessert", 25, 25, 9, "Medium",
        "Soft sponge squares dipped in chocolate icing and rolled in coconut.",
        ["150 g plain flour", "1 tsp baking powder", "125 g softened butter", "125 g sugar", "2 eggs", "60 ml milk", "200 g icing sugar", "25 g cocoa powder", "80 ml hot water", "150 g desiccated coconut"],
        ["Heat the oven to 180°C. Line a small square cake tin.", "Cream butter and sugar until pale. Beat in eggs one at a time.", "Fold in flour and baking powder, alternating with the milk.", "Spread into the tin and bake for 20–25 minutes until a skewer comes out clean. Cool completely.", "Cut the sponge into squares. Mix icing sugar and cocoa, then gradually whisk in hot water to make a smooth coating.", "Dip each square in chocolate icing, roll in coconut and leave on a rack to set."],
    ),
    (
        "eg_koshari", "Koshari", "Egypt", "🇪🇬", "Main course", 20, 35, 4, "Medium",
        "A hearty Egyptian bowl of rice, lentils, pasta, chickpeas and spiced tomato sauce.",
        ["150 g brown or green lentils", "150 g rice", "100 g small pasta", "1 can chickpeas, drained", "1 onion, thinly sliced", "400 g chopped tomatoes", "2 cloves garlic, minced", "1 tsp ground cumin", "2 tbsp vinegar", "2 tbsp oil", "salt to taste"],
        ["Cook lentils in water until tender, then drain. Cook rice separately.", "Boil pasta according to the packet instructions and drain. Warm the chickpeas.", "Cook the sliced onion in oil until deeply golden and crisp; remove and drain on kitchen paper.", "In the same pan, cook garlic and cumin briefly. Add tomatoes and vinegar and simmer for 10–12 minutes.", "Layer rice, lentils, pasta and chickpeas in bowls.", "Spoon tomato sauce over the top and finish with crispy onion."],
    ),
    (
        "ng_jollof", "Jollof Rice", "Nigeria", "🇳🇬", "Main course", 20, 40, 5, "Medium",
        "West African rice cooked in a rich tomato, pepper and onion sauce.",
        ["300 g long-grain parboiled rice", "3 red bell peppers", "1 onion", "400 g chopped tomatoes", "2 tbsp tomato paste", "500 ml vegetable or chicken stock", "2 cloves garlic", "1 tsp dried thyme", "1 tsp mild curry powder", "2 tbsp oil", "salt to taste"],
        ["Blend peppers, onion, tomatoes and garlic into a smooth sauce.", "Heat oil in a heavy pot. Cook tomato paste for 2 minutes, then add the blended sauce.", "Simmer the sauce for 12–15 minutes until reduced and rich. Stir in thyme and curry powder.", "Rinse the rice and add it to the sauce. Stir to coat the grains.", "Add stock, cover tightly and cook on low heat for 25–30 minutes, checking occasionally and adding a little water if needed.", "When the rice is tender and liquid absorbed, rest for 5 minutes and fluff gently."],
    ),
    (
        "jm_jerk_chicken", "Jerk-Style Chicken", "Jamaica", "🇯🇲", "Main course", 15, 35, 4, "Medium",
        "Oven-baked chicken with allspice, thyme, citrus and a gentle chilli kick.",
        ["600 g chicken thighs", "2 spring onions, chopped", "2 cloves garlic", "1 tbsp lime juice", "1 tbsp soy sauce", "1 tsp ground allspice", "1 tsp dried thyme", "0.5 tsp paprika", "0.25 tsp chilli powder (optional)", "1 tbsp oil"],
        ["Mix spring onion, garlic, lime, soy, allspice, thyme, paprika, chilli and oil.", "Coat the chicken with the seasoning. Refrigerate for at least 30 minutes if time allows.", "Heat the oven to 200°C and place chicken in a roasting dish.", "Bake for 30–40 minutes, turning once, until browned and fully cooked.", "Check the thickest part reaches 74°C. Rest for 5 minutes before serving."],
    ),
    (
        "ua_borscht", "Ukrainian Borscht", "Ukraine", "🇺🇦", "Soup", 20, 45, 5, "Medium",
        "A beetroot and cabbage soup with beans, carrots and a little vinegar for brightness.",
        ["2 medium beetroot, peeled and grated", "1 carrot, grated", "1 onion, chopped", "200 g cabbage, shredded", "2 potatoes, diced", "1 can white beans, drained", "1.5 litres vegetable stock", "2 tbsp tomato paste", "1 tbsp vinegar", "2 tbsp oil", "dill and yogurt to serve"],
        ["Heat oil in a large pot. Cook onion and carrot until softened.", "Add beetroot and tomato paste. Cook for 5 minutes, stirring.", "Add stock and potatoes. Simmer for 15 minutes.", "Add cabbage and beans and simmer another 15–20 minutes until vegetables are tender.", "Stir in vinegar and season to taste.", "Serve with dill and a spoonful of yogurt if desired."],
    ),
    (
        "ge_khachapuri", "Adjarian Khachapuri", "Georgia", "🇬🇪", "Bread", 35, 18, 2, "Medium",
        "Boat-shaped bread filled with melted cheese, finished with butter and egg.",
        ["300 g bread flour", "1 tsp instant yeast", "1 tsp sugar", "0.5 tsp salt", "180 ml warm water", "1 tbsp olive oil", "200 g mozzarella", "100 g feta", "2 eggs", "20 g butter"],
        ["Mix flour, yeast, sugar, salt, warm water and oil into a soft dough. Knead until smooth.", "Cover and leave in a warm place until doubled, about 45–60 minutes.", "Heat the oven to 230°C. Mix mozzarella and feta.", "Divide dough in two. Shape each into an oval, roll the edges inward and pinch the ends to make a boat.", "Fill with cheese and bake for 12–15 minutes until the crust is golden and cheese bubbles.", "Make a small well in each centre, add an egg and return to the oven briefly until the white is just set. Add butter and serve hot."],
    ),
    (
        "np_dal_bhat", "Dal Bhat", "Nepal", "🇳🇵", "Main course", 10, 30, 4, "Easy",
        "A comforting Nepalese meal of spiced lentils served with steamed rice.",
        ["200 g red or yellow lentils, rinsed", "1 onion, chopped", "2 cloves garlic, minced", "1 tsp grated ginger", "0.5 tsp turmeric", "1 tsp cumin seeds", "1 tbsp oil", "900 ml water", "250 g rice", "salt to taste"],
        ["Cook rice according to the packet instructions.", "Place lentils, turmeric and water in a saucepan. Bring to a boil and simmer until soft, about 20 minutes.", "Heat oil in a small pan. Add cumin seeds, then onion and cook until soft.", "Add garlic and ginger and stir for 30 seconds.", "Stir the spiced onion mixture into the lentils. Add salt and adjust thickness with water.", "Serve the dal in bowls with steamed rice."],
    ),
    (
        "nl_poffertjes", "Poffertjes", "Netherlands", "🇳🇱", "Dessert", 15, 15, 4, "Easy",
        "Small, fluffy Dutch pancakes traditionally served with butter and icing sugar.",
        ["150 g plain flour", "1 tsp instant yeast", "1 tbsp sugar", "175 ml warm milk", "1 egg", "1 pinch salt", "butter for the pan", "icing sugar to serve"],
        ["Whisk flour, yeast, sugar and salt in a bowl.", "Gradually whisk in warm milk and egg to make a smooth batter.", "Cover and leave for 30 minutes until slightly bubbly.", "Warm a lightly buttered poffertjes pan or use a non-stick pan to make small rounds.", "Cook until bubbles appear and the edges look set, then turn and cook the other side until golden.", "Serve warm with butter and icing sugar."],
    ),
    (
        "ie_soda_bread", "Irish Soda Bread", "Ireland", "🇮🇪", "Bread", 10, 40, 8, "Easy",
        "A simple no-yeast loaf with a crisp crust and tender centre.",
        ["450 g plain flour", "1 tsp baking soda", "1 tsp salt", "350 ml buttermilk", "1 tsp honey (optional)"],
        ["Heat the oven to 200°C and line a baking tray.", "Mix flour, baking soda and salt in a large bowl.", "Make a well in the centre and add buttermilk and honey if using.", "Mix briefly until a soft, slightly sticky dough forms. Do not over-knead.", "Shape into a round loaf and place on the tray. Cut a deep cross on top.", "Bake for 35–40 minutes until deep golden and the base sounds hollow when tapped. Cool before slicing."],
    ),
    (
        "be_waffles", "Belgian-Style Waffles", "Belgium", "🇧🇪", "Breakfast", 10, 15, 4, "Easy",
        "Golden waffles with crisp edges and a soft, airy middle.",
        ["250 g plain flour", "2 tsp baking powder", "2 tbsp sugar", "2 eggs", "300 ml milk", "80 g melted butter", "1 tsp vanilla extract", "1 pinch salt"],
        ["Preheat the waffle iron according to its instructions.", "Whisk flour, baking powder, sugar and salt in a bowl.", "In another bowl, whisk eggs, milk, melted butter and vanilla.", "Pour wet ingredients into dry ingredients and stir just until combined.", "Lightly grease the waffle iron. Add batter and cook until golden and crisp.", "Serve with berries, yogurt or a little syrup."],
    ),
    (
        "ch_cheese_fondue", "Swiss Cheese Fondue", "Switzerland", "🇨🇭", "Main course", 10, 15, 4, "Easy",
        "A warm shared pot of melted cheese served with bread and vegetables for dipping.",
        ["200 g Gruyère, grated", "200 g Emmental, grated", "250 ml milk", "1 tsp cornflour", "1 clove garlic, halved", "1 tsp lemon juice", "black pepper and nutmeg", "1 baguette, cubed", "steamed vegetables to serve"],
        ["Rub the inside of a heavy saucepan with the cut garlic clove.", "Mix cornflour with a little cold milk until smooth.", "Warm the remaining milk gently. Add cheeses by handfuls, stirring until melted. Do not boil.", "Stir in the cornflour mixture and lemon juice. Heat gently until smooth and thick.", "Season with pepper and a little nutmeg.", "Serve warm with bread cubes and cooked vegetables for dipping. Keep the pot warm safely on the table."],
    ),
    (
        "at_apfelstrudel", "Apple Strudel", "Austria", "🇦🇹", "Dessert", 25, 35, 6, "Medium",
        "Thin pastry wrapped around cinnamon apples, raisins and crisp breadcrumbs.",
        ["1 sheet ready-rolled puff pastry", "3 apples, peeled and thinly sliced", "40 g raisins", "40 g breadcrumbs", "30 g butter, melted", "2 tbsp sugar", "1 tsp cinnamon", "1 tbsp lemon juice", "1 egg, beaten"],
        ["Heat the oven to 190°C and line a tray.", "Mix apples, raisins, sugar, cinnamon and lemon juice in a bowl.", "Toast breadcrumbs in a little melted butter until golden.", "Lay pastry on the tray. Scatter breadcrumbs down the centre and spoon the apple mixture over them.", "Fold pastry over the filling and seal the edges. Place seam-side down.", "Brush with beaten egg and bake for 30–35 minutes until golden. Cool slightly before slicing."],
    ),
    (
        "cz_sauerkraut_soup", "Czech-Style Potato Soup", "Czechia", "🇨🇿", "Soup", 15, 30, 4, "Easy",
        "A rustic potato and mushroom soup seasoned with marjoram and caraway.",
        ["400 g potatoes, diced", "150 g mushrooms, sliced", "1 onion, chopped", "1 carrot, diced", "1 litre vegetable stock", "1 tsp dried marjoram", "0.5 tsp caraway seeds", "1 tbsp flour", "1 tbsp butter", "salt and pepper to taste"],
        ["Melt butter in a saucepan. Cook onion and carrot until softened.", "Add mushrooms and cook until they release their moisture.", "Stir in flour, marjoram and caraway.", "Gradually add stock, stirring so no lumps form.", "Add potatoes and simmer for 18–20 minutes until tender.", "Season and serve hot with bread."],
    ),
    (
        "pk_chicken_karahi", "Chicken Karahi", "Pakistan", "🇵🇰", "Main course", 15, 30, 4, "Medium",
        "A tomato-rich chicken curry with ginger, garlic and aromatic spices.",
        ["600 g boneless chicken, cubed", "400 g tomatoes, chopped", "1 onion, sliced", "2 cloves garlic, minced", "1 tbsp grated ginger", "1 tsp ground coriander", "1 tsp cumin", "0.5 tsp paprika", "2 tbsp oil", "fresh coriander", "salt to taste"],
        ["Heat oil in a deep pan. Cook onion until soft.", "Add chicken and cook until the outside is no longer pink.", "Stir in garlic, ginger, coriander, cumin and paprika.", "Add tomatoes and salt. Cover and simmer for 15–20 minutes, stirring occasionally, until the chicken is fully cooked.", "Remove the lid and cook until the sauce thickens and coats the chicken.", "Finish with fresh coriander and serve with rice or flatbread."],
    ),
    (
        "lk_parippu", "Sri Lankan Coconut Dhal", "Sri Lanka", "🇱🇰", "Main course", 10, 25, 4, "Easy",
        "Creamy red lentils simmered with coconut milk, turmeric and curry leaves.",
        ["200 g red lentils, rinsed", "400 ml coconut milk", "300 ml water", "0.5 tsp turmeric", "1 small onion, sliced", "1 clove garlic, sliced", "1 tsp curry powder", "1 tbsp oil", "salt to taste"],
        ["Place lentils, water and turmeric in a saucepan. Simmer for 10–12 minutes until soft.", "Add coconut milk and curry powder. Stir and simmer gently.", "In a small pan, heat oil and cook onion and garlic until lightly golden.", "Stir the onion mixture into the dhal.", "Simmer for another 5 minutes, adding water if it becomes too thick.", "Season and serve with rice."],
    ),
    (
        "my_coconut_rice", "Nasi Lemak-Inspired Coconut Rice", "Malaysia", "🇲🇾", "Main course", 10, 20, 4, "Easy",
        "Fragrant coconut rice served with cucumber, egg and a mild sambal-style tomato relish.",
        ["300 g jasmine rice", "200 ml coconut milk", "200 ml water", "2 pandan leaves (optional)", "2 eggs", "0.5 cucumber, sliced", "2 tbsp mild chilli-tomato relish", "salt to taste"],
        ["Rinse rice until the water is mostly clear.", "Place rice, coconut milk, water, pandan leaves and a pinch of salt in a rice cooker or saucepan.", "Cook according to the rice packet or rice-cooker instructions until tender.", "Boil eggs until cooked to your preference, then cool and peel.", "Fluff the coconut rice and serve with egg, cucumber and mild relish."],
    ),
    (
        "nz_pavlova", "Pavlova", "New Zealand", "🇳🇿", "Dessert", 20, 75, 8, "Medium",
        "A crisp meringue shell with a soft centre, topped with cream and fresh fruit.",
        ["4 egg whites", "200 g caster sugar", "1 tsp cornflour", "1 tsp white vinegar", "250 ml whipping cream", "250 g fresh berries or kiwi fruit"],
        ["Heat the oven to 120°C and line a tray with baking paper.", "Whisk egg whites in a clean bowl until soft peaks form.", "Add sugar gradually, whisking until glossy and the sugar has mostly dissolved.", "Gently fold in cornflour and vinegar.", "Shape into a high round on the tray. Bake for 70–75 minutes, then turn off the oven and let it cool inside.", "Whip the cream and spread over the cooled meringue. Top with fruit just before serving."],
    ),
    (
        "cu_black_beans_rice", "Cuban Black Beans & Rice", "Cuba", "🇨🇺", "Main course", 10, 35, 4, "Easy",
        "Black beans simmered with peppers, onion and cumin, served over rice.",
        ["2 cans black beans, drained", "250 g rice", "1 green pepper, diced", "1 onion, chopped", "2 cloves garlic, minced", "1 tsp ground cumin", "1 tsp dried oregano", "300 ml vegetable stock", "1 tbsp oil", "1 tbsp lime juice"],
        ["Cook rice according to the packet instructions.", "Heat oil in a saucepan. Cook pepper and onion until softened.", "Add garlic, cumin and oregano and stir for 30 seconds.", "Add black beans and stock. Simmer for 20 minutes, stirring occasionally.", "Mash a few beans against the side of the pan to thicken the sauce.", "Finish with lime juice and serve over rice."],
    ),
    (
        "cl_pastel_choclo", "Pastel de Choclo", "Chile", "🇨🇱", "Main course", 25, 35, 4, "Medium",
        "A baked Chilean corn casserole with a savoury beef, onion and chicken filling.",
        ["300 g lean ground beef", "1 onion, chopped", "200 g cooked shredded chicken", "500 g sweetcorn kernels", "100 ml milk", "1 tbsp butter", "1 tsp paprika", "1 tsp sugar", "2 boiled eggs, sliced", "salt and pepper to taste"],
        ["Heat the oven to 190°C. Cook onion in a pan until soft.", "Add beef and paprika and cook until browned and cooked through. Season.", "Blend or finely mash the sweetcorn with milk and butter to make a thick paste. Warm gently in a saucepan, stirring until thick.", "Spread the beef mixture in an ovenproof dish. Add shredded chicken and sliced boiled eggs.", "Cover evenly with the corn mixture and sprinkle a little sugar over the top.", "Bake for 25–30 minutes until golden and bubbling. Rest briefly before serving."],
    ),
    (
        "it_minestrone", "Minestrone", "Italy", "🇮🇹", "Soup", 15, 35, 5, "Easy",
        "Italian vegetable soup with beans, small pasta and herbs.",
        ["1 onion, chopped", "1 carrot, diced", "2 celery sticks, diced", "1 courgette, diced", "400 g chopped tomatoes", "1 can cannellini beans, drained", "1.2 litres vegetable stock", "80 g small pasta", "1 tsp dried oregano", "1 tbsp olive oil", "salt and pepper to taste"],
        ["Heat olive oil in a large pot. Cook onion, carrot and celery until softened.", "Add courgette, tomatoes, beans, stock and oregano.", "Bring to a boil, then simmer for 20 minutes.", "Add pasta and cook according to the packet instructions until tender.", "Season and serve with grated cheese or fresh herbs if desired."],
    ),
    (
        "fr_onion_soup", "French Onion Soup", "France", "🇫🇷", "Soup", 15, 50, 4, "Medium",
        "Slow-cooked caramelised onions in a savoury broth, served with toasted bread and cheese.",
        ["700 g onions, thinly sliced", "30 g butter", "1 tbsp olive oil", "1 tsp sugar", "1 tbsp flour", "1 litre vegetable stock", "1 tsp thyme", "4 slices baguette", "80 g grated Gruyère", "salt and pepper"],
        ["Melt butter with oil in a heavy pot. Add onions and cook slowly for 25–30 minutes, stirring often, until deep golden.", "Stir in sugar and flour and cook for 1 minute.", "Gradually add stock, stirring. Add thyme and simmer for 15 minutes.", "Toast baguette slices until crisp.", "Ladle soup into oven-safe bowls, top with toast and cheese.", "With an adult's help, grill briefly until cheese melts and bubbles. Serve hot."],
    ),
    (
        "gr_spanakopita", "Spanakopita", "Greece", "🇬🇷", "Snack", 20, 35, 6, "Medium",
        "Crisp filo pastry filled with spinach, herbs and feta cheese.",
        ["400 g spinach", "200 g feta, crumbled", "2 spring onions, sliced", "2 eggs", "2 tbsp chopped dill", "6 sheets filo pastry", "50 g melted butter", "black pepper"],
        ["Heat the oven to 190°C. Wilt spinach in a pan, cool and squeeze out excess liquid.", "Mix spinach with feta, spring onions, eggs, dill and pepper.", "Brush a baking dish with butter. Layer half the filo sheets, brushing each lightly with butter.", "Spread the spinach filling evenly over the pastry.", "Layer the remaining filo on top, brushing each sheet with butter. Tuck in the edges and score the top lightly.", "Bake for 30–35 minutes until crisp and golden. Cool slightly before cutting."],
    ),
    (
        "jp_onigiri", "Onigiri (Japanese Rice Balls)", "Japan", "🇯🇵", "Snack", 20, 15, 4, "Easy",
        "Hand-shaped rice triangles with a simple savoury filling and crisp seaweed.",
        ["300 g Japanese short-grain rice", "360 ml water", "1 small can tuna, drained", "1 tbsp mayonnaise", "2 nori sheets, cut into strips", "salt to taste"],
        ["Rinse rice until the water is mostly clear. Cook with water using the packet or rice-cooker directions.", "Mix tuna with mayonnaise.", "Let rice cool until comfortable to handle but still warm. Wet clean hands and sprinkle with a little salt.", "Place a small scoop of rice in your hand, add a little tuna filling and cover with more rice.", "Shape gently into a triangle, keeping the filling enclosed.", "Wrap with nori just before serving."],
    ),
    (
        "mx_guacamole", "Guacamole", "Mexico", "🇲🇽", "Dip / Sauce", 10, 0, 4, "Easy",
        "Fresh avocado dip with lime, tomato, onion and coriander.",
        ["2 ripe avocados", "1 lime, juiced", "0.5 small red onion, finely chopped", "1 small tomato, diced", "2 tbsp chopped coriander", "salt to taste"],
        ["Cut the avocados, remove the stones and scoop the flesh into a bowl.", "Mash with a fork to your preferred texture.", "Stir in lime juice, red onion, tomato and coriander.", "Season with salt and serve straight away with tortilla chips or vegetables."],
    ),
    (
        "in_samosa_potato", "Potato & Pea Samosas", "India", "🇮🇳", "Snack", 35, 25, 8, "Medium",
        "Crisp pastry triangles filled with spiced potato and peas, baked instead of deep-fried.",
        ["8 ready-made samosa pastry sheets", "300 g potatoes, boiled and mashed", "100 g peas", "1 tsp cumin seeds", "0.5 tsp ground coriander", "0.5 tsp garam masala", "1 tbsp oil", "2 tbsp water", "salt to taste"],
        ["Heat the oven to 200°C and line a baking tray.", "Warm oil in a pan. Add cumin seeds, then peas and spices.", "Stir in mashed potato, salt and water. Cool the filling.", "Cut or prepare pastry sheets according to their packet instructions.", "Fold each sheet into a cone, fill with potato mixture and seal the edge with a little water.", "Brush lightly with oil and bake for 20–25 minutes until crisp and golden."],
    ),
    (
        "tr_borek", "Spinach & Cheese Börek", "Türkiye", "🇹🇷", "Snack", 20, 30, 6, "Easy",
        "Crisp layers of yufka or filo pastry wrapped around spinach and feta.",
        ["6 sheets filo pastry", "250 g spinach", "150 g feta, crumbled", "1 egg", "3 tbsp yogurt", "3 tbsp olive oil", "1 tbsp sesame seeds"],
        ["Heat the oven to 190°C. Wilt spinach, cool and squeeze dry.", "Mix spinach with feta and half the egg.", "Whisk remaining egg with yogurt and olive oil.", "Brush a baking dish with the egg-yogurt mixture. Layer pastry sheets, brushing between layers.", "Spread the filling over the pastry and fold or roll into portions. Brush the top with remaining mixture.", "Sprinkle with sesame seeds and bake for 25–30 minutes until golden."],
    ),
    (
        "us_mac_cheese", "Macaroni and Cheese", "United States", "🇺🇸", "Main course", 10, 25, 4, "Easy",
        "Tender macaroni coated in a creamy cheddar cheese sauce.",
        ["250 g macaroni", "30 g butter", "2 tbsp flour", "450 ml milk", "180 g grated cheddar", "0.5 tsp mustard powder (optional)", "salt and pepper"],
        ["Cook macaroni in salted water according to the packet. Drain.", "Melt butter in a saucepan. Stir in flour and cook for 1 minute.", "Gradually whisk in milk. Simmer gently, stirring, until thickened.", "Remove from heat and stir in cheddar and mustard powder until smooth.", "Add macaroni and stir to coat. Season and serve.", "For a baked top, transfer to an ovenproof dish and grill briefly with extra cheese, with adult help."],
    ),
    (
        "de_apple_pancakes", "Apfelpfannkuchen (Apple Pancakes)", "Germany", "🇩🇪", "Breakfast", 10, 15, 4, "Easy",
        "Thin German-style pancakes with tender apple slices and a little cinnamon.",
        ["150 g plain flour", "2 eggs", "250 ml milk", "1 tbsp sugar", "1 apple, thinly sliced", "0.5 tsp cinnamon", "1 tbsp butter", "1 pinch salt"],
        ["Whisk flour, eggs, milk, sugar and salt into a smooth batter.", "Toss apple slices with cinnamon.", "Melt a little butter in a non-stick pan over medium-low heat.", "Pour in batter and arrange apple slices on top.", "Cook until the underside is golden and the top begins to set. Carefully flip and cook the other side.", "Serve warm with a light dusting of sugar."],
    ),
    (
        "ma_orange_salad", "Moroccan Orange & Carrot Salad", "Morocco", "🇲🇦", "Salad", 15, 0, 4, "Easy",
        "A fresh citrus salad with grated carrot, orange, cinnamon and mint.",
        ["3 carrots, grated", "2 oranges, peeled and segmented", "1 tbsp lemon juice", "1 tbsp orange juice", "1 tsp honey", "0.25 tsp cinnamon", "2 tbsp chopped mint"],
        ["Place grated carrot and orange segments in a bowl.", "Whisk lemon juice, orange juice, honey and cinnamon.", "Pour the dressing over the salad and toss gently.", "Chill for 10 minutes, then finish with mint and serve."],
    ),
    (
        "vn_fresh_spring_rolls", "Fresh Vietnamese Spring Rolls", "Vietnam", "🇻🇳", "Snack", 25, 0, 4, "Medium",
        "Rice-paper rolls filled with fresh vegetables, herbs, noodles and tofu.",
        ["8 rice-paper wrappers", "100 g rice vermicelli", "150 g firm tofu, sliced", "1 carrot, cut into matchsticks", "0.5 cucumber, cut into matchsticks", "8 lettuce leaves", "mint and coriander leaves", "2 tbsp soy sauce", "1 tbsp lime juice"],
        ["Prepare vermicelli according to the packet and cool. Cook tofu in a pan until lightly golden, then cool.", "Set out vegetables, herbs, noodles and tofu in separate bowls.", "Dip one rice-paper wrapper briefly in warm water until flexible.", "Place lettuce, noodles, tofu, carrot, cucumber and herbs near one edge.", "Fold the sides inward and roll firmly but gently. Repeat with remaining wrappers.", "Mix soy sauce and lime juice for a quick dip. Serve immediately."],
    ),
    (
        "br_brigadeiros", "Brigadeiros", "Brazil", "🇧🇷", "Dessert", 10, 15, 12, "Easy",
        "Little Brazilian chocolate fudge truffles rolled in chocolate sprinkles.",
        ["1 can sweetened condensed milk", "2 tbsp cocoa powder", "1 tbsp butter", "80 g chocolate sprinkles"],
        ["With an adult's help, combine condensed milk, cocoa and butter in a saucepan.", "Cook over low heat, stirring constantly, until very thick and the mixture pulls away from the pan.", "Spread onto a buttered plate and cool completely.", "Lightly butter your hands. Roll small portions into balls.", "Roll each ball in chocolate sprinkles and place in mini paper cases.", "Keep refrigerated until serving."],
    ),
    (
        "eg_falafel", "Falafel", "Egypt / Levant", "🌍", "Snack", 20, 15, 4, "Medium",
        "Herby chickpea patties with cumin and coriander, pan-cooked until crisp.",
        ["1 can chickpeas, drained and dried well", "0.5 onion, chopped", "2 cloves garlic", "3 tbsp chopped parsley", "1 tsp ground cumin", "1 tsp ground coriander", "2 tbsp flour", "1 tbsp lemon juice", "2 tbsp oil", "salt to taste"],
        ["Pat chickpeas very dry. Pulse with onion, garlic, parsley, spices, flour, lemon and salt until coarse, not smooth.", "Chill the mixture for 15 minutes so it firms up.", "Shape into small patties. If the mixture is too wet, add a little more flour.", "Warm oil in a pan over medium heat. Cook patties in batches until golden on both sides and hot through.", "Drain briefly on kitchen paper and serve with yogurt or tahini sauce."],
    ),
    (
        "kr_kimbap", "Vegetable Kimbap", "South Korea", "🇰🇷", "Snack", 25, 15, 4, "Medium",
        "Korean seaweed rice rolls filled with egg, carrot, cucumber and spinach.",
        ["300 g cooked short-grain rice", "4 nori sheets", "2 eggs", "1 carrot, cut into thin strips", "0.5 cucumber, cut into strips", "100 g spinach", "1 tsp sesame oil", "1 tsp sesame seeds", "salt to taste"],
        ["Season warm rice with sesame oil, sesame seeds and a little salt. Cool until just warm.", "Cook carrot strips briefly in a pan. Wilt spinach and squeeze dry.", "Cook eggs as a thin omelette, cool and cut into strips.", "Place a nori sheet shiny-side down on a bamboo mat. Spread a thin layer of rice over it, leaving a border.", "Arrange egg and vegetables in a line near the edge. Roll tightly using the mat.", "Brush the roll lightly with sesame oil, ask an adult to portion the rolls safely before serving."],
    ),
    (
        "ph_pancit", "Pancit Bihon", "Philippines", "🇵🇭", "Main course", 15, 15, 4, "Easy",
        "Stir-fried rice noodles with vegetables, chicken and a bright squeeze of citrus.",
        ["200 g rice vermicelli", "200 g cooked chicken, shredded", "1 carrot, julienned", "150 g cabbage, shredded", "2 cloves garlic, minced", "2 tbsp soy sauce", "250 ml chicken stock", "1 tbsp oil", "1 lemon or calamansi"],
        ["Soak noodles according to the packet instructions, then drain.", "Heat oil in a wok or large pan. Cook garlic briefly, then add carrot and cabbage.", "Add chicken, soy sauce and stock. Bring to a simmer.", "Add noodles and toss gently until they absorb the liquid and are hot throughout.", "Serve with lemon or calamansi squeezed over the top."],
    ),
    (
        "se_cinnamon_buns", "Swedish Cinnamon Buns", "Sweden", "🇸🇪", "Dessert", 25, 15, 8, "Medium",
        "Soft yeasted buns with a cinnamon-butter filling and a little pearl sugar.",
        ["300 g bread flour", "1 tsp instant yeast", "150 ml warm milk", "35 g sugar", "40 g softened butter", "0.5 tsp ground cardamom", "1 pinch salt", "30 g butter for filling", "2 tbsp brown sugar", "1 tsp cinnamon", "1 egg for brushing"],
        ["Mix flour, yeast, milk, sugar, butter, cardamom and salt into a soft dough. Knead until smooth.", "Cover and leave in a warm place until doubled, about 1 hour.", "Mix filling butter, brown sugar and cinnamon.", "Roll dough into a rectangle. Spread with filling, fold and cut into strips. Twist each strip into a bun.", "Place on a lined tray, cover and rise for 25 minutes. Heat oven to 200°C.", "Brush with beaten egg and bake for 12–15 minutes until golden. Cool before serving."],
    ),

    (
        "xk_byrek_spinaq", "Byrek me Spinaq dhe Djathë", "Kosovo / Albania", "🇽🇰", "Main course", 25, 40, 6, "Medium",
        "Flaky baked pastry filled with spinach, white cheese and eggs.",
        ["500 g ready-made filo pastry", "600 g fresh spinach", "250 g white cheese, crumbled", "2 eggs", "100 ml plain yogurt", "100 ml milk", "80 ml oil", "salt and black pepper to taste"],
        ["Heat the oven to 190°C. Wash the spinach, let it drain, then squeeze out excess water and roughly chop it.", "Mix the spinach with the crumbled white cheese, eggs, yogurt, salt and pepper.", "Lightly grease a baking dish. Lay in half of the filo sheets, brushing each lightly with oil.", "Spread the spinach filling evenly over the pastry.", "Cover with the remaining filo sheets, brushing lightly with oil between layers. Tuck in the edges.", "Mix the milk with a little of the remaining oil and spoon it over the top. Bake for 35–40 minutes until golden.", "Leave the byrek to rest for 10 minutes before serving."],
    ),
    (
        "xk_byrek_djathe", "Byrek me Djathë", "Kosovo / Albania", "🇽🇰", "Main course", 20, 35, 6, "Easy",
        "A golden, flaky pie with a creamy white-cheese filling.",
        ["500 g filo pastry", "350 g white cheese, crumbled", "2 eggs", "150 g plain yogurt", "100 ml milk", "80 ml oil", "black pepper to taste"],
        ["Heat the oven to 190°C and lightly grease a baking dish.", "In a bowl, mix the white cheese, eggs, yogurt and black pepper.", "Place half of the filo sheets in the dish, brushing each lightly with oil.", "Spread the cheese filling over the pastry.", "Add the remaining filo sheets, brushing lightly with oil between layers. Fold the edges inward.", "Mix the milk with a little oil and spoon it over the top. Bake for 30–35 minutes until crisp and golden.", "Rest for 10 minutes, then serve warm."],
    ),
    (
        "xk_byrek_mish", "Byrek me Mish", "Kosovo / Albania", "🇽🇰", "Main course", 25, 40, 6, "Medium",
        "A savoury layered pastry filled with seasoned minced beef and onion.",
        ["500 g filo pastry", "400 g lean ground beef", "1 onion, finely chopped", "2 tbsp oil", "1 tsp paprika", "150 ml plain yogurt", "1 egg", "salt and black pepper to taste"],
        ["Heat the oven to 190°C. With an adult's help, cook the onion in oil in a pan until soft.", "Add the ground beef and paprika. Cook, stirring, until the beef is fully cooked. Season and let the filling cool slightly.", "Mix the yogurt and egg in a small bowl.", "Lightly grease a baking dish. Layer in half of the filo sheets, brushing lightly with oil between layers.", "Spread the beef filling evenly over the pastry, then cover with the remaining filo sheets.", "Brush the top with the yogurt mixture. Bake for 30–40 minutes until golden and hot throughout.", "Rest for 10 minutes before serving."],
    ),
    (
        "xk_torte_keksa_qumesht", "Tortë me Keksa dhe Qumësht", "Kosovo / Albania", "🇽🇰", "Dessert", 20, 10, 8, "Easy",
        "A no-bake layered dessert of milk-soaked biscuits and homemade vanilla custard.",
        ["250 g plain tea biscuits", "1 litre milk for the custard", "200 ml milk for dipping the biscuits", "100 g sugar", "100 g plain flour", "1 tbsp cornflour", "1 tsp vanilla extract or vanilla sugar", "20 g butter", "2 tbsp cocoa or chocolate shavings for topping (optional)"],
        ["Set out a rectangular serving dish. Pour the smaller amount of milk into a shallow bowl for dipping the biscuits.", "With an adult's help, warm the litre of milk in a saucepan. In a separate bowl, whisk the sugar, flour, cornflour and vanilla with a little cold milk until smooth.", "Slowly whisk the flour mixture into the warm milk. Stir over low heat until the custard thickens. Remove from the heat and stir in the butter.", "Briefly dip each biscuit in the milk and arrange a single layer in the dish.", "Spread a layer of warm custard over the biscuits. Repeat the biscuit and custard layers until the ingredients are used, finishing with custard.", "Sprinkle with cocoa or chocolate shavings if you like. Cool, then refrigerate for at least 2–3 hours until set.", "Keep chilled and serve in slices."],
    ),
    (
        "xk_bombica_keksa", "Bombica me Keksa dhe Kokos", "Kosovo / Albania", "🇽🇰", "Dessert", 25, 5, 12, "Easy",
        "Chocolate biscuit bites rolled in coconut. No oven needed.",
        ["400 g finely crushed plain biscuits", "250 ml milk", "100 g butter", "3 tbsp cocoa powder", "4 tbsp sugar", "100 g desiccated coconut", "50 g ground walnuts (optional)"],
        ["Place the crushed biscuits, cocoa and sugar in a large mixing bowl. Stir to combine.", "With an adult's help, gently warm the milk and butter in a small saucepan until the butter melts. Do not let it boil.", "Pour the warm milk mixture over the biscuit crumbs. Add walnuts if using and mix until the mixture holds together.", "Let the mixture cool until comfortable to handle. Shape small portions into balls.", "Roll each ball in coconut until coated.", "Place on a tray and chill for about 1 hour until firm. Keep refrigerated."],
    ),
    (
        "xk_petulla", "Petulla", "Kosovo / Albania", "🇽🇰", "Breakfast", 15, 15, 4, "Easy",
        "Soft, simple Albanian-style fritters, delicious with yogurt, cheese or jam.",
        ["250 g plain flour", "200 ml plain yogurt", "1 egg", "1 tsp baking powder", "0.5 tsp salt", "2 tbsp water if needed", "a little oil for the pan"],
        ["Whisk the yogurt and egg together in a mixing bowl.", "Stir in the flour, baking powder and salt until you have a thick, spoonable batter. Add a little water if it is too stiff.", "With an adult's help, warm a thin layer of oil in a frying pan over medium-low heat.", "Spoon small portions of batter into the pan, leaving space between them.", "Cook until the underside is golden and the top begins to set. Turn each fritter and cook the other side until fully cooked.", "Serve warm with yogurt, white cheese, honey or jam."],
    ),
    (
        "xk_pite_preshe", "Pite me Presh", "Kosovo / Albania", "🇽🇰", "Main course", 25, 40, 6, "Medium",
        "A comforting leek pie with soft onion, white cheese and flaky pastry.",
        ["500 g ready-made filo pastry", "3 large leeks, washed and thinly sliced", "1 onion, chopped", "200 g white cheese, crumbled", "2 eggs", "100 g plain yogurt", "80 ml oil", "salt and black pepper to taste"],
        ["Heat the oven to 190°C. Wash the leeks carefully and let them drain.", "With an adult's help, cook the onion and leeks in a little oil over medium-low heat until soft. Let them cool.", "Mix the cooled leek mixture with the white cheese, eggs, yogurt and pepper. Taste before adding salt because the cheese may already be salty.", "Lightly grease a baking dish and layer in half of the filo sheets, brushing lightly with oil.", "Spread the leek filling over the pastry, then cover with the remaining sheets, brushing lightly with oil between layers.", "Bake for 35–40 minutes until crisp and golden. Rest for 10 minutes before serving."],
    ),
    (
        "xk_speca_mbushur", "Speca të Mbushur", "Kosovo / Albania", "🇽🇰", "Main course", 25, 50, 4, "Medium",
        "Bell peppers filled with rice, herbs and a savoury tomato mixture.",
        ["4 large bell peppers", "150 g rice, rinsed", "1 onion, chopped", "200 g chopped tomatoes", "2 tbsp oil", "1 tsp sweet paprika", "2 tbsp chopped parsley", "350 ml vegetable stock or water", "salt and black pepper to taste"],
        ["Heat the oven to 190°C. Arrange the peppers in an ovenproof dish.", "With an adult's help, soften the onion in oil in a pan.", "Stir in the rice, tomatoes, paprika, parsley, salt and pepper. Add a small splash of stock and mix.", "Spoon the filling into the peppers, leaving a little room at the top for the rice to expand.", "Pour the remaining stock around the peppers in the dish.", "Cover loosely with foil and bake for 35 minutes. Remove the foil and bake for another 10–15 minutes, until the peppers are tender and the rice is fully cooked.", "Let them cool slightly before serving."],
    ),
    (
        "xk_trilece", "Trileçe", "Albania / Balkans", "🇦🇱", "Dessert", 25, 25, 8, "Medium",
        "A soft sponge cake soaked in a three-milk mixture and topped with caramel.",
        ["4 eggs", "150 g sugar", "150 g plain flour", "1 tsp baking powder", "250 ml milk", "200 ml evaporated milk", "200 ml cooking cream", "150 g caramel sauce"],
        ["Heat the oven to 180°C and line a rectangular baking tin.", "Separate the eggs. Whisk the egg whites until foamy, then gradually add half the sugar and whisk until glossy.", "In another bowl, whisk the yolks with the remaining sugar. Fold in the flour and baking powder, then gently fold in the egg whites.", "Pour the batter into the tin and bake for about 20–25 minutes, until the centre springs back. Cool completely.", "Mix the milk, evaporated milk and cream. Poke small holes over the cooled sponge and slowly pour the milk mixture over it.", "Refrigerate for at least 3 hours so the cake can absorb the milk.", "Spread caramel sauce over the top, chill again briefly, then cut into squares and serve."],
    ),
    (
        "xk_mantia", "Mantia", "Kosovo", "🇽🇰", "Main course", 35, 30, 6, "Medium",
        "Small baked pastry parcels filled with seasoned minced beef, often served with yogurt.",
        ["500 g filo pastry", "350 g lean ground beef", "1 onion, finely chopped", "2 tbsp plain yogurt", "2 tbsp oil", "1 tsp paprika", "150 g plain yogurt for serving", "salt and black pepper to taste"],
        ["Heat the oven to 190°C and lightly grease a baking tray.", "With an adult's help, cook the onion in a pan with a little oil until soft. Add the ground beef and paprika and cook until fully cooked. Season and cool.", "Mix the two tablespoons of yogurt into the cooled filling.", "Cut or arrange the filo pastry into small squares. Place a little filling in the centre of each square.", "Fold the pastry around the filling to make small parcels and place them close together on the tray.", "Brush the tops lightly with oil and bake for 25–30 minutes until crisp and golden.", "Serve warm with plain yogurt."],
    ),
]


# New discovery recipes: a mix of café/restaurant copycat-style favourites
# and everyday dishes, so Random Bite has more variety than one category.
DISCOVERY_RECIPE_DATA = [
    (
        "copycat_caramel_frappuccino", "Caramel Frappuccino-Style Blended Coffee", "Café-style", "☕", "Drinks", 10, 0, 2, "Easy",
        "A chilled, creamy blended coffee with caramel and a whipped-cream finish. A homemade café-style version.",
        ["300 ml cold milk", "180 g ice cubes", "120 ml cooled strong coffee", "2 tbsp caramel sauce, plus extra to drizzle", "2 tbsp sugar", "4 tbsp whipped cream", "1/4 tsp vanilla extract"],
        ["Let the coffee cool completely before blending.", "Add the milk, cold coffee, ice, caramel sauce, sugar and vanilla to a blender.", "Blend until smooth and slushy. If it is too thick, add a splash of milk; if too thin, add a little more ice.", "Pour into two glasses, top with whipped cream and drizzle with caramel sauce."]
    ),
    (
        "copycat_cappuccino", "Classic Café Cappuccino", "Café-style", "☕", "Drinks", 8, 3, 1, "Medium",
        "Espresso topped with steamed milk and a thick layer of foamy milk. A home café classic.",
        ["30 ml espresso or 60 ml very strong coffee", "120 ml milk", "1 pinch cocoa powder or cinnamon (optional)"],
        ["Prepare the espresso or strong coffee and pour it into a warm cup.", "Warm the milk in a small saucepan until steaming, not boiling.", "Froth the warm milk with a milk frother or whisk until a thick foam forms.", "Pour the warm milk into the coffee, then spoon the foam over the top.", "Dust lightly with cocoa or cinnamon if desired."]
    ),
    (
        "copycat_iced_mocha", "Iced Chocolate Mocha", "Café-style", "🧋", "Drinks", 8, 0, 2, "Easy",
        "Cold coffee, chocolate and milk poured over ice for a café-style iced mocha.",
        ["240 ml cold milk", "120 ml cooled strong coffee", "2 tbsp chocolate syrup", "1 tsp sugar (optional)", "1 cup ice cubes", "2 tbsp whipped cream (optional)"],
        ["Stir the chocolate syrup into the cooled coffee until combined.", "Divide the ice between two glasses.", "Pour the chocolate-coffee mixture over the ice, then add the milk.", "Stir, taste and add sugar if needed. Finish with whipped cream if you like."]
    ),
    (
        "copycat_vanilla_cold_brew", "Vanilla Sweet Cream-Style Cold Coffee", "Café-style", "🧋", "Drinks", 8, 0, 2, "Easy",
        "Smooth cold coffee with a lightly sweet vanilla cream topping.",
        ["300 ml chilled strong brewed coffee", "100 ml cold milk", "60 ml whipping cream", "1 tbsp sugar or simple syrup", "1/2 tsp vanilla extract", "1 cup ice cubes"],
        ["Mix the cold milk, cream, sugar and vanilla in a small jug until the sugar dissolves.", "Fill two glasses with ice and divide the chilled coffee between them.", "Slowly pour the vanilla cream mixture over the coffee.", "Stir before drinking. Keep any extra cream mixture refrigerated and use it the same day."]
    ),
    (
        "copycat_strawberry_refresher", "Strawberry Café Refresher", "Café-style", "🍓", "Drinks", 12, 0, 2, "Easy",
        "A bright strawberry and citrus iced drink inspired by café refreshers.",
        ["150 g strawberries, hulled", "300 ml cold water", "120 ml white grape juice", "2 tbsp lemon juice", "1 tbsp sugar or honey", "1 cup ice", "4 thin strawberry slices"],
        ["Blend the strawberries with 100 ml of the water until smooth, then strain if you prefer a smoother drink.", "Stir the strawberry mixture with the remaining water, grape juice, lemon juice and sugar.", "Taste and adjust the sweetness with a little more water or lemon juice.", "Pour over ice and add strawberry slices."]
    ),
    (
        "copycat_chocolate_chip_cookie", "Bakery-Style Chocolate Chip Cookies", "Bakery-style", "🍪", "Dessert", 15, 11, 12, "Easy",
        "Soft-centred cookies with golden edges and plenty of chocolate chips.",
        ["115 g softened butter", "100 g brown sugar", "50 g white sugar", "1 egg", "1 tsp vanilla extract", "180 g plain flour", "1/2 tsp baking soda", "1/4 tsp salt", "150 g chocolate chips"],
        ["Heat the oven to 180°C and line a baking tray with baking paper.", "Cream the butter and both sugars until smooth. Mix in the egg and vanilla.", "In a second bowl, stir together the flour, baking soda and salt. Add to the butter mixture and mix just until combined.", "Fold in the chocolate chips. Place tablespoon-sized portions on the tray, leaving space between them.", "Bake for 9–11 minutes until the edges are lightly golden. Ask an adult for help with the hot tray.", "Leave the cookies on the tray for 5 minutes, then move them to a rack to cool."]
    ),
    (
        "copycat_chicken_burger", "Crispy Café-Style Chicken Burger", "Restaurant-style", "🍔", "Main course", 20, 15, 2, "Medium",
        "A crunchy chicken burger with lettuce and a quick creamy tangy sauce.",
        ["2 small boneless chicken pieces", "100 ml buttermilk or plain yogurt thinned with 1 tbsp water", "80 g plain flour", "1/2 tsp paprika", "1/2 tsp garlic powder", "1/4 tsp black pepper", "2 burger buns", "2 lettuce leaves", "4 tomato slices", "2 tbsp mayonnaise", "1 tsp ketchup", "1/2 tsp mustard"],
        ["Mix the mayonnaise, ketchup and mustard in a small bowl and refrigerate.", "Place the chicken in the buttermilk or thinned yogurt. In another bowl, mix flour, paprika, garlic powder and pepper.", "Coat each chicken piece in the flour mixture. For extra crunch, dip it back into the buttermilk and coat once more.", "With an adult's help, cook the chicken in a lightly oiled frying pan over medium heat until fully cooked through and golden. Use a food thermometer if available; chicken should reach 74°C in the centre.", "Toast the buns lightly. Spread the sauce on each bun and add lettuce, chicken and tomato.", "Close the burgers and serve while warm."]
    ),
    (
        "regular_creamy_mushroom_pasta", "Creamy Mushroom Pasta", "Everyday favourite", "🍝", "Main course", 10, 20, 3, "Easy",
        "A quick pasta with garlic mushrooms and a creamy Parmesan sauce.",
        ["300 g fettuccine or penne", "250 g mushrooms, sliced", "2 cloves garlic, minced", "1 tbsp olive oil", "20 g butter", "150 ml cooking cream", "50 g grated Parmesan", "2 tbsp chopped parsley", "salt and black pepper to taste"],
        ["Cook the pasta in a large pot of salted water according to the packet. Save a small cup of pasta water before draining.", "Heat the olive oil and butter in a frying pan. Add the mushrooms and cook until softened and lightly browned.", "Add the garlic and cook for 30 seconds, stirring so it does not burn.", "Pour in the cream and simmer gently for 2–3 minutes. Stir in the Parmesan.", "Add the drained pasta and a splash of pasta water. Toss until coated, then season and finish with parsley."]
    ),
    (
        "regular_banana_pancakes", "Fluffy Banana Pancakes", "Everyday favourite", "🥞", "Breakfast", 10, 12, 3, "Easy",
        "Soft pancakes naturally sweetened with ripe banana.",
        ["1 ripe banana", "1 egg", "180 ml milk", "150 g plain flour", "2 tsp baking powder", "1 tbsp melted butter", "1/2 tsp vanilla extract", "1 pinch salt", "1 tsp oil for the pan"],
        ["Mash the banana in a mixing bowl until mostly smooth.", "Whisk in the egg, milk, melted butter and vanilla.", "Add the flour, baking powder and salt. Stir just until combined; do not overmix.", "Warm a lightly oiled frying pan over medium-low heat.", "Spoon in small portions of batter. When bubbles appear and the edges look set, flip and cook the other side until golden.", "Serve with sliced fruit or yogurt."]
    ),
    (
        "regular_garlic_bread", "Cheesy Garlic Bread", "Everyday favourite", "🥖", "Snack", 8, 12, 4, "Easy",
        "Toasted bread with garlic butter, parsley and melted cheese.",
        ["1 small baguette", "50 g softened butter", "2 cloves garlic, finely minced", "1 tbsp chopped parsley", "80 g grated mozzarella", "20 g grated Parmesan"],
        ["Heat the oven to 190°C and line a baking tray.", "Mix the softened butter with garlic and parsley.", "Slice the baguette lengthways and spread the garlic butter over the cut sides.", "Sprinkle with mozzarella and Parmesan.", "Bake for 8–12 minutes until the cheese melts and the edges turn golden. Let it cool slightly before slicing."]
    ),
    (
        "regular_mac_cheese", "Creamy Macaroni and Cheese", "Everyday favourite", "🧀", "Main course", 10, 20, 4, "Easy",
        "Macaroni folded through a smooth cheddar cheese sauce.",
        ["300 g macaroni", "30 g butter", "25 g plain flour", "400 ml milk", "150 g grated cheddar", "1/2 tsp mustard (optional)", "salt and black pepper to taste"],
        ["Cook the macaroni in a large pot according to the packet, then drain.", "Melt the butter in a saucepan over low heat. Stir in the flour and cook for 1 minute.", "Gradually whisk in the milk until smooth. Stir gently until the sauce thickens.", "Remove the pan from the heat and stir in the cheddar and mustard until melted.", "Add the macaroni, season and stir until every piece is coated. Serve warm."]
    ),
    (
        "regular_chocolate_lava_cake", "Chocolate Lava Cakes", "Everyday favourite", "🍫", "Dessert", 15, 12, 4, "Medium",
        "Small chocolate cakes with a soft, molten centre. Best served warm.",
        ["100 g dark chocolate", "100 g butter", "2 eggs", "2 egg yolks", "60 g sugar", "30 g plain flour", "1 tsp butter for ramekins", "1 tsp cocoa powder for ramekins"],
        ["With an adult's help, heat the oven to 200°C. Butter four small oven-safe ramekins and dust with cocoa powder.", "Melt the chocolate and butter together gently, then let the mixture cool slightly.", "Whisk the eggs, yolks and sugar until slightly thickened.", "Fold the chocolate mixture into the eggs, then fold in the flour just until combined.", "Divide between the ramekins and bake for about 10–12 minutes. The edges should be set while the centres remain soft.", "Rest for 1 minute, loosen the edges carefully and turn onto plates with adult help. Serve warm."]
    ),
]


def build_extra_recipe(row):
    rid, name, country, flag, category, prep, cook, servings, difficulty, description, ingredients, steps = row
    return {
        "id": rid, "name": name, "country": country, "flag": flag,
        "category": category, "prep": prep, "cook": cook, "servings": servings,
        "difficulty": difficulty, "description": description,
        "ingredients": [parse_ingredient_line(line) for line in ingredients],
        "steps": list(steps), "favorite": False, "custom": False,
    }

EXTRA_RECIPES = [build_extra_recipe(row) for row in EXTRA_RECIPE_DATA]
EXTRA_RECIPES += [build_extra_recipe(row) for row in DISCOVERY_RECIPE_DATA]

# A further 73 curated dishes bring the complete shipped collection to 150.
# Method templates keep the cookbook compact while giving each dish its own
# ingredients, timings, equipment suggestions, and practical instructions.
WORLD_RECIPE_ROWS = [
    ("it_margherita", "Pizza Margherita", "Italy", "🇮🇹", "Main course", "bake", 20, 15, 4, "A thin pizza topped with tomato, mozzarella and basil.", ["250 g pizza dough", "120 g tomato passata", "150 g mozzarella", "6 fresh basil leaves", "1 tbsp olive oil", "salt to taste"], "Spread the tomato thinly, leave a small border, then add torn mozzarella. Finish with basil after baking."),
    ("it_lasagna", "Lasagna al Forno", "Italy", "🇮🇹", "Main course", "bake", 30, 45, 6, "Layers of pasta, tomato sauce and a creamy cheese topping.", ["9 lasagna sheets", "400 g lean ground beef or lentils", "500 g tomato pasta sauce", "250 g ricotta", "150 g grated mozzarella", "40 g grated Parmesan"], "Layer sauce, pasta and ricotta in a baking dish; finish with mozzarella and Parmesan."),
    ("it_fettuccine_alfredo", "Fettuccine Alfredo", "Italy", "🇮🇹", "Main course", "pasta", 10, 15, 4, "Ribbon pasta coated in a creamy Parmesan sauce.", ["350 g fettuccine", "150 ml cooking cream", "40 g butter", "70 g grated Parmesan", "black pepper to taste"], "Warm butter and cream gently, stir in Parmesan, then coat the drained pasta with a splash of pasta water."),
    ("it_pesto_pasta", "Pesto Pasta", "Italy", "🇮🇹", "Main course", "pasta", 10, 12, 4, "Pasta tossed with basil pesto and a little Parmesan.", ["350 g pasta", "100 g basil pesto", "40 g grated Parmesan", "1 tbsp olive oil", "8 cherry tomatoes, halved"], "Stir pesto through hot pasta with a spoonful of pasta water; add tomatoes and Parmesan."),
    ("it_gnocchi_tomato", "Gnocchi al Pomodoro", "Italy", "🇮🇹", "Main course", "pasta", 10, 15, 3, "Soft potato dumplings served in a simple tomato sauce.", ["500 g potato gnocchi", "300 g tomato passata", "1 clove garlic, minced", "1 tbsp olive oil", "30 g grated Parmesan", "fresh basil"], "Simmer passata with garlic and oil, boil gnocchi until they float, then fold them gently into the sauce."),
    ("it_bruschetta", "Tomato Bruschetta", "Italy", "🇮🇹", "Snack", "toast", 10, 5, 4, "Toasted bread with chopped tomato, basil and olive oil.", ["1 small baguette", "3 ripe tomatoes, diced", "1 tbsp olive oil", "6 basil leaves, torn", "1 small garlic clove", "salt and pepper"], "Toast the bread, rub lightly with garlic, then spoon the seasoned tomato mixture over each slice."),
    ("it_focaccia", "Rosemary Focaccia", "Italy", "🇮🇹", "Bread", "bread", 20, 25, 8, "Soft, dimpled Italian bread with olive oil and rosemary.", ["400 g strong white flour", "7 g dried yeast", "300 ml warm water", "3 tbsp olive oil", "1 tsp salt", "1 tbsp rosemary"], "Mix and knead a soft dough, let it rise until doubled, press into an oiled tray, dimple with fingertips and bake until golden."),
    ("it_tiramisu", "Tiramisu", "Italy", "🇮🇹", "Dessert", "chill", 25, 0, 8, "Coffee-soaked sponge fingers layered with a mascarpone cream.", ["200 g sponge fingers", "250 g mascarpone", "200 ml whipping cream", "150 ml cooled coffee", "2 tbsp sugar", "1 tbsp cocoa powder"], "Whip cream with sugar, fold through mascarpone, briefly dip sponge fingers in coffee, layer with cream and dust with cocoa; chill."),
    ("it_panna_cotta", "Vanilla Panna Cotta", "Italy", "🇮🇹", "Dessert", "chill", 15, 5, 4, "A smooth vanilla cream dessert served chilled.", ["400 ml cooking cream", "100 ml milk", "50 g sugar", "1 tsp vanilla extract", "2 tsp powdered gelatin", "2 tbsp cold water"], "Bloom gelatin in cold water, warm cream, milk, sugar and vanilla, stir in gelatin until dissolved, pour into cups and chill until set."),
    ("it_caprese", "Insalata Caprese", "Italy", "🇮🇹", "Salad", "salad", 10, 0, 2, "Tomato, mozzarella and basil with a simple olive-oil dressing.", ["2 large tomatoes", "200 g fresh mozzarella", "8 basil leaves", "1 tbsp olive oil", "black pepper"], "Slice tomato and mozzarella, arrange in alternating layers, add basil and drizzle with olive oil."),
    ("fr_onion_soup", "French Onion Soup", "France", "🇫🇷", "Soup", "soup", 15, 45, 4, "Slow-cooked onions in a savoury broth with toasted bread.", ["4 onions, thinly sliced", "1 tbsp butter", "1 tbsp olive oil", "1 litre vegetable stock", "4 slices baguette", "80 g grated Gruyère"], "Cook onions slowly until deeply golden, add stock and simmer, then serve with toasted baguette and melted cheese."),
    ("fr_croque_monsieur", "Croque Monsieur", "France", "🇫🇷", "Snack", "pan", 10, 10, 2, "A toasted ham-and-cheese sandwich with a crisp golden top.", ["4 slices sandwich bread", "2 slices cooked ham", "80 g grated Gruyère", "2 tbsp milk", "1 tsp butter", "1 tsp mustard"], "Spread mustard on bread, add ham and cheese, close the sandwich and toast in a buttered pan until golden and the cheese melts."),
    ("fr_quiche_lorraine", "Quiche Lorraine", "France", "🇫🇷", "Main course", "bake", 20, 35, 6, "A savoury pastry tart with a creamy egg filling.", ["1 ready-made shortcrust pastry case", "3 eggs", "180 ml milk", "100 g cooked turkey bacon or mushrooms", "80 g grated cheese", "black pepper"], "Whisk eggs and milk, add the filling, pour into the pastry case and bake until the centre is set."),
    ("fr_chocolate_mousse", "Chocolate Mousse", "France", "🇫🇷", "Dessert", "chill", 20, 5, 4, "An airy chocolate dessert served in small cups.", ["150 g dark chocolate", "3 eggs, separated", "1 tbsp sugar", "100 ml whipping cream"], "Melt chocolate gently and cool slightly, whisk yolks into it, fold in whipped whites and cream, then chill until set."),
    ("fr_madeleines", "Madeleines", "France", "🇫🇷", "Dessert", "bake", 15, 12, 12, "Small buttery sponge cakes with a delicate shell shape.", ["100 g plain flour", "2 eggs", "90 g sugar", "90 g melted butter", "1 tsp baking powder", "1 tsp lemon zest"], "Whisk eggs and sugar, fold in flour and baking powder, add butter and zest, spoon into a greased madeleine tray and bake until golden."),
    ("gr_moussaka", "Greek Moussaka", "Greece", "🇬🇷", "Main course", "bake", 35, 50, 6, "Layers of aubergine, spiced tomato filling and creamy topping.", ["2 aubergines, sliced", "400 g lean ground beef or lentils", "1 onion, chopped", "400 g chopped tomatoes", "300 ml béchamel sauce", "40 g grated cheese"], "Soften aubergine slices, cook the onion and filling with tomatoes, layer with béchamel and cheese, then bake until bubbling."),
    ("gr_souvlaki", "Chicken Souvlaki", "Greece", "🇬🇷", "Main course", "pan", 15, 12, 4, "Greek-style chicken pieces with lemon, oregano and warm bread.", ["500 g chicken breast, cubed", "2 tbsp olive oil", "1 lemon", "1 tsp dried oregano", "2 pita breads", "cucumber and tomato to serve"], "Coat chicken with oil, lemon and oregano, cook in a pan until fully cooked, then serve in warm pita with vegetables."),
    ("gr_tzatziki", "Tzatziki", "Greece", "🇬🇷", "Sauce", "salad", 10, 0, 4, "Cool yogurt, cucumber and garlic dip.", ["250 g thick Greek yogurt", "1 cucumber, grated and squeezed", "1 small garlic clove, crushed", "1 tbsp olive oil", "1 tsp lemon juice", "fresh dill"], "Grate and squeeze the cucumber, stir it into yogurt with garlic, oil, lemon and dill, then chill."),
    ("me_hummus", "Classic Hummus", "Levant", "🌍", "Snack", "salad", 10, 0, 4, "A creamy chickpea dip with tahini and lemon.", ["1 can chickpeas, drained", "2 tbsp tahini", "1 lemon, juiced", "1 small garlic clove", "2 tbsp olive oil", "2 tbsp cold water"], "Blend chickpeas, tahini, lemon and garlic, add cold water until smooth, then drizzle with olive oil."),
    ("me_tabbouleh", "Tabbouleh", "Lebanon", "🇱🇧", "Salad", "salad", 20, 0, 4, "A bright parsley salad with tomato, bulgur and lemon.", ["100 g fine bulgur", "1 large bunch parsley, finely chopped", "2 tomatoes, diced", "2 spring onions", "2 tbsp lemon juice", "2 tbsp olive oil"], "Soak bulgur until tender and drain, finely chop the vegetables and herbs, then toss everything with lemon and olive oil."),
    ("me_kofta", "Beef Kofta", "Middle East", "🌍", "Main course", "pan", 15, 12, 4, "Seasoned minced-beef patties with herbs and warm spices.", ["450 g lean ground beef", "1 small onion, grated", "2 tbsp chopped parsley", "1 tsp cumin", "1 tsp paprika", "1 tbsp oil"], "Mix beef with onion and spices, shape into small oval patties, then cook in a lightly oiled pan until fully cooked."),
    ("tr_pide", "Turkish Cheese Pide", "Türkiye", "🇹🇷", "Bread", "bake", 20, 18, 4, "Boat-shaped flatbread with a warm cheese filling.", ["300 g pizza dough", "150 g grated mozzarella", "80 g feta", "1 egg", "1 tbsp chopped parsley"], "Shape dough into long ovals, pinch the ends into boats, fill with cheese and bake until the crust is golden; add egg near the end if desired."),
    ("in_biryani", "Vegetable Biryani", "India", "🇮🇳", "Main course", "rice", 20, 30, 4, "Fragrant rice cooked with vegetables and warming spices.", ["300 g basmati rice", "1 carrot, diced", "100 g peas", "1 onion, sliced", "1 tsp garam masala", "600 ml vegetable stock", "2 tbsp oil"], "Rinse rice, soften onion and vegetables with spices, add rice and stock, cover and simmer gently until the rice is tender."),
    ("in_butter_chicken", "Butter Chicken", "India", "🇮🇳", "Main course", "pan", 20, 25, 4, "Chicken pieces in a mild tomato, butter and cream sauce.", ["500 g chicken breast, cubed", "300 g tomato passata", "2 tbsp butter", "100 ml cooking cream", "1 tsp garam masala", "1 tsp paprika"], "Cook chicken pieces in a pan until done, add passata and spices, simmer, then stir in butter and cream."),
    ("in_dal_tadka", "Dal Tadka", "India", "🇮🇳", "Main course", "soup", 10, 30, 4, "Soft lentils finished with a fragrant spiced oil.", ["200 g red lentils", "800 ml water", "1 tomato, chopped", "1 tsp turmeric", "1 tsp cumin seeds", "1 tbsp oil", "fresh coriander"], "Simmer rinsed lentils with water, tomato and turmeric until soft; warm cumin in oil and stir it through before serving."),
    ("in_garlic_naan", "Garlic Naan", "India", "🇮🇳", "Bread", "bread", 20, 15, 6, "Soft flatbreads brushed with garlic butter.", ["300 g plain flour", "120 g plain yogurt", "1 tsp instant yeast", "100 ml warm water", "1 tbsp oil", "2 garlic cloves, minced", "25 g butter"], "Mix flour, yogurt, yeast, water and oil into a soft dough, rest until puffy, shape into rounds and cook in a hot pan; brush with garlic butter."),
    ("in_pakora", "Vegetable Pakora", "India", "🇮🇳", "Snack", "fry", 15, 15, 4, "Crisp vegetable fritters in a spiced chickpea-flour batter.", ["150 g chickpea flour", "1 onion, thinly sliced", "1 potato, grated", "1 tsp cumin", "100 ml water", "oil for cooking"], "Mix vegetables and spices with chickpea flour, add enough water for a thick coating, then cook small portions in a pan until crisp and cooked through."),
    ("th_pad_thai", "Pad Thai", "Thailand", "🇹🇭", "Main course", "noodles", 20, 12, 3, "Stir-fried rice noodles with egg, vegetables and a tangy sauce.", ["200 g rice noodles", "2 eggs", "100 g bean sprouts", "2 spring onions", "2 tbsp soy sauce", "1 tbsp lime juice", "2 tbsp crushed peanuts"], "Soak noodles as directed, scramble egg in a wok or pan, add noodles and sauce, toss with sprouts and spring onion, and top with peanuts."),
    ("cn_veg_fried_rice", "Vegetable Fried Rice", "China", "🇨🇳", "Main course", "rice", 10, 12, 3, "Quick fried rice with vegetables and soy sauce.", ["400 g cooked chilled rice", "1 carrot, diced", "80 g peas", "2 spring onions", "1 tbsp soy sauce", "1 egg", "1 tbsp oil"], "Cook the vegetables in a hot pan, add the egg and stir, then add rice and soy sauce and toss until steaming hot."),
    ("jp_ramen", "Simple Miso Ramen", "Japan", "🇯🇵", "Soup", "soup", 10, 20, 2, "A comforting noodle soup with miso broth and vegetables.", ["2 portions ramen noodles", "800 ml vegetable stock", "2 tbsp miso paste", "100 g mushrooms, sliced", "1 carrot, thinly sliced", "2 spring onions", "1 egg, cooked"], "Simmer stock with mushrooms and carrot, whisk miso into a little hot broth then stir it back in, cook noodles separately and serve in the broth."),
    ("jp_gyoza", "Vegetable Gyoza", "Japan", "🇯🇵", "Snack", "pan", 25, 10, 4, "Japanese dumplings filled with cabbage and vegetables.", ["20 gyoza wrappers", "200 g finely chopped cabbage", "1 carrot, grated", "2 spring onions", "1 tsp soy sauce", "1 tsp sesame oil", "2 tbsp water"], "Mix the vegetables with soy and sesame oil, fill and seal wrappers, brown in a lightly oiled pan, add water and cover until the filling is cooked."),
    ("kr_japchae", "Korean Japchae", "South Korea", "🇰🇷", "Main course", "noodles", 20, 15, 4, "Glass noodles tossed with vegetables and a savoury sesame sauce.", ["200 g sweet-potato glass noodles", "1 carrot, cut into strips", "100 g spinach", "100 g mushrooms", "2 tbsp soy sauce", "1 tsp sesame oil", "1 tsp sesame seeds"], "Cook noodles according to the packet, soften vegetables in a pan, toss everything with soy and sesame oil, then sprinkle with sesame seeds."),
    ("vn_pho", "Vegetable Pho", "Vietnam", "🇻🇳", "Soup", "soup", 15, 25, 4, "A fragrant noodle soup with herbs, vegetables and warming spices.", ["200 g rice noodles", "1.2 litres vegetable stock", "1 onion, halved", "1 small piece ginger", "1 cinnamon stick", "2 star anise", "fresh herbs and lime"], "Simmer stock with onion, ginger and spices, strain if desired, cook noodles separately, then pour the hot broth over noodles and herbs."),
    ("vn_spring_rolls", "Fresh Vegetable Spring Rolls", "Vietnam", "🇻🇳", "Snack", "assemble", 25, 0, 4, "Fresh rice-paper rolls filled with crunchy vegetables and herbs.", ["8 rice-paper sheets", "100 g rice vermicelli, cooked", "1 carrot, cut into matchsticks", "1 cucumber, cut into matchsticks", "8 lettuce leaves", "fresh mint leaves", "sweet chilli dip"], "Dip one rice-paper sheet in warm water until pliable, add noodles and vegetables, fold in the sides and roll snugly; serve with dip."),
    ("cn_sweet_sour", "Sweet and Sour Chicken", "China", "🇨🇳", "Main course", "pan", 15, 18, 4, "Chicken and peppers coated in a sweet, tangy sauce.", ["450 g chicken breast, cubed", "1 red pepper, diced", "1 onion, diced", "150 g pineapple chunks", "3 tbsp sweet-and-sour sauce", "1 tbsp oil", "300 g cooked rice"], "Cook chicken in a pan until fully cooked, add pepper and onion, stir in pineapple and sauce, heat through and serve with rice."),
    ("jp_sushi_bowl", "Salmon-Free Sushi Bowl", "Japan", "🇯🇵", "Main course", "rice", 15, 15, 2, "A sushi-inspired rice bowl with cucumber, avocado and egg.", ["250 g sushi rice", "1 cucumber", "1 avocado", "2 eggs", "1 tbsp rice vinegar", "1 tsp sesame seeds", "soy sauce to serve"], "Cook and season rice with vinegar, prepare sliced cucumber and avocado, cook and slice the eggs, then arrange everything in bowls."),
    ("mx_quesadilla", "Cheese Quesadillas", "Mexico", "🇲🇽", "Snack", "pan", 10, 8, 2, "Crisp folded tortillas filled with melted cheese.", ["4 flour tortillas", "160 g grated cheese", "1 small pepper, diced", "2 tbsp sweetcorn", "1 tsp oil", "salsa to serve"], "Scatter cheese, pepper and corn over half of each tortilla, fold, then toast in a pan on both sides until crisp and the cheese melts."),
    ("mx_enchiladas", "Bean and Cheese Enchiladas", "Mexico", "🇲🇽", "Main course", "bake", 15, 25, 4, "Tortillas rolled around beans and cheese, baked in tomato sauce.", ["8 small tortillas", "1 can black beans, drained", "250 ml tomato enchilada sauce", "150 g grated cheese", "1 tsp cumin", "fresh coriander"], "Fill tortillas with beans and a little cheese, roll into a baking dish, cover with sauce and remaining cheese, then bake until bubbling."),
    ("mx_burrito", "Chicken Burrito Bowl", "Mexico", "🇲🇽", "Main course", "rice", 15, 15, 4, "A bowl of rice, seasoned chicken, beans and fresh toppings.", ["300 g rice", "400 g chicken breast", "1 tsp cumin", "1 tsp paprika", "1 can black beans", "1 tomato, diced", "1 avocado"], "Cook rice, season and cook chicken until done, warm beans, then arrange everything in bowls with tomato and avocado."),
    ("mx_nachos", "Loaded Nachos", "Mexico", "🇲🇽", "Snack", "bake", 10, 8, 4, "Tortilla chips baked with melted cheese and colourful toppings.", ["200 g tortilla chips", "120 g grated cheese", "100 g black beans", "1 tomato, diced", "2 tbsp sweetcorn", "2 tbsp plain yogurt", "salsa"], "Spread chips on a tray, add beans and cheese, bake until melted, then top with tomato, corn, yogurt and salsa."),
    ("mx_churros", "Cinnamon Churros", "Spain", "🇪🇸", "Dessert", "fry", 20, 15, 4, "Crisp dough sticks rolled in cinnamon sugar.", ["125 ml water", "40 g butter", "100 g plain flour", "1 egg", "2 tbsp sugar", "1 tsp cinnamon", "oil for cooking"], "Heat water and butter, stir in flour to make a dough, cool slightly and mix in egg; pipe short strips and cook carefully until golden, then roll in cinnamon sugar."),
    ("br_cheese_bread", "Pão de Queijo", "Brazil", "🇧🇷", "Snack", "bake", 15, 20, 8, "Chewy Brazilian cheese bread rolls.", ["250 g tapioca starch", "120 ml milk", "60 ml oil", "1 egg", "120 g grated cheese", "1 pinch salt"], "Warm milk and oil, stir into tapioca starch, cool, mix in egg and cheese, shape small balls and bake until puffed."),
    ("pe_lomo_saltado", "Lomo Saltado", "Peru", "🇵🇪", "Main course", "pan", 15, 15, 4, "A quick stir-fry of beef, onion and tomato served with rice.", ["400 g lean beef strips", "1 red onion, sliced", "2 tomatoes, wedges", "1 tbsp soy sauce", "1 tbsp vinegar", "300 g cooked rice", "fresh coriander"], "Cook beef strips in a hot pan, add onion and tomato, stir in soy and vinegar, and serve immediately with rice."),
    ("ar_empanadas", "Baked Cheese Empanadas", "Argentina", "🇦🇷", "Snack", "bake", 20, 20, 8, "Golden pastry pockets filled with cheese and herbs.", ["8 empanada pastry discs", "180 g grated cheese", "2 tbsp chopped spring onion", "1 egg, beaten", "black pepper"], "Place cheese and spring onion in pastry discs, fold and seal the edges, brush with egg and bake until golden."),
    ("ng_jollof", "Jollof Rice", "West Africa", "🌍", "Main course", "rice", 15, 30, 4, "A popular one-pot rice dish cooked in a tomato and pepper sauce.", ["300 g long-grain rice", "300 g tomato passata", "1 red pepper, blended", "1 onion, chopped", "500 ml vegetable stock", "1 tsp paprika", "1 tbsp oil"], "Cook onion in oil, add passata, pepper and paprika, simmer until thick, stir in rice and stock, cover and cook gently until tender."),
    ("ma_couscous", "Moroccan Vegetable Couscous", "Morocco", "🇲🇦", "Main course", "rice", 15, 20, 4, "Fluffy couscous with chickpeas and warmly spiced vegetables.", ["250 g couscous", "250 ml hot vegetable stock", "1 courgette, diced", "1 carrot, diced", "1 can chickpeas, drained", "1 tsp cumin", "1 tbsp olive oil"], "Simmer vegetables and chickpeas with cumin, pour hot stock over couscous and cover until fluffy, then serve together."),
    ("de_beef_stroganoff", "Beef Stroganoff", "Russia", "🇷🇺", "Main course", "pan", 15, 20, 4, "Tender beef strips and mushrooms in a creamy sauce.", ["400 g lean beef strips", "200 g mushrooms, sliced", "1 onion, sliced", "150 ml cooking cream", "1 tsp paprika", "1 tsp mustard", "300 g cooked noodles"], "Cook beef briefly in a hot pan and set aside, soften onion and mushrooms, stir in paprika, mustard and cream, then return beef until hot."),
    ("pl_pierogi", "Potato and Cheese Pierogi", "Poland", "🇵🇱", "Main course", "boil", 30, 10, 4, "Soft dumplings filled with mashed potato and cheese.", ["250 g plain flour", "120 ml warm water", "1 tbsp oil", "250 g mashed potato", "100 g cottage cheese", "1 small onion, cooked"], "Mix flour, water and oil into a dough, rest, roll and cut circles, fill with potato and cheese, seal and simmer until the dumplings float."),
    ("pl_apple_cake", "Polish Apple Cake", "Poland", "🇵🇱", "Dessert", "bake", 20, 40, 8, "A soft apple cake with cinnamon and a tender crumb.", ["250 g plain flour", "120 g butter", "120 g sugar", "2 eggs", "2 apples, sliced", "1 tsp baking powder", "1 tsp cinnamon"], "Cream butter and sugar, beat in eggs, fold in flour and baking powder, spread in a tin, arrange apples on top and bake until set."),
    ("se_meatballs", "Swedish Meatballs", "Sweden", "🇸🇪", "Main course", "pan", 20, 18, 4, "Small seasoned meatballs with a creamy pan sauce.", ["400 g lean ground beef or plant mince", "1 small onion, grated", "1 egg", "40 g breadcrumbs", "150 ml cooking cream", "150 ml vegetable stock", "1 tsp mustard"], "Mix mince with onion, egg and breadcrumbs, shape small meatballs, cook until done, then simmer briefly in a sauce of cream, stock and mustard."),
    ("se_cinnamon_buns", "Swedish Cinnamon Buns", "Sweden", "🇸🇪", "Dessert", "bread", 25, 20, 8, "Soft sweet rolls filled with cinnamon butter.", ["350 g plain flour", "7 g dried yeast", "180 ml warm milk", "40 g sugar", "40 g butter", "1 tbsp cinnamon", "1 tbsp pearl sugar"], "Mix and knead the dough, let it rise, roll out and spread with cinnamon butter, shape into buns, rise again and bake until golden."),
    ("ie_soda_bread", "Irish Soda Bread", "Ireland", "🇮🇪", "Bread", "bread", 10, 35, 8, "A quick, rustic loaf raised with baking soda instead of yeast.", ["400 g plain flour", "1 tsp baking soda", "1 tsp salt", "300 ml buttermilk"], "Mix dry ingredients, stir in buttermilk to make a soft dough, shape into a round loaf, score the top and bake until hollow-sounding when tapped."),
    ("uk_fish_pie", "Creamy Fish Pie", "United Kingdom", "🇬🇧", "Main course", "bake", 25, 30, 4, "Fish and peas in a creamy sauce under mashed potato.", ["400 g boneless white fish", "150 g peas", "250 ml milk", "1 tbsp flour", "500 g mashed potato", "30 g grated cheese"], "Make a simple milk sauce with flour, stir in fish and peas, transfer to a dish, top with mashed potato and cheese, then bake until bubbling."),
    ("uk_shortbread", "Scottish Shortbread", "Scotland", "🏴", "Dessert", "bake", 15, 25, 12, "Buttery biscuits with a delicate crumb.", ["250 g plain flour", "80 g sugar", "170 g softened butter", "1 pinch salt"], "Rub butter into flour and sugar, bring together into a dough, press into a tin, score into fingers and bake until pale golden."),
    ("us_mac_cheese", "Baked Mac and Cheese", "United States", "🇺🇸", "Main course", "pasta", 15, 20, 4, "Macaroni coated in cheese sauce with a crisp baked top.", ["300 g macaroni", "30 g butter", "2 tbsp flour", "400 ml milk", "150 g grated cheddar", "30 g breadcrumbs"], "Cook macaroni, make a butter-flour roux and whisk in milk, stir in cheese, combine with pasta, top with breadcrumbs and bake briefly until golden."),
    ("us_choc_chip_cookies", "Chocolate Chip Cookies", "United States", "🇺🇸", "Dessert", "bake", 15, 12, 16, "Soft-centred cookies with chocolate chips.", ["200 g plain flour", "100 g softened butter", "100 g brown sugar", "1 egg", "100 g chocolate chips", "1 tsp baking powder"], "Cream butter and sugar, mix in egg, fold in flour and baking powder, add chocolate chips, scoop onto a tray and bake until the edges are lightly golden."),
    ("us_brownies", "Chocolate Brownies", "United States", "🇺🇸", "Dessert", "bake", 15, 25, 9, "Rich chocolate squares with a soft middle.", ["150 g dark chocolate", "100 g butter", "150 g sugar", "2 eggs", "75 g plain flour", "1 tbsp cocoa powder"], "Melt chocolate and butter, whisk in sugar and eggs, fold in flour and cocoa, pour into a lined tin and bake until just set."),
    ("us_banana_bread", "Banana Bread", "United States", "🇺🇸", "Dessert", "bake", 15, 50, 8, "A moist loaf made with ripe bananas.", ["3 ripe bananas, mashed", "200 g plain flour", "100 g sugar", "1 egg", "60 g melted butter", "1 tsp baking powder"], "Mix mashed banana with egg, sugar and butter, fold in flour and baking powder, pour into a loaf tin and bake until a skewer comes out clean."),
    ("us_cheesecake", "Classic Baked Cheesecake", "United States", "🇺🇸", "Dessert", "bake", 25, 55, 10, "A creamy vanilla cheesecake on a biscuit base.", ["180 g digestive biscuits, crushed", "70 g melted butter", "500 g cream cheese", "120 g sugar", "2 eggs", "1 tsp vanilla", "100 g sour cream"], "Mix biscuit crumbs with butter and press into a tin, beat filling ingredients until smooth, pour over the base and bake gently until the centre still wobbles slightly; chill fully."),
    ("us_apple_crumble", "Apple Crumble", "United Kingdom", "🇬🇧", "Dessert", "bake", 15, 30, 6, "Soft cinnamon apples under a buttery crumb topping.", ["4 apples, sliced", "1 tsp cinnamon", "2 tbsp sugar", "120 g plain flour", "80 g cold butter", "60 g oats", "40 g sugar"], "Toss apples with cinnamon and sugar in a dish, rub flour and butter into crumbs, stir in oats and sugar, scatter over apples and bake until golden."),
    ("uk_rice_pudding", "Creamy Rice Pudding", "United Kingdom", "🇬🇧", "Dessert", "soup", 5, 35, 4, "Slow-cooked rice in sweetened milk with a little vanilla.", ["100 g pudding rice", "800 ml milk", "2 tbsp sugar", "1 tsp vanilla", "1 pinch cinnamon"], "Combine rice, milk and sugar in a saucepan, simmer gently while stirring often until creamy and tender, then add vanilla and cinnamon."),
    ("fr_french_toast", "French Toast", "France", "🇫🇷", "Breakfast", "breakfast", 10, 10, 2, "Bread dipped in egg and milk, then cooked until golden.", ["4 slices bread", "2 eggs", "80 ml milk", "1 tsp sugar", "1 pinch cinnamon", "1 tsp butter"], "Whisk eggs, milk, sugar and cinnamon, dip bread briefly, then cook in a buttered pan on both sides until golden and set."),
    ("us_omelette", "Cheese Omelette", "France", "🇫🇷", "Breakfast", "breakfast", 5, 7, 1, "A soft folded omelette filled with melted cheese.", ["2 eggs", "1 tbsp milk", "30 g grated cheese", "1 tsp butter", "salt and pepper"], "Whisk eggs and milk, pour into a warm buttered pan, gently move the set egg toward the centre, add cheese and fold when nearly set."),
    ("us_granola", "Honey Granola", "United States", "🇺🇸", "Breakfast", "bake", 10, 25, 8, "Crunchy baked oats with nuts, seeds and honey.", ["250 g rolled oats", "60 g chopped nuts", "2 tbsp seeds", "3 tbsp honey", "2 tbsp oil", "1 tsp cinnamon"], "Mix oats, nuts and seeds with honey, oil and cinnamon, spread on a tray and bake, stirring once, until golden; cool to crisp."),
    ("us_caesar_salad", "Chicken Caesar Salad", "United States", "🇺🇸", "Salad", "salad", 15, 12, 2, "Crisp lettuce with chicken, croutons and a creamy dressing.", ["1 romaine lettuce", "250 g chicken breast", "50 g croutons", "30 g Parmesan", "3 tbsp Caesar dressing", "1 tsp oil"], "Cook chicken thoroughly and let it rest, chop lettuce, toss with dressing and croutons, then top with sliced chicken and Parmesan."),
    ("us_coleslaw", "Creamy Coleslaw", "United States", "🇺🇸", "Salad", "salad", 15, 0, 6, "Shredded cabbage and carrot in a tangy creamy dressing.", ["300 g white cabbage, shredded", "1 carrot, grated", "3 tbsp mayonnaise", "1 tbsp yogurt", "1 tsp vinegar", "salt and pepper"], "Whisk the mayonnaise, yogurt and vinegar, toss with cabbage and carrot, season and chill before serving."),
    ("al_proja", "Proja", "Serbia / Balkans", "🇷🇸", "Bread", "bake", 10, 25, 8, "A savoury cornmeal bake often served with yogurt.", ["200 g cornmeal", "100 g plain flour", "2 eggs", "200 ml yogurt", "100 ml milk", "1 tsp baking powder", "100 g crumbled white cheese"], "Whisk eggs, yogurt and milk, stir in cornmeal, flour and baking powder, fold in cheese, pour into a greased tin and bake until golden."),
    ("ba_gibanica", "Gibanica", "Serbia / Balkans", "🇷🇸", "Main course", "bake", 20, 35, 6, "Layered cheese and filo pastry pie.", ["300 g filo pastry", "300 g cottage cheese", "2 eggs", "150 ml yogurt", "50 ml oil", "1 tsp baking powder"], "Mix cheese, eggs, yogurt and baking powder, layer scrunched filo with the filling and a little oil, then bake until puffed and golden."),
    ("ba_sarma", "Sarma", "Balkans", "🌍", "Main course", "stew", 30, 90, 6, "Cabbage leaves wrapped around a rice and meat filling.", ["12 pickled cabbage leaves", "300 g lean ground beef or lentils", "100 g rice", "1 onion, chopped", "1 tsp paprika", "500 ml tomato broth"], "Mix filling, place a little on each cabbage leaf and roll securely, arrange in a pot, add tomato broth and simmer gently until the rice and filling are cooked."),
    ("ba_ajvar", "Roasted Pepper Ajvar", "Balkans", "🌍", "Sauce", "bake", 20, 40, 8, "A smoky red pepper spread for bread and grilled dishes.", ["5 red bell peppers", "1 small aubergine", "1 tbsp olive oil", "1 tsp vinegar", "salt to taste"], "Roast peppers and aubergine until soft, cool and peel, chop or blend to the texture you like, then cook gently with oil and vinegar until thick."),
    ("ba_punjene_tikvice", "Punjene Tikvice", "Balkans", "🌍", "Main course", "bake", 20, 35, 4, "Courgettes stuffed with rice, herbs and tomato.", ["4 small courgettes", "120 g rice", "1 onion, chopped", "200 g chopped tomatoes", "2 tbsp parsley", "300 ml vegetable stock"], "Hollow the courgettes, mix rice with onion, tomato and parsley, fill loosely, place in a dish with stock and bake covered until the rice is tender."),
    ("ba_tulumba", "Tulumba", "Türkiye / Balkans", "🇹🇷", "Dessert", "fry", 25, 15, 6, "Crisp piped pastries dipped in lemon syrup.", ["150 ml water", "40 g butter", "150 g plain flour", "2 eggs", "150 g sugar", "100 ml water for syrup", "1 tsp lemon juice"], "Make a thick cooked dough with water, butter and flour, cool and beat in eggs; pipe short pieces and cook until crisp, then dip in cooled lemon syrup."),
    ("ba_krofne", "Krofne (Balkan Doughnuts)", "Balkans", "🌍", "Dessert", "bread", 25, 12, 10, "Soft round doughnuts that can be filled with jam.", ["350 g plain flour", "7 g dried yeast", "180 ml warm milk", "1 egg", "40 g sugar", "30 g butter", "jam for filling"], "Make a soft yeast dough, let it rise until doubled, shape rounds and rest again, then cook carefully until golden and fill with jam once cooled."),
    ("ba_pogaca", "Pogača Bread", "Balkans", "🌍", "Bread", "bread", 20, 30, 8, "A soft homemade round bread for sharing.", ["400 g plain flour", "7 g dried yeast", "250 ml warm water", "1 tsp sugar", "1 tsp salt", "2 tbsp oil"], "Mix and knead the dough until smooth, let it rise, shape into a round loaf, rest again and bake until golden and cooked through."),
    ("al_fli", "Fli (Layered Pancake Bake)", "Kosovo", "🇽🇰", "Main course", "bake", 35, 70, 6, "Traditional layered pastry made with thin batter and cream.", ["500 g plain flour", "700 ml water", "1 tsp salt", "150 g butter", "200 ml thick cream or yogurt"], "Whisk flour, water and salt into a pourable batter, spread thin layers in a greased wide tray, bake each layer briefly before adding the next, and finish with butter and cream until the layers are cooked and golden."),
    ("al_sultjash", "Sutlijaš (Rice Pudding)", "Kosovo / Albania", "🇽🇰", "Dessert", "soup", 5, 35, 4, "A gentle milk-and-rice pudding finished with cinnamon.", ["100 g short-grain rice", "750 ml milk", "3 tbsp sugar", "1 tsp vanilla", "1 pinch cinnamon"], "Simmer rice with a little water until partly tender, add milk and sugar, cook gently while stirring until creamy, then spoon into bowls and dust with cinnamon."),
    ("al_pite_molle", "Pite me Mollë", "Albania / Kosovo", "🇦🇱", "Dessert", "bake", 20, 35, 8, "A simple apple-filled pastry with cinnamon.", ["6 filo pastry sheets", "3 apples, grated", "3 tbsp sugar", "1 tsp cinnamon", "40 ml oil", "1 tbsp breadcrumbs"], "Mix grated apples with sugar and cinnamon, layer filo with a light brush of oil, add filling and breadcrumbs, roll or fold, then bake until crisp."),
    ("al_speca_djath", "Speca me Djathë", "Kosovo / Albania", "🇽🇰", "Snack", "bake", 10, 20, 4, "Roasted peppers filled with soft white cheese.", ["4 sweet peppers", "150 g white cheese", "2 tbsp yogurt", "1 tbsp olive oil", "1 tbsp parsley"], "Mix cheese with yogurt and parsley, fill halved peppers, drizzle with oil and bake until peppers soften and the filling warms."),
    ("al_pite_me_spinaq", "Pite me Spinaq", "Kosovo / Albania", "🇽🇰", "Main course", "bake", 25, 35, 6, "A spinach and white-cheese pie with crisp pastry.", ["8 filo pastry sheets", "300 g spinach", "150 g white cheese", "2 eggs", "100 g yogurt", "40 ml oil"], "Wilt and cool spinach, mix with cheese, eggs and yogurt, layer filo with oil in a baking dish, add filling, cover and bake until crisp and golden."),
    ("al_tufahije", "Tufahije", "Bosnia / Balkans", "🇧🇦", "Dessert", "stew", 15, 25, 4, "Poached apples filled with walnuts and topped with cream.", ["4 firm apples, peeled", "500 ml water", "100 g sugar", "60 g chopped walnuts", "1 tsp cinnamon", "100 ml whipped cream"], "Simmer apples gently in sweetened water until tender but intact, cool, fill the centres with walnuts and cinnamon, and serve with whipped cream."),
    ("al_palachinka", "Palačinke", "Balkans", "🌍", "Dessert", "breakfast", 10, 15, 6, "Thin Balkan pancakes served with jam, honey or chocolate spread.", ["200 g plain flour", "2 eggs", "350 ml milk", "1 tbsp oil", "1 tsp sugar", "1 pinch salt"], "Whisk ingredients into a thin batter, rest briefly, pour a little into a warm lightly oiled pan and swirl thinly; cook both sides and serve with a topping."),
    ("al_kajmak_spread", "Garlic Yogurt Dip", "Balkans", "🌍", "Sauce", "salad", 5, 0, 4, "A quick creamy yogurt dip with garlic and herbs.", ["250 g thick yogurt", "1 garlic clove, crushed", "1 tbsp olive oil", "1 tbsp chopped dill", "salt to taste"], "Stir yogurt with garlic, oil, dill and salt, then chill briefly so the flavours combine."),
    ("us_lava_cake", "Chocolate Lava Cakes", "France", "🇫🇷", "Dessert", "bake", 15, 10, 4, "Small warm chocolate cakes with a soft centre.", ["100 g dark chocolate", "80 g butter", "2 eggs", "50 g sugar", "30 g plain flour", "butter for ramekins"], "Melt chocolate and butter, whisk eggs with sugar, combine with flour, divide between greased ramekins and bake briefly until the edges are set."),
    ("us_baked_potato", "Loaded Baked Potatoes", "United Kingdom", "🇬🇧", "Main course", "bake", 10, 50, 4, "Fluffy baked potatoes with cheese, yogurt and spring onion.", ["4 medium potatoes", "100 g grated cheddar", "4 tbsp plain yogurt", "2 spring onions", "1 tbsp olive oil", "salt and pepper"], "Prick potatoes, rub with oil and bake until soft inside, split open carefully and add cheese, yogurt and spring onion."),
    ("us_grilled_cheese", "Grilled Cheese Sandwich", "United States", "🇺🇸", "Snack", "pan", 5, 8, 2, "Crisp golden bread with a melted cheese centre.", ["4 slices bread", "80 g sliced cheese", "20 g softened butter"], "Butter the outsides of the bread, place cheese between slices and cook in a pan over medium-low heat, turning until both sides are golden and cheese melts."),
    ("us_chicken_pot_pie", "Chicken Pot Pie", "United States", "🇺🇸", "Main course", "bake", 25, 35, 4, "A creamy chicken and vegetable filling under flaky pastry.", ["300 g cooked chicken", "150 g mixed vegetables", "250 ml milk", "1 tbsp flour", "1 ready-made pastry sheet", "1 tsp thyme"], "Make a thick sauce with milk and flour, stir in chicken and vegetables, spoon into a dish, cover with pastry and bake until golden and piping hot."),
    ("us_meatloaf", "Herb Meatloaf", "United States", "🇺🇸", "Main course", "bake", 15, 45, 6, "A savoury baked loaf with herbs and a tomato glaze.", ["500 g lean ground beef or plant mince", "1 egg", "60 g breadcrumbs", "1 small onion, grated", "2 tbsp tomato ketchup", "1 tsp dried herbs"], "Mix mince with egg, crumbs, onion and herbs, shape in a loaf tin, brush with ketchup and bake until fully cooked in the centre."),
    ("us_egg_benedict", "Eggs Benedict Style Toast", "United States", "🇺🇸", "Breakfast", "assemble", 10, 10, 2, "Toasted muffins with cooked egg and a quick yogurt hollandaise-style sauce.", ["2 English muffins", "2 eggs", "2 slices cooked turkey ham or spinach", "100 g thick yogurt", "1 tsp lemon juice", "1 pinch paprika"], "Toast muffin halves, cook eggs until the whites are set, stir yogurt with lemon and paprika, then stack the toppings and sauce on the muffins."),
    ("gr_avgolemono", "Greek Lemon Rice Soup", "Greece", "🇬🇷", "Soup", "soup", 10, 25, 4, "A comforting lemony soup with rice and a creamy egg finish.", ["1 litre vegetable stock", "100 g rice", "2 eggs", "1 lemon, juiced", "1 carrot, diced", "fresh dill"], "Simmer rice and carrot in stock until tender, whisk eggs with lemon and a little hot broth, stir back into the pot off the heat and serve warm."),
    ("in_samosa", "Potato Pea Samosas", "India", "🇮🇳", "Snack", "bake", 25, 20, 8, "Crisp pastry parcels with spiced potato and peas.", ["8 samosa pastry sheets", "2 potatoes, boiled and mashed", "80 g peas", "1 tsp cumin", "1 tsp garam masala", "1 tbsp oil"], "Mix potato, peas and spices, fill and fold pastry into triangles, brush lightly with oil and bake until crisp and golden."),
    ("cn_sesame_noodles", "Sesame Noodles", "China", "🇨🇳", "Main course", "noodles", 10, 10, 3, "Noodles tossed in a creamy sesame-soy dressing.", ["250 g noodles", "2 tbsp tahini", "1 tbsp soy sauce", "1 tsp honey", "1 tsp sesame oil", "1 cucumber, sliced"], "Cook and drain noodles, whisk tahini with soy, honey and sesame oil, loosen with warm water, toss with noodles and top with cucumber."),
    ("fr_potato_gratin", "Potato Gratin", "France", "🇫🇷", "Side dish", "bake", 15, 45, 6, "Thin potato slices baked in a creamy garlic sauce.", ["700 g potatoes, thinly sliced", "250 ml milk", "150 ml cooking cream", "1 garlic clove", "40 g grated cheese", "black pepper"], "Layer potatoes in a baking dish, pour over milk and cream mixed with garlic, season, cover and bake until tender; uncover and brown the top."),
    ("it_meatballs", "Italian Tomato Meatballs", "Italy", "🇮🇹", "Main course", "pan", 20, 20, 4, "Tender meatballs simmered in tomato and herbs.", ["400 g lean ground beef or plant mince", "1 egg", "40 g breadcrumbs", "1 tsp dried oregano", "400 g tomato passata", "1 tbsp olive oil"], "Mix mince, egg, crumbs and oregano, shape small balls, brown in a pan, add passata and simmer until fully cooked."),
    ("it_ministrone", "Minestrone Soup", "Italy", "🇮🇹", "Soup", "soup", 15, 30, 4, "A hearty vegetable soup with beans and small pasta.", ["1 onion, chopped", "1 carrot, diced", "1 courgette, diced", "1 can beans, drained", "400 g chopped tomatoes", "800 ml vegetable stock", "80 g small pasta"], "Soften onion and carrot, add courgette, beans, tomatoes and stock, simmer until tender, add pasta and cook until soft."),
    ("mx_guacamole", "Fresh Guacamole", "Mexico", "🇲🇽", "Sauce", "salad", 10, 0, 4, "Mashed avocado with lime, tomato and coriander.", ["2 ripe avocados", "1 tomato, finely diced", "1 lime, juiced", "2 tbsp chopped coriander", "2 tbsp red onion, minced", "salt to taste"], "Mash avocado with lime, fold in tomato, coriander and onion, season and serve straight away."),
    ("tr_lahmacun", "Lahmacun", "Türkiye", "🇹🇷", "Main course", "bake", 20, 12, 4, "Thin flatbread topped with a spiced tomato and vegetable mixture.", ["4 small flatbreads", "250 g lean ground beef or lentils", "1 tomato, finely chopped", "1 small onion, minced", "1 tsp paprika", "2 tbsp parsley"], "Mix the topping ingredients, spread a thin layer over flatbreads and bake on a hot tray until the base is crisp and the topping is cooked."),
]


def world_recipe_steps(method, name, cook_minutes, note):
    """Create practical, readable steps for the compact expansion catalogue."""
    note = note.strip()
    if method == "pasta":
        return ["Bring a large pot of salted water to a boil. Prepare the sauce ingredients while it heats.", "Cook the pasta or gnocchi according to its packet instructions. Save a little cooking water before draining.", note, "Add the drained pasta to the sauce. Toss gently with a splash of cooking water, taste and adjust the seasoning.", "Serve warm. Ask an adult for help with draining the hot pot."]
    if method == "noodles":
        return ["Prepare and measure all the vegetables and sauce ingredients before you start.", "Cook or soak the noodles according to the packet instructions, then drain.", note, "Add the noodles and sauce to the pan and toss until everything is evenly coated and hot.", "Serve straight away with the suggested toppings."]
    if method == "soup":
        return ["Wash and prepare the vegetables. Heat a little oil in a large pot.", "Soften the onion or other aromatics gently, then add the remaining vegetables and seasonings.", note, f"Add the liquid and simmer gently for about {max(10, cook_minutes - 8)} minutes, or until the vegetables and grains are tender.", "Taste, adjust the seasoning and serve carefully. Ask an adult to help when handling the hot pot or blender."]
    if method == "rice":
        return ["Rinse the rice if the packet recommends it. Prepare and measure the remaining ingredients.", "Heat the oil in a large pot or deep pan and cook the vegetables or aromatics until softened.", note, "Add the rice and the measured liquid if the dish cooks together. Cover and cook gently until the rice is tender; otherwise cook rice separately and combine.", "Let the dish rest for a few minutes, fluff with a fork and serve."]
    if method == "salad":
        return ["Wash and dry the vegetables and herbs. Prepare the ingredients using a clean chopping board.", "Mix the dressing ingredients in a small bowl and taste it.", note, "Combine the prepared ingredients in a large bowl and toss gently with the dressing.", "Serve fresh, or chill briefly when the recipe benefits from resting."]
    if method == "chill":
        return ["Prepare a clean mixing bowl and serving dish. Measure all ingredients before beginning.", "Mix or whip the cream, chocolate or other base ingredients as described in the recipe.", note, "Spoon or layer the mixture into serving cups or a dish and smooth the top.", "Cover and refrigerate until fully chilled and set. Keep dairy desserts cold until serving."]
    if method == "bread":
        return ["Mix the flour, yeast and other dry ingredients in a large bowl. Add the liquid ingredients.", "Knead until the dough is smooth and elastic, then cover and let it rise until puffy.", note, "Shape the dough and place it on a prepared tray or in a tin. Let it rest again if the recipe needs it.", "Bake in a preheated oven until golden and cooked through. Ask an adult for help with the hot tray."]
    if method == "breakfast":
        return ["Prepare all ingredients and whisk or mix the batter or eggs until combined.", "Warm a lightly greased frying pan over medium-low heat.", note, "Cook until the underside is golden or the egg is set, then turn or fold carefully and finish cooking.", "Serve warm with the suggested toppings."]
    if method == "fry":
        return ["Prepare the ingredients and mix the coating or batter in a bowl.", "Shape or coat the food in even portions so it cooks consistently.", note, "Cook in a lightly oiled pan in small batches until golden and cooked through, turning carefully.", "Place on a paper towel and let cool slightly. Have an adult handle hot oil and the pan."]
    if method == "boil":
        return ["Prepare the filling and dough, keeping the work surface lightly floured.", "Shape the food into even portions and seal the edges well so the filling stays inside.", note, "Bring a large pot of water to a gentle boil and cook in batches until the pieces are cooked and float as described.", "Lift out with a slotted spoon, drain well and serve with the suggested topping."]
    if method == "stew":
        return ["Prepare the vegetables and other ingredients. Heat a little oil in a large pot.", "Soften the onion and brown or cook the main filling as appropriate.", note, "Add the liquid, cover and simmer gently until the filling and vegetables are tender and safely cooked.", "Taste and adjust seasoning. Serve warm, taking care with the hot pot."]
    if method == "toast":
        return ["Wash and prepare the topping ingredients, then mix them in a bowl.", "Slice the bread and toast it until lightly crisp.", note, "Spoon the topping evenly over the toast just before serving so the bread stays crisp.", "Finish with herbs or seasoning and serve straight away."]
    if method == "assemble":
        return ["Prepare and arrange all fillings in separate bowls so they are easy to reach.", "Soften or toast the base ingredients as directed on their packet.", note, "Assemble the portions neatly, folding or layering the ingredients so the filling stays inside.", "Serve immediately with the suggested dip or sauce. Keep perishable ingredients chilled until needed."]
    # Default method: oven-baked dish or dessert.
    return [f"Preheat the oven to 180°C. Prepare a suitable baking tray or ovenproof dish.", "Measure the ingredients and mix or prepare the components in a clean bowl.", note, "Transfer the mixture to the prepared tray or dish and spread it evenly. Bake for about the listed cooking time, checking near the end.", "The food should be cooked through and lightly golden where appropriate. Rest before serving and use oven gloves with adult help."]


def build_world_recipe(row):
    rid, name, country, flag, category, method, prep, cook, servings, description, ingredients, note = row
    equipment_map = {
        "pasta": ["Large pot", "Colander", "Saucepan or frying pan", "Wooden spoon"],
        "noodles": ["Large pot", "Colander", "Wok or frying pan", "Tongs"],
        "soup": ["Large pot", "Chopping board", "Knife", "Wooden spoon", "Ladle"],
        "rice": ["Medium or large pot", "Lid", "Measuring jug", "Wooden spoon"],
        "salad": ["Mixing bowl", "Chopping board", "Knife", "Spoon"],
        "chill": ["Mixing bowl", "Whisk or mixer", "Measuring spoons", "Serving dish", "Refrigerator"],
        "bread": ["Large mixing bowl", "Measuring jug", "Baking tray or tin", "Oven"],
        "breakfast": ["Mixing bowl", "Whisk", "Frying pan", "Spatula"],
        "fry": ["Mixing bowl", "Frying pan", "Spatula", "Paper towel"],
        "boil": ["Mixing bowl", "Rolling pin", "Large pot", "Slotted spoon"],
        "stew": ["Large pot with lid", "Chopping board", "Knife", "Wooden spoon"],
        "toast": ["Toaster or grill", "Mixing bowl", "Knife", "Spoon"],
        "assemble": ["Mixing bowls", "Chopping board", "Knife", "Serving plate"],
        "bake": ["Mixing bowl", "Measuring cups and spoons", "Baking tray or dish", "Oven", "Oven gloves"],
    }
    return {
        "id": rid, "name": name, "country": country, "flag": flag,
        "category": category, "prep": prep, "cook": cook, "servings": servings,
        "difficulty": "Medium" if cook >= 30 or prep >= 25 else "Easy",
        "description": description,
        "ingredients": [parse_ingredient_line(line) for line in ingredients],
        "equipment": equipment_map.get(method, equipment_map["bake"]),
        "steps": world_recipe_steps(method, name, cook, note),
        "favorite": False, "custom": False,
    }

# These eight names already exist in the earlier 65-recipe expansion, so their
# newer alternatives below are excluded to keep the shipped cookbook at exactly
# 150 distinct recipes rather than silently counting duplicates.
WORLD_RECIPE_ROWS.extend([
    ("fr_bouillabaisse", "Vegetable Bouillabaisse", "France", "🇫🇷", "Soup", "soup", 15, 30, 4, "A Provençal-inspired tomato broth with vegetables and herbs.", ["1 fennel bulb, sliced", "1 onion, chopped", "2 tomatoes, chopped", "1 small potato, diced", "800 ml vegetable stock", "1 tsp paprika", "1 strip orange zest"], "Soften fennel and onion, add tomato, potato, stock, paprika and orange zest, then simmer until the vegetables are tender."),
    ("th_green_curry", "Thai Green Vegetable Curry", "Thailand", "🇹🇭", "Main course", "pan", 15, 20, 4, "A fragrant coconut curry with vegetables and green curry paste.", ["2 tbsp green curry paste", "400 ml coconut milk", "1 courgette, sliced", "1 red pepper, sliced", "150 g green beans", "1 tbsp soy sauce", "300 g cooked rice"], "Warm the curry paste in a pan, stir in coconut milk, add the vegetables and simmer until tender; season with soy sauce and serve with rice."),
    ("ar_alfajores", "Alfajores", "Argentina", "🇦🇷", "Dessert", "bake", 20, 12, 12, "Tender sandwich biscuits filled with dulce de leche.", ["150 g plain flour", "100 g cornflour", "100 g softened butter", "70 g sugar", "1 egg yolk", "1 tsp vanilla", "120 g dulce de leche"], "Cream butter and sugar, mix in egg yolk and vanilla, fold in flour and cornflour, chill the dough, cut small rounds and bake pale; cool and sandwich with dulce de leche."),
    ("gh_red_red", "Ghanaian Red Red Beans", "Ghana", "🇬🇭", "Main course", "stew", 10, 25, 4, "Black-eyed peas simmered in a rich tomato and pepper sauce.", ["2 cans black-eyed peas, drained", "1 onion, chopped", "250 g tomato passata", "1 red pepper, diced", "1 tsp paprika", "1 tbsp oil", "300 g cooked rice"], "Soften the onion and pepper, add passata and paprika and simmer until thick, then stir in the beans and heat through; serve with rice."),
    ("hu_goulash", "Hungarian Vegetable Goulash", "Hungary", "🇭🇺", "Main course", "stew", 15, 35, 4, "A paprika-rich stew with potato, peppers and tomato.", ["1 onion, chopped", "2 potatoes, diced", "1 red pepper, chopped", "2 carrots, sliced", "1 tbsp sweet paprika", "400 g chopped tomatoes", "500 ml vegetable stock"], "Soften onion, stir in paprika, add the vegetables, tomatoes and stock, then cover and simmer until the potatoes and carrots are tender."),
    ("se_raggmunk", "Swedish Potato Pancakes", "Sweden", "🇸🇪", "Breakfast", "breakfast", 15, 15, 4, "Crisp-edged potato pancakes served with a cool topping.", ["500 g potatoes, grated", "1 egg", "80 g plain flour", "150 ml milk", "1 pinch salt", "1 tbsp oil", "plain yogurt to serve"], "Squeeze excess liquid from the grated potato, whisk egg, flour, milk and salt, fold in potato, then fry small pancakes until golden on both sides."),
    ("be_liege_waffles", "Belgian Waffles", "Belgium", "🇧🇪", "Breakfast", "breakfast", 15, 15, 6, "Golden waffles with a soft centre and crisp edges.", ["200 g plain flour", "2 eggs", "250 ml milk", "60 g melted butter", "2 tbsp sugar", "2 tsp baking powder", "1 tsp vanilla"], "Whisk flour, sugar and baking powder, mix eggs with milk, butter and vanilla, combine gently and cook portions in a preheated waffle iron until golden."),
    ("hr_soparnik", "Croatian Soparnik", "Croatia", "🇭🇷", "Bread", "bake", 25, 30, 6, "A thin savoury pie filled with Swiss chard, spring onion and garlic.", ["300 g plain flour", "180 ml water", "1 tbsp olive oil", "250 g Swiss chard, finely chopped", "2 spring onions, sliced", "1 garlic clove, minced", "1 tbsp olive oil for filling"], "Mix flour, water and oil into a soft dough and rest it; mix chard with spring onion, garlic and oil, spread the filling over half the rolled dough, fold over, seal and bake until lightly golden."),
])

OMITTED_WORLD_RECIPE_IDS = {
    "fr_onion_soup", "th_pad_thai", "ar_empanadas", "ng_jollof",
    "pl_pierogi", "se_meatballs", "se_cinnamon_buns", "us_mac_cheese",
    "it_bruschetta", "it_panna_cotta", "fr_chocolate_mousse", "fr_madeleines",
    "gr_tzatziki", "me_tabbouleh", "me_kofta", "in_pakora", "jp_gyoza",
    "vn_pho", "jp_sushi_bowl", "mx_nachos", "pe_lomo_saltado",
    "ma_couscous", "pl_apple_cake", "ie_soda_bread", "uk_shortbread",
    "us_banana_bread", "us_granola", "us_coleslaw", "al_kajmak_spread",
    "cn_sesame_noodles", "mx_guacamole",
}
WORLD_RECIPES = [build_world_recipe(row) for row in WORLD_RECIPE_ROWS
                 if row[0] not in OMITTED_WORLD_RECIPE_IDS]
EXTRA_RECIPES += WORLD_RECIPES


# Clear, dish-specific equipment lists for the new local favourites.
LOCAL_EQUIPMENT = {
    "xk_byrek_spinaq": ["Mixing bowl", "Baking dish", "Pastry brush", "Oven"],
    "xk_byrek_djathe": ["Mixing bowl", "Baking dish", "Pastry brush", "Oven"],
    "xk_byrek_mish": ["Frying pan", "Mixing bowl", "Baking dish", "Pastry brush", "Oven"],
    "xk_torte_keksa_qumesht": ["Large saucepan", "Whisk", "Mixing bowl", "Rectangular serving dish", "Refrigerator"],
    "xk_bombica_keksa": ["Large mixing bowl", "Small saucepan", "Measuring spoons", "Tray", "Refrigerator"],
    "xk_petulla": ["Mixing bowl", "Whisk", "Frying pan", "Spatula"],
    "xk_pite_preshe": ["Frying pan", "Mixing bowl", "Baking dish", "Pastry brush", "Oven"],
    "xk_speca_mbushur": ["Frying pan", "Ovenproof dish", "Mixing spoon", "Oven"],
    "xk_trilece": ["Mixing bowls", "Whisk or mixer", "Baking tin", "Oven", "Refrigerator"],
    "xk_mantia": ["Frying pan", "Mixing bowl", "Baking tray", "Pastry brush", "Oven"],
}
for _recipe in EXTRA_RECIPES:
    if _recipe["id"] in LOCAL_EQUIPMENT:
        _recipe["equipment"] = LOCAL_EQUIPMENT[_recipe["id"]]


class RecipeStudio:
    # A warm, paper-first palette: the cookbook is the whole app.
    # A brighter modern-café palette, deliberately distinct from the first build.
    BG = "#142820"
    BG_SOFT = "#203b30"
    PANEL = "#2d4b3d"
    PAPER = "#f4eddf"
    PAPER_BRIGHT = "#fffaf0"
    PAPER_SHADE = "#e6d9c2"
    INK = "#20352b"
    MUTED_INK = "#6e7868"
    GOLD = "#e5bd68"
    TERRACOTTA = "#c76548"
    TERRACOTTA_HI = "#df8060"
    GREEN = "#527a5b"

    def __init__(self, root):
        self.root = root
        self.root.title("Recipe Studio | The World Cookbook")
        self.root.geometry("1260x850")
        self.root.minsize(980, 690)
        self.root.configure(bg=self.BG, cursor="pencil")
        try:
            self.root.option_add("*cursor", "pencil")
        except tk.TclError:
            pass
        DATA_DIR.mkdir(parents=True, exist_ok=True)
        self.recipes = self.load_recipes()
        self.search_var = tk.StringVar()
        self.pinned_only = False
        self.pantry_terms = []
        self.shuffle_order = None
        self.current_spread = 0
        self.visible_recipes = []
        self.detail_window = None
        self.selected_recipe_id = None
        self.current_step = 0
        self.is_turning = False
        self.turn_canvas = None
        self._turn_after_id = None
        self._configure_styles()
        self.build_book()
        self.root.protocol("WM_DELETE_WINDOW", self.on_close)

    # -------------------- saved cookbook --------------------
    def load_recipes(self):
        shipped = [normalise_recipe(r) for r in STARTER_RECIPES]
        shipped += [normalise_recipe(r) for r in EXTRA_RECIPES]
        saved_recipes = []
        if DATA_FILE.exists():
            try:
                saved = json.loads(DATA_FILE.read_text(encoding="utf-8"))
                if isinstance(saved, list):
                    saved_recipes = [normalise_recipe(r) for r in saved if isinstance(r, dict)]
            except (OSError, json.JSONDecodeError, TypeError):
                saved_recipes = []

        # Preserve a user's existing edits, pins and custom recipes. Only add new
        # shipped dishes whose IDs are not already in their local cookbook.
        by_id = {r.get("id"): r for r in saved_recipes if r.get("id")}
        for recipe in shipped:
            if recipe.get("id") not in by_id:
                saved_recipes.append(recipe)
                by_id[recipe.get("id")] = recipe
        if not saved_recipes:
            saved_recipes = shipped
        self.recipes = saved_recipes
        self.save_recipes(silent=True)
        return self.recipes

    def save_recipes(self, silent=False):
        try:
            DATA_DIR.mkdir(parents=True, exist_ok=True)
            DATA_FILE.write_text(json.dumps(self.recipes, ensure_ascii=False, indent=2), encoding="utf-8")
        except OSError as exc:
            if not silent:
                messagebox.showerror("Recipe Studio", f"Couldn't save your cookbook:\n{exc}", parent=self.root)

    # -------------------- reusable UI --------------------
    def _configure_styles(self):
        style = ttk.Style(self.root)
        try:
            style.theme_use("clam")
        except tk.TclError:
            pass
        style.configure("TEntry", fieldbackground=self.PAPER_BRIGHT, foreground=self.INK,
                        insertcolor=self.INK, padding=8, borderwidth=0)
        style.configure("TSpinbox", fieldbackground=self.PAPER_BRIGHT, foreground=self.INK,
                        padding=5)
        style.configure("Vertical.TScrollbar", background=self.PAPER_SHADE,
                        troughcolor=self.PAPER, bordercolor=self.PAPER)

    def button(self, parent, text, command, primary=False, compact=False, **kwargs):
        bg = kwargs.pop("bg", self.TERRACOTTA if primary else "#594333")
        fg = kwargs.pop("fg", "#fff8ee" if primary else self.PAPER)
        return tk.Button(
            parent, text=text, command=command, bg=bg, fg=fg,
            activebackground=self.TERRACOTTA_HI if primary else "#6a503d",
            activeforeground="#fffaf2", relief="flat", bd=0,
            padx=13 if not compact else 9, pady=8 if not compact else 5,
            cursor="pencil", font=("Segoe UI", 9, "bold"), **kwargs
        )

    def utility_button(self, parent, text, command, hint):
        button = self.button(parent, text, command, compact=True)
        button.bind("<Enter>", lambda _event, message=hint: self.utility_hint.configure(text=message))
        button.bind("<Leave>", lambda _event: self.utility_hint.configure(
            text="Hover over a button to reveal its purpose."))
        return button

    def ui_label(self, parent, text, size=10, color=None, bold=False, bg=None, **kwargs):
        return tk.Label(parent, text=text, bg=bg or self.BG, fg=color or self.PAPER,
                        font=("Segoe UI", size, "bold" if bold else "normal"), **kwargs)

    @staticmethod
    def food_emoji(recipe):
        text = (recipe.get("name", "") + " " + recipe.get("category", "")).casefold()
        choices = [
            (("soup", "pho", "borscht", "minestrone", "caldo verde", "dhal", "lentil", "wot"), "🍲"),
            (("pasta", "spaghetti", "macaroni", "noodle", "pancit", "pad thai"), "🍝"),
            (("pizza",), "🍕"), (("burger",), "🍔"),
            (("sushi", "kimbap", "onigiri"), "🍣"),
            (("rice", "paella", "risotto", "bibimbap", "nasi", "jollof", "koshari"), "🍚"),
            (("pancake", "crepe", "crêpe", "waffle", "poffertjes", "menemen"), "🥞"),
            (("salad", "tabbouleh", "guacamole"), "🥗"),
            (("bread", "bun", "khachapuri", "börek", "borek", "pão de queijo"), "🍞"),
            (("cake", "dessert", "brigadeiro", "lamington", "pavlova", "strudel"), "🍰"),
            (("taco", "empanada", "samosa", "pierogi", "falafel", "dumpling"), "🥟"),
            (("chicken", "adobo", "teriyaki", "karahi", "jerk"), "🍗"),
            (("fish", "salmon", "seafood"), "🐟"),
        ]
        for words, icon in choices:
            if any(word in text for word in words):
                return icon
        category = recipe.get("category", "").casefold()
        return {"breakfast": "🍳", "snack": "🥨", "dessert": "🍮", "soup": "🍲", "salad": "🥗"}.get(category, "🍽️")

    def build_book(self):
        for child in self.root.winfo_children():
            child.destroy()

        # Strong masthead: the app now reads like a designed cookbook, not a
        # stack of utility controls above two plain frames.
        header = tk.Frame(self.root, bg=self.BG_SOFT, height=112)
        header.pack(fill="x")
        header.pack_propagate(False)
        brand = tk.Frame(header, bg=self.BG_SOFT)
        brand.pack(side="left", padx=34, pady=17)
        tk.Label(brand, text="RECIPE STUDIO", bg=self.BG_SOFT, fg=self.GOLD,
                 font=("Georgia", 25, "bold")).pack(anchor="w")
        tk.Label(brand, text="A COOKBOOK WITHOUT BORDERS", bg=self.BG_SOFT,
                 fg="#d5dfd2", font=("Segoe UI", 9, "bold")).pack(anchor="w", pady=(2, 0))

        right = tk.Frame(header, bg=self.BG_SOFT)
        right.pack(side="right", padx=32, pady=25)
        search_shell = tk.Frame(right, bg=self.PAPER_BRIGHT,
                                highlightbackground=self.GOLD, highlightthickness=1)
        search_shell.pack(side="left", padx=(0, 12))
        tk.Label(search_shell, text="⌕", bg=self.PAPER_BRIGHT, fg=self.MUTED_INK,
                 font=("Segoe UI", 17)).pack(side="left", padx=(11, 4))
        self.search_entry = tk.Entry(search_shell, textvariable=self.search_var, width=24,
                                     bg=self.PAPER_BRIGHT, fg=self.INK,
                                     insertbackground=self.INK, relief="flat",
                                     font=("Segoe UI", 10))
        self.search_entry.pack(side="left", padx=(2, 12), ipady=9)
        self.search_entry.insert(0, "Search the cookbook...")
        self.search_placeholder = True
        self.search_entry.bind("<FocusIn>", self.clear_search_placeholder)
        self.search_entry.bind("<FocusOut>", self.restore_search_placeholder)
        self.search_var.trace_add("write", self.on_search_change)
        self.pin_filter_btn = self.button(right, "☆  PINNED", self.toggle_pinned_filter,
                                           compact=True, bg="#365647")
        self.pin_filter_btn.pack(side="left", ipady=4)

        # Intro strip is aligned to the top and gives the screen a clear hierarchy.
        intro = tk.Frame(self.root, bg=self.BG, height=91)
        intro.pack(fill="x", padx=34, pady=(13, 5))
        intro.pack_propagate(False)
        intro_left = tk.Frame(intro, bg=self.BG)
        intro_left.pack(side="left", fill="y")
        tk.Label(intro_left, text="FIND YOUR NEXT FAVOURITE.", bg=self.BG,
                 fg=self.PAPER_BRIGHT, font=("Georgia", 18, "bold")).pack(anchor="w", pady=(5, 0))
        tk.Label(intro_left, text="Explore everyday classics, world dishes and café-style copycats.",
                 bg=self.BG, fg="#c4d1c5", font=("Segoe UI", 9)).pack(anchor="w", pady=(4, 0))
        self.collection_count = tk.Label(intro, text=f"{len(self.recipes)} RECIPES  ·  MADE TO EXPLORE",
                 bg=self.PANEL, fg=self.GOLD, padx=15, pady=10,
                 font=("Segoe UI", 9, "bold"))
        self.collection_count.pack(side="right", pady=18)

        # A compact, consistently sized action bar instead of a long row of tiny buttons.
        tools = tk.Frame(self.root, bg=self.BG)
        tools.pack(fill="x", padx=34, pady=(0, 9))
        self.utility_hint = tk.Label(tools, text="KITCHEN TOOLS", bg=self.BG,
                                     fg=self.GOLD, font=("Segoe UI", 8, "bold"))
        self.utility_hint.pack(side="left", padx=(0, 10))
        actions = [
            ("✦ Random Bite", self.open_random_food),
            ("Shuffle", self.shuffle_pages),
            ("Pantry", self.open_pantry_radar),
            ("Shopping List", self.open_shopping_ledger),
            ("Timer", self.open_kitchen_timer),
            ("Convert", self.open_measure_converter),
            ("Clear", self.clear_all_filters),
        ]
        for label, command in actions:
            self.button(tools, label, command, compact=True,
                        bg="#294638", fg="#f8f2e6").pack(side="left", padx=3, ipady=2)

        self.book_area = tk.Frame(self.root, bg="#a67b4e", padx=11, pady=11,
                                  highlightbackground=self.GOLD, highlightthickness=1)
        self.book_area.pack(fill="both", expand=True, padx=34, pady=(2, 9))
        self.book_area.grid_columnconfigure(0, weight=1, uniform="page")
        self.book_area.grid_columnconfigure(1, minsize=17)
        self.book_area.grid_columnconfigure(2, weight=1, uniform="page")
        self.book_area.grid_rowconfigure(0, weight=1)
        self.page_left = tk.Frame(self.book_area, bg=self.PAPER, padx=28, pady=22,
                                  highlightbackground="#d8c6a8", highlightthickness=1)
        self.page_left.grid(row=0, column=0, sticky="nsew")
        self.book_spine = tk.Frame(self.book_area, bg="#d0b487", width=17)
        self.book_spine.grid(row=0, column=1, sticky="ns")
        self.page_right = tk.Frame(self.book_area, bg=self.PAPER_BRIGHT, padx=28, pady=22,
                                   highlightbackground="#d8c6a8", highlightthickness=1)
        self.page_right.grid(row=0, column=2, sticky="nsew")

        footer = tk.Frame(self.root, bg=self.BG, height=52)
        footer.pack(fill="x", padx=34, pady=(0, 10))
        self.button(footer, "←  PREVIOUS", lambda: self.turn_pages(-1), compact=True,
                    bg="#294638").pack(side="left")
        self.page_status = tk.Label(footer, text="PAGES 1–2", bg=self.BG,
                                    fg=self.GOLD, font=("Segoe UI", 9, "bold"))
        self.page_status.pack(side="left", expand=True)
        self.button(footer, "LAST PAGE", self.go_to_last_page,
                    compact=True, bg="#294638").pack(side="right", padx=(8, 0))
        self.button(footer, "NEXT  →", lambda: self.turn_pages(1),
                    primary=True, compact=True).pack(side="right")
        self.refresh_book()

    def open_random_food(self):
        foods = self.get_visible_recipes()
        if not foods:
            messagebox.showinfo("Random Bite", "No foods match the current search.", parent=self.root)
            return
        recipe = random.choice(foods)
        window = tk.Toplevel(self.root)
        window.title("Random Bite | Today's discovery")
        window.geometry("470x510")
        window.resizable(False, False)
        window.configure(bg=self.BG_SOFT, cursor="pencil")
        window.transient(self.root)
        window.grab_set()
        shell = tk.Frame(window, bg=self.BG_SOFT, padx=25, pady=22)
        shell.pack(fill="both", expand=True)
        tk.Label(shell, text="✦  RANDOM BITE  ✦", bg=self.BG_SOFT, fg=self.GOLD,
                 font=("Segoe UI", 10, "bold")).pack(pady=(2, 10))
        plate = tk.Frame(shell, bg="#f0e5d1", height=160,
                         highlightbackground=self.GOLD, highlightthickness=1)
        plate.pack(fill="x", pady=(0, 13))
        plate.pack_propagate(False)
        food_icon = tk.Label(plate, text=self.food_emoji(recipe), bg="#f0e5d1",
                             fg=self.INK, font=("Segoe UI Emoji", 76))
        food_icon.pack(expand=True)
        name = tk.Label(shell, text=recipe.get("name", "Surprise recipe"), bg=self.BG_SOFT,
                        fg=self.PAPER_BRIGHT, font=("Georgia", 21, "bold"),
                        wraplength=400, justify="center")
        name.pack(pady=(0, 5))
        detail = tk.Label(shell,
                          text=f"{recipe.get('country', 'Around the world')}  ·  {recipe.get('category', 'Food')}  ·  {int(recipe.get('prep', 0)) + int(recipe.get('cook', 0))} min",
                          bg=self.BG_SOFT, fg="#d0d9ce", font=("Segoe UI", 9, "bold"))
        detail.pack(pady=(0, 8))
        desc = tk.Label(shell, text=recipe.get("description", "A new recipe to discover."),
                        bg=self.BG_SOFT, fg="#d0d9ce", font=("Segoe UI", 9),
                        wraplength=390, justify="center")
        desc.pack(pady=(0, 18))
        buttons = tk.Frame(shell, bg=self.BG_SOFT)
        buttons.pack(side="bottom", fill="x")
        def reroll():
            nonlocal recipe
            choices = [item for item in foods if item.get("id") != recipe.get("id")] or foods
            recipe = random.choice(choices)
            food_icon.configure(text=self.food_emoji(recipe))
            name.configure(text=recipe.get("name", "Surprise recipe"))
            detail.configure(text=f"{recipe.get('country', 'Around the world')}  ·  {recipe.get('category', 'Food')}  ·  {int(recipe.get('prep', 0)) + int(recipe.get('cook', 0))} min")
            desc.configure(text=recipe.get("description", "A new recipe to discover."))
        self.button(buttons, "ANOTHER BITE", reroll, compact=True,
                    bg="#365647").pack(side="left")
        self.button(buttons, "OPEN RECIPE  →", lambda: (window.destroy(), self.open_recipe(recipe["id"])),
                    primary=True, compact=True).pack(side="right")

    def shuffle_pages(self):
        foods = self.get_visible_recipes()
        self.shuffle_order = [recipe.get("id") for recipe in foods]
        random.shuffle(self.shuffle_order)
        self.current_spread = 0
        self.refresh_book()
        self.page_status.configure(text=f"SHUFFLED  ·  {len(foods)} FOODS  ·  GOOD LUCK")

    def open_pantry_radar(self):
        window = tk.Toplevel(self.root)
        window.title("Pantry Radar | Find a food")
        window.geometry("560x390")
        window.resizable(False, False)
        window.configure(bg=self.BG, cursor="pencil")
        window.transient(self.root)
        outer = tk.Frame(window, bg=self.BG, padx=22, pady=20)
        outer.pack(fill="both", expand=True)
        self.ui_label(outer, "PANTRY RADAR", 18, self.GOLD, True, self.BG).pack(anchor="w")
        self.ui_label(outer, "Enter ingredients you already have, separated by commas.",
                      9, "#c5b49d", False, self.BG).pack(anchor="w", pady=(4, 12))
        entry = tk.Entry(outer, bg="#fff8ec", fg=self.INK, insertbackground=self.INK,
                         relief="flat", font=("Segoe UI", 11))
        entry.pack(fill="x", ipady=9)
        entry.insert(0, ", ".join(self.pantry_terms))
        self.ui_label(outer, "Example: eggs, potatoes, milk, spinach", 8,
                      "#c5b49d", False, self.BG).pack(anchor="w", pady=(5, 15))
        status = self.ui_label(outer, "Matches foods containing at least one listed ingredient.",
                               8, self.GOLD, False, self.BG)
        status.pack(anchor="w", pady=(0, 10))
        footer = tk.Frame(outer, bg=self.BG)
        footer.pack(fill="x", side="bottom")

        def apply_filter():
            terms = [part.strip().casefold() for part in re.split(r"[,;\n]+", entry.get()) if part.strip()]
            self.pantry_terms = list(dict.fromkeys(terms))
            self.shuffle_order = None
            self.current_spread = 0
            self.refresh_book()
            count = len(self.visible_recipes)
            if self.pantry_terms:
                self.page_status.configure(text=f"PANTRY RADAR  ·  {count} MATCHES")
            window.destroy()

        def clear_pantry():
            entry.delete(0, "end")
            self.pantry_terms = []
            self.shuffle_order = None
            self.current_spread = 0
            self.refresh_book()

        self.button(footer, "Clear pantry list", clear_pantry,
                    compact=True, bg="#4a372b").pack(side="left")
        self.button(footer, "FIND MY FOOD  →", apply_filter, primary=True).pack(side="right")
        entry.focus_set()
        entry.bind("<Return>", lambda _event: apply_filter())

    def open_shopping_ledger(self):
        pinned = [recipe for recipe in self.recipes if recipe.get("favorite", False)]
        if not pinned:
            messagebox.showinfo("Crumb Ledger", "Pin a few recipes first. The ledger collects ingredients from your pinned foods.", parent=self.root)
            return
        window = tk.Toplevel(self.root)
        window.title("Crumb Ledger | Shopping list")
        window.geometry("700x690")
        window.minsize(560, 480)
        window.configure(bg=self.BG, cursor="pencil")
        window.transient(self.root)
        outer = tk.Frame(window, bg=self.BG, padx=20, pady=18)
        outer.pack(fill="both", expand=True)
        self.ui_label(outer, "THE CRUMB LEDGER", 18, self.GOLD, True, self.BG).pack(anchor="w")
        self.ui_label(outer, "A shopping list made from your pinned recipes.", 9,
                      "#c5b49d", False, self.BG).pack(anchor="w", pady=(3, 12))
        lines = []
        for recipe in pinned:
            lines.append(f"{recipe.get('name', 'Untitled food')} ({recipe.get('servings', 4)} servings)")
            for item in recipe.get("ingredients", []):
                lines.append(f"   [ ] {self.ingredient_to_line(item)}")
            lines.append("")
        text = tk.Text(outer, wrap="word", bg="#fff8ec", fg=self.INK,
                       insertbackground=self.INK, relief="flat", padx=14, pady=12,
                       font=("Segoe UI", 10))
        text.pack(fill="both", expand=True)
        text.insert("1.0", "\n".join(lines))
        text.configure(state="disabled")
        footer = tk.Frame(outer, bg=self.BG)
        footer.pack(fill="x", pady=(12, 0))

        def copy_list():
            window.clipboard_clear()
            window.clipboard_append("\n".join(lines))
            messagebox.showinfo("Crumb Ledger", "Shopping list copied to the clipboard.", parent=window)

        self.button(footer, "COPY SHOPPING LIST", copy_list, primary=True).pack(side="left")
        self.button(footer, "Close", window.destroy, compact=True, bg="#4a372b").pack(side="right")

    def open_kitchen_timer(self):
        window = tk.Toplevel(self.root)
        window.title("Kitchen Clock | Countdown")
        window.geometry("420x390")
        window.resizable(False, False)
        window.configure(bg=self.BG, cursor="pencil")
        window.transient(self.root)
        outer = tk.Frame(window, bg=self.BG, padx=24, pady=22)
        outer.pack(fill="both", expand=True)
        self.ui_label(outer, "THE KITCHEN CLOCK", 17, self.GOLD, True, self.BG).pack()
        self.ui_label(outer, "Set a reminder for your cooking time.", 9,
                      "#c5b49d", False, self.BG).pack(pady=(4, 14))
        minutes_var = tk.IntVar(value=5)
        spin = ttk.Spinbox(outer, from_=1, to=240, width=7, textvariable=minutes_var,
                           font=("Segoe UI", 12), justify="center")
        spin.pack(pady=(0, 10))
        self.ui_label(outer, "MINUTES", 8, "#c5b49d", True, self.BG).pack()
        clock = self.ui_label(outer, "05:00", 36, self.PAPER, True, self.BG)
        clock.pack(pady=18)
        state = {"remaining": None, "running": False, "job": None}

        def render():
            seconds = (max(0, state["remaining"]) if state["remaining"] is not None
                       else max(1, min(240, int(minutes_var.get()))) * 60)
            clock.configure(text=f"{seconds // 60:02d}:{seconds % 60:02d}")

        def tick():
            state["job"] = None
            if not window.winfo_exists() or not state["running"]:
                return
            state["remaining"] -= 1
            render()
            if state["remaining"] <= 0:
                state["running"] = False
                start_button.configure(text="Start again")
                try:
                    window.bell()
                except tk.TclError:
                    pass
                messagebox.showinfo("Kitchen Clock", "Timer finished. Check your food safely.", parent=window)
                return
            state["job"] = window.after(1000, tick)

        def start_pause():
            if state["running"]:
                state["running"] = False
                if state["job"] is not None:
                    window.after_cancel(state["job"])
                    state["job"] = None
                start_button.configure(text="Resume")
                return
            if state["remaining"] is None or state["remaining"] <= 0:
                try:
                    state["remaining"] = max(1, min(240, int(minutes_var.get()))) * 60
                except (ValueError, tk.TclError):
                    state["remaining"] = 300
            state["running"] = True
            start_button.configure(text="Pause")
            render()
            state["job"] = window.after(1000, tick)

        def reset():
            state["running"] = False
            if state["job"] is not None:
                try:
                    window.after_cancel(state["job"])
                except tk.TclError:
                    pass
                state["job"] = None
            try:
                state["remaining"] = max(1, min(240, int(minutes_var.get()))) * 60
            except (ValueError, tk.TclError):
                state["remaining"] = 300
            render()
            start_button.configure(text="Start timer")

        controls = tk.Frame(outer, bg=self.BG)
        controls.pack(pady=(5, 0))
        start_button = self.button(controls, "Start timer", start_pause, primary=True)
        start_button.pack(side="left", padx=5)
        render()
        self.button(controls, "Reset", reset, compact=True).pack(side="left", padx=5)
        window.protocol("WM_DELETE_WINDOW", lambda: (reset(), window.destroy()))

    def open_measure_converter(self):
        window = tk.Toplevel(self.root)
        window.title("Measure Maze | Kitchen converter")
        window.geometry("560x440")
        window.resizable(False, False)
        window.configure(bg=self.BG, cursor="pencil")
        window.transient(self.root)
        outer = tk.Frame(window, bg=self.BG, padx=24, pady=22)
        outer.pack(fill="both", expand=True)
        self.ui_label(outer, "THE MEASURE MAZE", 18, self.GOLD, True, self.BG).pack(anchor="w")
        self.ui_label(outer, "Convert common recipe measurements without leaving the cookbook.",
                      9, "#c5b49d", False, self.BG).pack(anchor="w", pady=(4, 14))
        amount_var = tk.StringVar(value="250")
        tk.Label(outer, text="Amount", bg=self.BG, fg=self.PAPER,
                 font=("Segoe UI", 9, "bold")).pack(anchor="w")
        amount_entry = tk.Entry(outer, textvariable=amount_var, bg="#fff8ec", fg=self.INK,
                                insertbackground=self.INK, relief="flat", font=("Segoe UI", 12))
        amount_entry.pack(fill="x", ipady=8, pady=(4, 12))
        conversions = {
            "grams → kilograms": lambda x: x / 1000,
            "kilograms → grams": lambda x: x * 1000,
            "millilitres → litres": lambda x: x / 1000,
            "litres → millilitres": lambda x: x * 1000,
            "teaspoons → tablespoons": lambda x: x / 3,
            "tablespoons → teaspoons": lambda x: x * 3,
            "tablespoons → cups": lambda x: x / 16,
            "cups → tablespoons": lambda x: x * 16,
            "°C → °F": lambda x: x * 9 / 5 + 32,
            "°F → °C": lambda x: (x - 32) * 5 / 9,
        }
        conversion_var = tk.StringVar(value="grams → kilograms")
        tk.Label(outer, text="Conversion", bg=self.BG, fg=self.PAPER,
                 font=("Segoe UI", 9, "bold")).pack(anchor="w")
        combo = ttk.Combobox(outer, textvariable=conversion_var,
                             values=list(conversions), state="readonly", font=("Segoe UI", 10))
        combo.pack(fill="x", pady=(4, 12), ipady=5)
        result = self.ui_label(outer, "RESULT  ·  0.25", 19, self.GOLD, True, self.BG)
        result.pack(anchor="w", pady=(8, 13))

        def calculate():
            try:
                value = float(amount_var.get().replace(",", "."))
                converted = conversions[conversion_var.get()](value)
            except (ValueError, KeyError):
                messagebox.showwarning("Measure Maze", "Enter a valid number first.", parent=window)
                return
            result.configure(text=f"RESULT  ·  {converted:.4g}")

        self.button(outer, "CONVERT IT  →", calculate, primary=True).pack(anchor="w")
        combo.bind("<<ComboboxSelected>>", lambda _event: calculate())
        amount_entry.bind("<Return>", lambda _event: calculate())
        calculate()

    def clear_all_filters(self):
        self.pantry_terms = []
        self.pinned_only = False
        self.shuffle_order = None
        self.search_placeholder = False
        self.search_var.set("")
        self.search_entry.delete(0, "end")
        self.current_spread = 0
        self.refresh_book()

    def clear_search_placeholder(self, _event=None):
        if getattr(self, "search_placeholder", False):
            self.search_entry.delete(0, "end")
            self.search_placeholder = False

    def restore_search_placeholder(self, _event=None):
        if not self.search_entry.get().strip():
            self.search_placeholder = True
            self.search_entry.insert(0, "Search foods or countries")

    def on_search_change(self, *_):
        if getattr(self, "search_placeholder", False):
            return
        self.shuffle_order = None
        self.current_spread = 0
        self.refresh_book()

    def get_visible_recipes(self):
        query = self.search_var.get().strip().casefold() if not self.search_placeholder else ""
        items = []
        pantry_match_counts = {}
        for recipe in sorted(self.recipes, key=lambda r: r.get("name", "").casefold()):
            if self.pinned_only and not recipe.get("favorite", False):
                continue
            ingredients = " ".join(i.get("name", "") for i in recipe.get("ingredients", []))
            haystack = " ".join((recipe.get("name", ""), recipe.get("country", ""),
                                 recipe.get("category", ""), recipe.get("description", ""), ingredients)).casefold()
            if query and query not in haystack:
                continue
            if self.pantry_terms:
                ingredient_text = " ".join(i.get("name", "") for i in recipe.get("ingredients", [])).casefold()
                matches = sum(1 for term in self.pantry_terms if term in ingredient_text)
                if matches == 0:
                    continue
                pantry_match_counts[recipe.get("id")] = matches
            items.append(recipe)
        if self.pantry_terms and not self.shuffle_order:
            items.sort(key=lambda recipe: (-pantry_match_counts.get(recipe.get("id"), 0),
                                           recipe.get("name", "").casefold()))
        if self.shuffle_order:
            order = {rid: index for index, rid in enumerate(self.shuffle_order)}
            items.sort(key=lambda recipe: order.get(recipe.get("id"), len(order)))
        return items

    def refresh_book(self):
        if not hasattr(self, "book_area") or not self.book_area.winfo_exists():
            return
        self.visible_recipes = self.get_visible_recipes()
        total_physical_pages = len(self.visible_recipes) + 1  # the final page is the user's own recipe page
        total_spreads = max(1, (total_physical_pages + 1) // 2)
        self.current_spread = max(0, min(self.current_spread, total_spreads - 1))
        left_index = self.current_spread * 2
        right_index = left_index + 1
        self.draw_food_page(self.page_left, left_index)
        self.draw_food_page(self.page_right, right_index)
        left_number = left_index + 1
        right_number = right_index + 1
        self.page_status.configure(text=f"PAGES {left_number}–{right_number}  OF  {total_physical_pages}")
        self.pin_filter_btn.configure(text="★  Showing pinned" if self.pinned_only else "☆  Pinned")

    def draw_food_page(self, page, page_index):
        for child in page.winfo_children():
            child.destroy()
        page.configure(bg=self.PAPER if page is self.page_left else self.PAPER_BRIGHT)
        paper_bg = page.cget("bg")
        page_recipe = self.visible_recipes[page_index] if page_index < len(self.visible_recipes) else None

        if page_index == len(self.visible_recipes):
            self.draw_create_page(page, page_index + 1)
            return
        if page_recipe is None:
            tk.Label(page, text="THE NEXT CHAPTER", bg=paper_bg, fg=self.MUTED_INK,
                     font=("Segoe UI", 9, "bold")).pack(anchor="w")
            tk.Label(page, text="Your cookbook\ncontinues here.", bg=paper_bg, fg=self.INK,
                     font=("Georgia", 25, "bold"), justify="center").pack(expand=True)
            return

        recipe = page_recipe
        top = tk.Frame(page, bg=paper_bg)
        top.pack(fill="x")
        tk.Label(top, text=f"THE WORLD COOKBOOK   /   {page_index + 1:02d}",
                 bg=paper_bg, fg=self.TERRACOTTA, font=("Segoe UI", 8, "bold")).pack(side="left")
        pin_text = "★ SAVED" if recipe.get("favorite") else "☆ SAVE FOR LATER"
        tk.Label(top, text=pin_text, bg=paper_bg,
                 fg=self.GREEN if recipe.get("favorite") else self.MUTED_INK,
                 font=("Segoe UI", 8, "bold")).pack(side="right")

        # Food illustration sits in a large colored plate-like panel.
        hero = tk.Frame(page, bg="#e9dfcb", height=185,
                        highlightbackground="#d7c4a4", highlightthickness=1)
        hero.pack(fill="x", pady=(18, 14))
        hero.pack_propagate(False)
        tk.Label(hero, text=self.food_emoji(recipe), bg="#e9dfcb", fg=self.INK,
                 font=("Segoe UI Emoji", 76)).pack(expand=True)

        tk.Label(page, text=("FROM  " + recipe.get("country", "AROUND THE WORLD").upper()),
                 bg=paper_bg, fg=self.TERRACOTTA, font=("Segoe UI", 8, "bold")).pack(anchor="center")
        title = tk.Label(page, text=recipe.get("name", "Untitled food"), bg=paper_bg,
                         fg=self.INK, font=("Georgia", 22, "bold"),
                         wraplength=450, justify="center")
        title.pack(fill="x", pady=(5, 7))
        total = int(recipe.get("prep", 0)) + int(recipe.get("cook", 0))
        meta = tk.Frame(page, bg="#e8ddc8")
        meta.pack(anchor="center", pady=(1, 10))
        for text in (recipe.get("category", "Food").upper(), f"{total} MIN", f"SERVES {recipe.get('servings', 4)}"):
            tk.Label(meta, text=text, bg="#e8ddc8", fg=self.INK,
                     padx=10, pady=7, font=("Segoe UI", 8, "bold")).pack(side="left", padx=2)
        description = recipe.get("description", "A dish from the world cookbook.")
        tk.Label(page, text=description, bg=paper_bg, fg=self.MUTED_INK,
                 font=("Segoe UI", 10), justify="center", wraplength=430).pack(pady=(2, 12))
        self.button(page, "VIEW RECIPE  →", lambda r=recipe: self.open_recipe(r["id"]),
                    primary=True).pack(anchor="center", pady=(2, 5), ipadx=16, ipady=3)

        bottom = tk.Frame(page, bg=paper_bg)
        bottom.pack(fill="x", side="bottom")
        tk.Frame(bottom, bg="#d7c5a8", height=1).pack(fill="x", pady=(3, 7))
        tk.Label(bottom, text="INGREDIENTS  ·  EQUIPMENT  ·  STEP-BY-STEP METHOD",
                 bg=paper_bg, fg="#9a8367", font=("Segoe UI", 7, "bold")).pack(anchor="center")

    def draw_create_page(self, page, page_number):
        bg = page.cget("bg")
        self.ui_label(page, f"THE WORLD COOKBOOK  ·  PAGE {page_number:02d}", 8,
                      self.TERRACOTTA, True, bg).pack(anchor="w")
        content = tk.Frame(page, bg=bg)
        content.pack(fill="both", expand=True)
        self.ui_label(content, "✍️", 55, self.INK, False, bg).pack(pady=(35, 5))
        self.ui_label(content, "Your page.", 26, self.INK, True, bg).pack(pady=(0, 8))
        self.ui_label(content, "Add a food you love. Write what goes into it,\nwhat tools you need, and every cooking step.",
                      10, self.MUTED_INK, False, bg, justify="center").pack(pady=(0, 17))
        self.button(content, "＋  CREATE YOUR OWN RECIPE", self.open_editor,
                    primary=True).pack(pady=(4, 9))
        self.ui_label(content, "Your own recipes are saved on this PC.", 8,
                      self.MUTED_INK, False, bg).pack(pady=(5, 0))
        bottom = tk.Frame(page, bg=bg)
        bottom.pack(fill="x", side="bottom")
        tk.Frame(bottom, bg="#d7c5a8", height=1).pack(fill="x", pady=(3, 7))
        self.ui_label(bottom, "THE LAST PAGE IS YOURS TO FILL", 7,
                      "#9a8367", True, bg).pack(anchor="center")

    def draw_turning_sheet(self, canvas, width, height, background, edge_side):
        """Draw the moving paper edge and soft shadow for the page-turn effect."""
        canvas.configure(bg=background)
        canvas.delete("all")
        width = max(2, int(width))
        height = max(2, int(height))
        canvas.create_rectangle(0, 0, width, height, fill=background, outline="")

        if edge_side == "right":
            edge = max(2, width - 7)
            points = [edge - 3, 0, edge, height * 0.22, edge - 2, height * 0.5,
                      edge, height * 0.78, edge - 3, height]
            shadow_points = [edge - 8, 0, edge - 5, height * 0.22, edge - 7,
                             height * 0.5, edge - 5, height * 0.78, edge - 8, height]
        else:
            edge = min(width - 2, 7)
            points = [edge + 3, 0, edge, height * 0.22, edge + 2, height * 0.5,
                      edge, height * 0.78, edge + 3, height]
            shadow_points = [edge + 8, 0, edge + 5, height * 0.22, edge + 7,
                             height * 0.5, edge + 5, height * 0.78, edge + 8, height]

        canvas.create_line(*shadow_points, smooth=True, splinesteps=18,
                           fill="#c2a987", width=5)
        canvas.create_line(*points, smooth=True, splinesteps=18,
                           fill="#fffdf6", width=2)
        if width > 190:
            canvas.create_text(width // 2, 34, text="THE WORLD COOKBOOK",
                               fill="#b59a76", font=("Georgia", 8, "bold"))
            canvas.create_line(width * 0.25, 50, width * 0.75, 50,
                               fill="#dfc9a8", width=1)

    def animate_to_spread(self, target_spread):
        if self.is_turning:
            return
        self.root.update_idletasks()
        physical_pages = len(self.visible_recipes) + 1
        spread_count = max(1, (physical_pages + 1) // 2)
        target_spread = max(0, min(spread_count - 1, int(target_spread)))
        if target_spread == self.current_spread:
            return

        direction = 1 if target_spread > self.current_spread else -1
        left_x = self.page_left.winfo_x()
        left_width = self.page_left.winfo_width()
        spine_x = self.book_spine.winfo_x()
        spine_width = max(1, self.book_spine.winfo_width())
        right_x = self.page_right.winfo_x()
        right_width = self.page_right.winfo_width()
        page_y = self.page_left.winfo_y()
        page_height = self.page_left.winfo_height()

        if min(left_width, right_width, page_height) < 20:
            self.current_spread = target_spread
            self.refresh_book()
            return

        self.is_turning = True
        canvas = tk.Canvas(self.book_area, bg=self.PAPER_BRIGHT,
                           highlightthickness=0, bd=0)
        self.turn_canvas = canvas
        half_frames = 13
        total_frames = half_frames * 2

        def ease(value):
            return value * value * (3 - 2 * value)

        def place_sheet(x, width, background, edge_side):
            width = max(2, int(width))
            x = int(x)
            canvas.place(x=x, y=page_y, width=width, height=page_height)
            self.draw_turning_sheet(canvas, width, page_height, background, edge_side)

        def animate(frame=0):
            if not self.root.winfo_exists() or not canvas.winfo_exists():
                self.is_turning = False
                self.turn_canvas = None
                return

            if frame <= half_frames:
                fraction = 1.0 - ease(frame / half_frames)
                if direction > 0:
                    width = right_width * fraction
                    place_sheet(right_x, width, self.PAPER_BRIGHT, "right")
                else:
                    width = left_width * fraction
                    place_sheet(spine_x - width, width, self.PAPER, "left")
            else:
                if frame == half_frames + 1:
                    self.current_spread = target_spread
                    self.refresh_book()
                fraction = ease((frame - half_frames) / half_frames)
                if direction > 0:
                    width = left_width * fraction
                    place_sheet(spine_x - width, width, self.PAPER, "left")
                else:
                    width = right_width * fraction
                    place_sheet(right_x, width, self.PAPER_BRIGHT, "right")

            if frame >= total_frames:
                canvas.destroy()
                self.turn_canvas = None
                self._turn_after_id = None
                self.is_turning = False
                self.refresh_book()
                return

            self._turn_after_id = self.root.after(18, lambda: animate(frame + 1))

        animate()

    def cancel_page_turn(self):
        if self._turn_after_id is not None:
            try:
                self.root.after_cancel(self._turn_after_id)
            except tk.TclError:
                pass
            self._turn_after_id = None
        if self.turn_canvas is not None:
            try:
                if self.turn_canvas.winfo_exists():
                    self.turn_canvas.destroy()
            except tk.TclError:
                pass
            self.turn_canvas = None
        self.is_turning = False

    def turn_pages(self, direction):
        physical_pages = len(self.visible_recipes) + 1
        spread_count = max(1, (physical_pages + 1) // 2)
        target = max(0, min(spread_count - 1, self.current_spread + direction))
        self.animate_to_spread(target)

    def go_to_last_page(self):
        physical_pages = len(self.visible_recipes) + 1
        target = max(0, (physical_pages - 1) // 2)
        self.animate_to_spread(target)

    def toggle_pinned_filter(self):
        self.pinned_only = not self.pinned_only
        self.current_spread = 0
        self.refresh_book()

    # -------------------- food detail pages --------------------
    def open_recipe(self, recipe_id):
        recipe = next((r for r in self.recipes if r.get("id") == recipe_id), None)
        if not recipe:
            return
        if self.detail_window and self.detail_window.winfo_exists():
            self.detail_window.destroy()
        self.selected_recipe_id = recipe_id
        self.current_step = 0
        window = tk.Toplevel(self.root)
        self.detail_window = window
        window.title(f"{recipe.get('name', 'Food')} | Recipe")
        window.geometry("1240x820")
        window.minsize(980, 680)
        window.configure(bg=self.BG, cursor="pencil")
        window.transient(self.root)

        head = tk.Frame(window, bg=self.BG_SOFT, height=78)
        head.pack(fill="x")
        head.pack_propagate(False)
        self.button(head, "← BACK TO THE BOOK", window.destroy, compact=True,
                    bg="#4a372b").pack(side="left", padx=19, pady=17)
        title_box = tk.Frame(head, bg=self.BG_SOFT)
        title_box.pack(side="left", padx=11, pady=13)
        self.detail_title = self.ui_label(title_box, recipe.get("name", "Food"), 17,
                                          self.GOLD, True, self.BG_SOFT)
        self.detail_title.pack(anchor="w")
        self.detail_subtitle = self.ui_label(title_box, "", 8, "#c5b49d", False, self.BG_SOFT)
        self.detail_subtitle.pack(anchor="w", pady=(2, 0))
        self.pin_button = self.button(head, "☆ PIN THIS FOOD", lambda: self.toggle_recipe_pin(recipe_id),
                                      compact=True)
        self.pin_button.pack(side="right", padx=19, pady=17)

        meta = tk.Frame(window, bg=self.PANEL)
        meta.pack(fill="x", padx=20, pady=(15, 0))
        self.detail_meta = self.ui_label(meta, "", 9, self.PAPER, True, self.PANEL)
        self.detail_meta.pack(anchor="center", pady=10)

        body = tk.Frame(window, bg=self.BG)
        body.pack(fill="both", expand=True, padx=20, pady=16)
        body.grid_columnconfigure(0, weight=1, uniform="detailpage")
        body.grid_columnconfigure(1, minsize=14)
        body.grid_columnconfigure(2, weight=1, uniform="detailpage")
        body.grid_rowconfigure(0, weight=1)
        self.detail_left = tk.Frame(body, bg=self.PAPER, padx=21, pady=18)
        self.detail_left.grid(row=0, column=0, sticky="nsew")
        tk.Frame(body, bg="#b99a70", width=14).grid(row=0, column=1, sticky="ns")
        self.detail_right = tk.Frame(body, bg=self.PAPER_BRIGHT, padx=22, pady=18)
        self.detail_right.grid(row=0, column=2, sticky="nsew")
        self.build_ingredient_equipment_page(recipe)
        self.build_steps_page(recipe)
        self.update_detail_header(recipe)

        if recipe.get("custom"):
            bottom = tk.Frame(window, bg=self.BG)
            bottom.pack(fill="x", padx=20, pady=(0, 13))
            self.button(bottom, "Edit my recipe", lambda r=recipe: self.open_editor(r),
                        compact=True).pack(side="right")
            self.button(bottom, "Delete my recipe", lambda r=recipe: self.delete_custom_recipe(r),
                        compact=True, bg="#6b3930").pack(side="right", padx=8)

    def update_detail_header(self, recipe):
        self.detail_title.configure(text=recipe.get("name", "Food"))
        self.detail_subtitle.configure(text=f"{recipe.get('country', 'Around the world')}  ·  {recipe.get('category', 'Food')}")
        total = int(recipe.get("prep", 0)) + int(recipe.get("cook", 0))
        self.detail_meta.configure(text=f"PREP  {recipe.get('prep', 0)} MIN     •     COOK  {recipe.get('cook', 0)} MIN     •     TOTAL  {total} MIN     •     SERVES {recipe.get('servings', 4)}")
        self.pin_button.configure(text="★  PINNED" if recipe.get("favorite") else "☆ PIN THIS FOOD")

    def build_ingredient_equipment_page(self, recipe):
        page = self.detail_left
        self.ui_label(page, "THE SHOPPING & PREP PAGE", 8, self.TERRACOTTA, True, self.PAPER).pack(anchor="w")
        self.ui_label(page, "What you need", 23, self.INK, True, self.PAPER).pack(anchor="w", pady=(6, 10))

        serving_row = tk.Frame(page, bg=self.PAPER)
        serving_row.pack(fill="x", pady=(0, 7))
        tk.Label(serving_row, text="Servings", bg=self.PAPER, fg=self.INK,
                 font=("Segoe UI", 9, "bold")).pack(side="left")
        self.detail_servings = tk.IntVar(value=int(recipe.get("servings", 4)))
        spin = ttk.Spinbox(serving_row, from_=1, to=30, width=5, textvariable=self.detail_servings,
                           command=lambda r=recipe: self.refresh_ingredient_checks(r))
        spin.pack(side="right")
        spin.bind("<Return>", lambda _e, r=recipe: self.refresh_ingredient_checks(r))
        spin.bind("<FocusOut>", lambda _e, r=recipe: self.refresh_ingredient_checks(r))

        tk.Frame(page, bg="#d7c5a8", height=1).pack(fill="x", pady=(0, 9))
        self.ui_label(page, "INGREDIENTS  ·  TICK THEM OFF", 8, self.TERRACOTTA, True, self.PAPER).pack(anchor="w", pady=(0, 5))
        ingredient_box = tk.Frame(page, bg=self.PAPER)
        ingredient_box.pack(fill="both", expand=True)
        self.ingredient_host = ingredient_box
        self.refresh_ingredient_checks(recipe)

        tk.Frame(page, bg="#d7c5a8", height=1).pack(fill="x", pady=(8, 8))
        self.ui_label(page, "EQUIPMENT  ·  TOOLS YOU NEED", 8, self.TERRACOTTA, True, self.PAPER).pack(anchor="w", pady=(0, 5))
        equipment_frame = tk.Frame(page, bg=self.PAPER)
        equipment_frame.pack(fill="x")
        for tool in recipe.get("equipment", guess_equipment(recipe)):
            row = tk.Frame(equipment_frame, bg=self.PAPER)
            row.pack(fill="x", pady=2)
            tk.Label(row, text="◆", bg=self.PAPER, fg=self.GOLD,
                     font=("Segoe UI", 8)).pack(side="left", padx=(2, 8))
            tk.Label(row, text=tool, bg=self.PAPER, fg=self.INK,
                     font=("Segoe UI", 9), anchor="w").pack(side="left", fill="x")
        tk.Label(page, text="Use an adult's help for hot pans, ovens, and sharp knives.",
                 bg=self.PAPER, fg=self.MUTED_INK, font=("Segoe UI", 8, "italic")).pack(anchor="w", pady=(8, 0))

    def refresh_ingredient_checks(self, recipe):
        if not hasattr(self, "ingredient_host") or not self.ingredient_host.winfo_exists():
            return
        try:
            serving_count = max(1, min(30, int(self.detail_servings.get())))
        except (ValueError, tk.TclError):
            serving_count = int(recipe.get("servings", 4))
            self.detail_servings.set(serving_count)
        multiplier = serving_count / max(1, int(recipe.get("servings", 4)))
        for child in self.ingredient_host.winfo_children():
            child.destroy()
        self.detail_ingredient_vars = []
        for item in recipe.get("ingredients", []):
            amount, unit, name = item.get("amount"), item.get("unit", ""), item.get("name", "ingredient")
            if isinstance(amount, (int, float)):
                amount_text = nice_number(float(amount) * multiplier)
                line = f"{amount_text} {unit} {name}".strip()
            else:
                line = name
            var = tk.BooleanVar(value=False)
            self.detail_ingredient_vars.append(var)
            check = tk.Checkbutton(self.ingredient_host, text=line, variable=var,
                                   anchor="w", justify="left", wraplength=450,
                                   bg=self.PAPER, fg=self.INK, activebackground=self.PAPER,
                                   activeforeground=self.INK, selectcolor="#e4d2b5",
                                   font=("Segoe UI", 9), relief="flat", bd=0,
                                   highlightthickness=0, padx=2, pady=3, cursor="pencil")
            check.pack(fill="x", anchor="w")

    def build_steps_page(self, recipe):
        page = self.detail_right
        self.ui_label(page, "FROM THE KITCHEN", 8, self.TERRACOTTA, True, self.PAPER_BRIGHT).pack(anchor="w")
        self.ui_label(page, "How to make it", 23, self.INK, True, self.PAPER_BRIGHT).pack(anchor="w", pady=(6, 3))
        self.ui_label(page, "Follow the steps in order, one at a time.", 9,
                      self.MUTED_INK, False, self.PAPER_BRIGHT).pack(anchor="w")
        tk.Frame(page, bg="#d7c5a8", height=1).pack(fill="x", pady=13)
        self.step_counter = tk.Label(page, text="STEP 1", bg=self.PAPER_BRIGHT,
                                     fg=self.TERRACOTTA, font=("Segoe UI", 9, "bold"))
        self.step_counter.pack(anchor="w")
        card = tk.Frame(page, bg="#f0e2ca", padx=20, pady=19,
                        highlightbackground="#dfc9a8", highlightthickness=1)
        card.pack(fill="both", expand=True, pady=(10, 12))
        self.step_number = tk.Label(card, text="01", bg="#f0e2ca", fg="#c39a61",
                                    font=("Georgia", 38, "bold"))
        self.step_number.pack(anchor="w")
        self.step_text = tk.Label(card, text="", bg="#f0e2ca", fg=self.INK,
                                  font=("Georgia", 15), justify="left", anchor="nw",
                                  wraplength=450)
        self.step_text.pack(fill="both", expand=True, anchor="nw", pady=(10, 6))
        self.step_progress = tk.Label(page, text="", bg=self.PAPER_BRIGHT,
                                      fg=self.MUTED_INK, font=("Segoe UI", 8))
        self.step_progress.pack(anchor="w", pady=(0, 9))
        nav = tk.Frame(page, bg=self.PAPER_BRIGHT)
        nav.pack(fill="x")
        self.previous_step_btn = self.button(nav, "← Previous step", self.previous_step,
                                             compact=True, bg="#e2d2b8", fg=self.INK)
        self.previous_step_btn.pack(side="left")
        self.next_step_btn = self.button(nav, "Next step →", self.next_step,
                                         primary=True, compact=True)
        self.next_step_btn.pack(side="right")
        self.show_step(recipe)

    def get_selected_recipe(self):
        return next((r for r in self.recipes if r.get("id") == self.selected_recipe_id), None)

    def show_step(self, recipe=None):
        recipe = recipe or self.get_selected_recipe()
        if not recipe:
            return
        steps = recipe.get("steps", [])
        if not steps:
            self.step_counter.configure(text="NO STEPS YET")
            self.step_number.configure(text="—")
            self.step_text.configure(text="Add instructions to this recipe.")
            self.step_progress.configure(text="")
            return
        self.current_step = max(0, min(self.current_step, len(steps) - 1))
        self.step_counter.configure(text=f"STEP {self.current_step + 1:02d} OF {len(steps):02d}")
        self.step_number.configure(text=f"{self.current_step + 1:02d}")
        self.step_text.configure(text=steps[self.current_step])
        self.step_progress.configure(text=f"Step {self.current_step + 1} of {len(steps)}  ·  {int((self.current_step + 1) / len(steps) * 100)}% complete")
        self.previous_step_btn.configure(state="normal" if self.current_step > 0 else "disabled")
        self.next_step_btn.configure(text="Finish recipe ✓" if self.current_step == len(steps) - 1 else "Next step →")

    def next_step(self):
        recipe = self.get_selected_recipe()
        if not recipe:
            return
        if self.current_step < len(recipe.get("steps", [])) - 1:
            self.current_step += 1
            self.show_step(recipe)
        else:
            messagebox.showinfo("Recipe complete", "That's the final step! Check that the food is cooked safely, then enjoy.", parent=self.detail_window)

    def previous_step(self):
        if self.current_step > 0:
            self.current_step -= 1
            self.show_step()

    def toggle_recipe_pin(self, recipe_id):
        recipe = next((r for r in self.recipes if r.get("id") == recipe_id), None)
        if not recipe:
            return
        recipe["favorite"] = not recipe.get("favorite", False)
        self.save_recipes()
        self.pin_button.configure(text="★  PINNED" if recipe["favorite"] else "☆ PIN THIS FOOD")
        self.refresh_book()

    # -------------------- make your own last-page recipe --------------------
    def open_editor(self, recipe=None):
        editing = recipe is not None
        window = tk.Toplevel(self.root)
        window.title("Edit your recipe" if editing else "Write a new cookbook page")
        window.geometry("900x850")
        window.minsize(760, 700)
        window.configure(bg=self.BG, cursor="pencil")
        window.transient(self.root)
        window.grab_set()

        outer = tk.Frame(window, bg=self.BG)
        outer.pack(fill="both", expand=True, padx=23, pady=19)
        self.ui_label(outer, "EDIT YOUR FOOD PAGE" if editing else "WRITE YOUR OWN FOOD PAGE",
                      19, self.GOLD, True, self.BG).pack(anchor="w")
        self.ui_label(outer, "Add the food, the kitchen tools, the ingredients, and the steps.",
                      9, "#c5b49d", False, self.BG).pack(anchor="w", pady=(3, 13))

        defaults = recipe or {
            "name": "", "country": "", "flag": "🍽️", "category": "Main course",
            "prep": 10, "cook": 20, "servings": 4, "description": "",
            "ingredients": [], "equipment": ["Mixing bowl", "Measuring cups and spoons", "Frying pan"],
            "steps": [], "favorite": True
        }
        fields = tk.Frame(outer, bg=self.BG)
        fields.pack(fill="x")
        fields.grid_columnconfigure(1, weight=1)
        field_vars = {}
        specs = [
            ("Food name", "name"), ("Country / origin", "country"),
            ("Food emoji", "flag"), ("Category", "category"),
            ("Prep minutes", "prep"), ("Cook minutes", "cook"),
            ("Servings", "servings"), ("Short description", "description")
        ]
        for row, (caption, key) in enumerate(specs):
            tk.Label(fields, text=caption, bg=self.BG, fg="#c5b49d",
                     font=("Segoe UI", 9, "bold")).grid(row=row, column=0, sticky="w", padx=(0, 13), pady=3)
            var = tk.StringVar(value=str(defaults.get(key, "")))
            field_vars[key] = var
            ttk.Entry(fields, textvariable=var).grid(row=row, column=1, sticky="ew", pady=3)

        def make_text_box(parent, caption, initial, height):
            tk.Label(parent, text=caption, bg=self.BG, fg=self.GOLD,
                     font=("Segoe UI", 9, "bold")).pack(anchor="w", pady=(9, 4))
            box = tk.Text(parent, height=height, bg="#fff8ec", fg=self.INK,
                          insertbackground=self.INK, relief="flat", padx=10, pady=8,
                          font=("Segoe UI", 9), wrap="word")
            box.pack(fill="x")
            box.insert("1.0", initial)
            return box

        ingredients_text = "\n".join(self.ingredient_to_line(i) for i in defaults.get("ingredients", []))
        equipment_text = "\n".join(defaults.get("equipment", []))
        steps_text = "\n".join(defaults.get("steps", []))
        ingredients_box = make_text_box(outer, "INGREDIENTS  ·  ONE PER LINE", ingredients_text, 5)
        equipment_box = make_text_box(outer, "EQUIPMENT  ·  ONE TOOL PER LINE (E.G. LARGE POT, GRILL, OVEN)", equipment_text, 3)
        steps_box = make_text_box(outer, "COOKING STEPS  ·  ONE STEP PER LINE", steps_text, 5)

        pin_var = tk.BooleanVar(value=bool(defaults.get("favorite", True)))
        tk.Checkbutton(outer, text="Pin this recipe so I can find it quickly", variable=pin_var,
                       bg=self.BG, fg=self.PAPER, activebackground=self.BG,
                       activeforeground=self.PAPER, selectcolor=self.PANEL,
                       font=("Segoe UI", 9), cursor="pencil").pack(anchor="w", pady=(10, 5))
        footer = tk.Frame(outer, bg=self.BG)
        footer.pack(fill="x", pady=(9, 0))

        def save_recipe():
            try:
                prep = int(field_vars["prep"].get())
                cook = int(field_vars["cook"].get())
                servings = int(field_vars["servings"].get())
                if prep < 0 or cook < 0 or not 1 <= servings <= 30:
                    raise ValueError
            except ValueError:
                messagebox.showwarning("Recipe details", "Prep and cook time must be 0 or more. Servings must be 1–30.", parent=window)
                return
            name = field_vars["name"].get().strip()
            country = field_vars["country"].get().strip()
            if not name or not country:
                messagebox.showwarning("Missing details", "Please enter the food name and its country or origin.", parent=window)
                return
            ingredients = [parse_ingredient_line(line) for line in ingredients_box.get("1.0", "end").splitlines()]
            ingredients = [item for item in ingredients if item]
            equipment = [line.strip() for line in equipment_box.get("1.0", "end").splitlines() if line.strip()]
            steps = [line.strip() for line in steps_box.get("1.0", "end").splitlines() if line.strip()]
            if not ingredients or not equipment or not steps:
                messagebox.showwarning("Recipe is incomplete", "Add at least one ingredient, one equipment item, and one cooking step.", parent=window)
                return
            data = {
                "id": recipe["id"] if editing else f"custom_{os.urandom(6).hex()}",
                "name": name, "country": country, "flag": field_vars["flag"].get().strip() or "🍽️",
                "category": field_vars["category"].get().strip() or "Other",
                "prep": prep, "cook": cook, "servings": servings,
                "description": field_vars["description"].get().strip(),
                "ingredients": ingredients, "equipment": equipment, "steps": steps,
                "favorite": pin_var.get(), "custom": True
            }
            saved = normalise_recipe(data)
            if editing:
                for index, old_recipe in enumerate(self.recipes):
                    if old_recipe.get("id") == recipe.get("id"):
                        self.recipes[index] = saved
                        break
            else:
                self.recipes.append(saved)
            self.save_recipes()
            self.pinned_only = False
            self.search_var.set("")
            self.search_placeholder = False
            self.search_entry.delete(0, "end")
            self.current_spread = max(0, (len(self.get_visible_recipes()) - 1) // 2)
            self.refresh_book()
            if editing and self.detail_window and self.detail_window.winfo_exists():
                self.detail_window.destroy()
            window.destroy()

        self.button(footer, "Cancel", window.destroy, compact=True, bg="#4a372b").pack(side="right", padx=(8, 0))
        self.button(footer, "SAVE TO MY COOKBOOK", save_recipe, primary=True).pack(side="right")

    @staticmethod
    def ingredient_to_line(item):
        amount = item.get("amount")
        unit = item.get("unit", "")
        name = item.get("name", "")
        if amount is None:
            return name
        return f"{nice_number(float(amount))} {unit} {name}".strip()

    def delete_custom_recipe(self, recipe):
        if not messagebox.askyesno("Delete my recipe", f"Delete '{recipe.get('name', 'this recipe')}' from your cookbook?", parent=self.detail_window):
            return
        self.recipes = [r for r in self.recipes if r.get("id") != recipe.get("id")]
        self.save_recipes()
        if self.detail_window and self.detail_window.winfo_exists():
            self.detail_window.destroy()
        self.refresh_book()

    def on_close(self):
        self.cancel_page_turn()
        self.save_recipes(silent=True)
        if self.detail_window and self.detail_window.winfo_exists():
            self.detail_window.destroy()
        self.root.destroy()


def main():
    root = tk.Tk()
    RecipeStudio(root)
    root.mainloop()


if __name__ == "__main__":
    main()
