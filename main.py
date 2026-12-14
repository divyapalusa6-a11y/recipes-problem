def most_varied(recipes):
# Write your solution here!
    unique_ingredients = {}
    for _,chef_name, ingredients in recipes:
        if chef_name not in unique_ingredients:
            unique_ingredients[chef_name] = set(ingredients)
        else:
            for ingredient in ingredients:
                unique_ingredients[chef_name].add(ingredient)

    count =[]
    for chef_name, ingredients in unique_ingredients.items():
        count.append((len(ingredients), chef_name))
    count.sort(reverse=True)
    top_two = count[:2]

    final_result = []
    for _, chef_name in top_two:
        sorted_ingredients = sorted(list(unique_ingredients[chef_name]))
        final_result.append((chef_name, sorted_ingredients))
    print(final_result)
    return final_result

    

recipes_1 = [
    ("Burrito", "Sam", ("Beef", "Cheese", "Tortilla")),
    ("Hot Dish", "Amy", ("Tater tots", "Chicken Cream", "Cheese", "Pepper")),
    ("Stew", "Xinting", ("Beef", "Onion", "Tomato", "Carrot")),
    ("Taco", "Sam", ("Tortilla", "Cheese", "Beef")),
    ("Chalupa", "Sam", ("Tortilla", "Beef", "Cheese")),
    ("Latkes", "Hallie", ("Potato", "Oil")),
    ("Pea Soup", "Xinting", ("Peas", "Onion", "Carrot", "Chicken Stock")),
]

assert most_varied(recipes_1) == [
    ("Xinting", ["Beef", "Carrot", "Chicken Stock", "Onion", "Peas", "Tomato"]), 
    ("Amy", ["Cheese", "Chicken Cream", "Pepper", "Tater tots"])
]

recipes_2 = [
    ("Latkes", "Hallie", ("Potato", "Oil")),
    ("Chalupa", "Sam", ("Tortilla", "Beef", "Cheese")),
]
assert most_varied(recipes_2) == [
    ("Sam", ["Beef", "Cheese", "Tortilla"]),
    ("Hallie", ["Oil", "Potato"])
]

print("All test cases passed!")
print("Finished early? Discuss time & space complexity.")