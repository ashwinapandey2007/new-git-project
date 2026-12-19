sf_population, sf_area = 864816, 231.89
rio_population, rio_area = 6453682, 486.5

san_francisco_pop_density = sf_population/sf_area
rio_de_janeiro_pop_density = rio_population/rio_area

# Write code that prints True if San Francisco is denser than Rio, and False otherwise
print(san_francisco_pop_density > rio_de_janeiro_pop_density)

username = "Kinari"
timestamp = "04:50"
url = "http://petshop.com/pets/mammals/cats"

print(username + " accessed the site " + url + " at " + timestamp + ".")

given_name = "William"
middle_names = "Bradley"
family_name = "Pitt"

name_length = len(given_name + " " + middle_names + " " + family_name)

driving_license_character_limit = 28
print(name_length <= driving_license_character_limit)