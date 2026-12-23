elements = {
    'hydrogen': {'number': 1, 'weight': 1.00794, 'symbol': 'H'},
    'helium': {'number': 2, 'weight': 4.002602, 'symbol': 'He'}
}

elements['hydrogen']['is_noble_gas'] = False
elements['helium']['is_noble_gas'] = True

print(elements)

points = 174

if points <= 50:
    result = "Congratulations! You won a wooden rabbit!"
elif points <= 150:
    result = "Oh dear, no prize this time."
elif points <= 180:
    result = "Congratulations! You won a wafer-thin mint!"
else:
    result = "Congratulations! You won a penguin!"

print(result)