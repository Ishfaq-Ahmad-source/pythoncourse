"""Dictionary: Dictionaries are used to store data values in key value pairs. Dictionaries are mutable(changeable),
unordered and don't allow duplicate keys. """
dict = {"name": "Ishfaq Ahmad", "field": "Data Analyst",
        "Subject":["python","excel","SQL","PowerBI","Statistics"],
        "age" : 23, "is adult": True, "marks": 3.13}
dict1 = {"Name": "Qazi Ishfaq Ahmad", "Subjects": {
    "Maths": 23,
    "English": 64,
    "Physics": 54,
    "Biology": 86,
} }
print(dict.keys())
print(dict["Subject"])
print(dict1.values())
print(dict1.items())
print(dict1.get("Name"))
dict.update({"City":"Islamabad"})
print(dict)
