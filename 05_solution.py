# 1. Create grocery list
my_cart = ["apples", "bananas", "milk"]
print("1. Grocery list:", my_cart)

# 2. Add "bread" to the end
my_cart.append("bread")
print("2. After adding bread:", my_cart)

# 3. Insert "ketchup" at the beginning
my_cart.insert(0, "ketchup")
print("3. After inserting ketchup:", my_cart)

# 4. Remove "bananas"
my_cart.remove("bananas")
print("4. After removing bananas:", my_cart)

# 5. Remove last item and store it
removed_item = my_cart.pop()
print("5. Removed item:", removed_item)

# 6. Extend the list with "rice" and "butter"
my_cart.extend(["rice", "butter"])
print("6. After extending:", my_cart)

# 7. Sort alphabetically
my_cart.sort()
print("7. After sorting:", my_cart)

# 8. Reverse the list
my_cart.reverse()
print("8. After reversing:", my_cart)

# 9. Concatenate with another list
new_list = my_cart + ["juice", "jam"]
print("9. After concatenation:", new_list)

# 10. Duplicate the grocery list twice
duplicated_list = my_cart * 2
print("10. After duplicating twice:", duplicated_list)

# 11. Convert string to list
vegetables = "tomato cucumber spinach"
#List of words
vegetables_words_list = vegetables.split()
print("11. Converted list of words:", vegetables_words_list)
#List of characters
vegetables_characters_list = list(vegetables)
print("11. Converted list of characters:", vegetables_characters_list)