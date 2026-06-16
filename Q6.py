
city=["Bhopal","Indore","Reva","jaipur","Satna","Itarsi","Vidisha","Betul"]

print(city[:5])

print(city[:3:-1])

city.append("Pune")     # Add new city

print(city)

a=city[0]

city.remove(a)  #Remove the first value

print(city)

tup=tuple(city)  #Convert into tuple

print(tup)