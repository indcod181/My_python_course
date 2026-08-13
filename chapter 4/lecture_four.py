info = {
    "key" : "value",
    "name" : "apna college",
    "learning" : "coding"

}
print(info)

info = {
    "key" : "Value",
    "name" : "apna college",
    "learning" : "coding",

}
print(info)

print(type(info))

print(info["name"])
print(info["learning"])
print(info["key"])
print(info["name"])

info["name"] = "inder"
print(info["name"])

student = {
    "name" : "ram ji",
    "subjects" :{
        "phy" :97,
        "chem": 98
    }
}
print(student["subjects"]["phy"])
print(student["subjects"]["chem"])

print(student.keys())



print(list(student.keys()))
print(student.values())

pairs = list(student.items())
print(pairs)

print(student.get("name"))
print(student.update({"name": "ram"}))

#sets in python