# Dictionaries
English={"name":"Moeez ur rehman" ,"age" : 17 , "Class":11 }
English["age"]="foot"
print(English)
English["age"]
English["Surname"]="Qureshi"
print(English)
null_dicitonary={}
null_dicitonary["pc"]="HP"
print(null_dicitonary)

q=English.keys()
print(q)

r=English.values()
print(r)

t=English.items()
print(len(list(t)))

print(t)



print(English.get("name1"))


print(English["name"])


new_dic  = {"Shapes": "Triangle","fruits":"Bananna"}
English.update(new_dic)
print(English)

English.update({"Watch":"Rolex"})
print(English)




English.update({"python":"Java"})
print(English)
