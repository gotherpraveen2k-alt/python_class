# What is a Dictionary?

# A dictionary is an unordered collection of items. Each item is stored as a key-value pair.
#     Unordered : Historically, dictionaries were unordered. From Python 3.7 onwards, dictionaries maintain insertion order.
#     Mutable: You can add, remove, and modify key-value pairs after the dictionary has been created.
#     Values can be anything: Values can be of any data type and can be duplicates.
#     Keys: Keys are the unique data in a dict and any immutable datatype can be a key
#     Mapping: Dictionaries are often referred to as "mappings" because they map keys to values.
#     We use the : operator to separate the key and value




# A dictionary with string keys and various values
# person = { "name": "Mohan", "age": 30, "city": "New York" }
# print(person["name"])

# "mohan"


# print(person["age"])

# 30


# print(person["city"])

# new york


# person = {
#     "name": "Berlin",
#     "age": 30,
#     "city": "Berlin"
# }

# print(person["name"])

# Berlin


# print(person["city"])

# Berlin



# data = {
#     1: "Mohan",
#     2: 30,
#     3: "New York",
#     3: "test"
# }
# print(data)

# {1: 'Mohan', 2: 30, 3: 'test'}




# print(data[1])


# mohan

# print(data[2])

# 30


# print(data[3])

# test



# student = dict(
#     name="Charlie",
#     id=101,
#     grade="A"
# )
# print(student)


# {'name': 'Charlie', 'id': 101, 'grade': 'A'}


# print(student[name])

# charlie


# print(student[id])

# 101

# print(student[grade])

# A


# Accessing Values
# a = {"name": "Berlin", "age": 30, "city": "Berlin", "roll_number": 30}
# print( a[ "city" ] )

# Berlin

# print( a[ "roll_number" ] )

# 30


# a = {
#     "name": "Mohan",
#     "age": 30,
#     "city": "New York",
#     "data1": { 
#         "level": "Advanced",
#         "data2": [ 1, 2, 3, 4, 5, { "data3": "dummy_value" } ]
#     }
# }



# print(a["data1"])

#  
#         { "level": "Advanced", "data2": [ 1, 2, 3, 4, 5, { "data3": "dummy_value" } ]  }


# print(a["data1"]["level"])

#     "Advanced"   

# print(a["data1"]["data2"])


#  [ 1, 2, 3, 4, 5, { "data3": "dummy_value" } ]


# print(a["data1"]["data2"][-1])

# { "data3": "dummy_value" }

# print(a["data1"]["data2"][-1][ "data3" ])

# "dummy_value"

# print(a["data1"]["data2"][-1][ "data3" ][-1])

# e




# Adding and Updating the Data

# a = {"name": "Berlin", "age": 30, "city": "Berlin", "roll_number": 30}

 # a["name"] = "Rohit"
 # print(a)


#  {"name":"Rohit" , "age": 30, "city": "Berlin", "roll_number": 30}

# a=["age"]=50

# {"name": "Berlin", "age": 50, "city": "Berlin", "roll_number": 30}



# Modifying Dictionaries



# grades = {"math": 90, "science": 85}
# print(grades)

# {"math": 90, "science": 85}

# print( grades["history"] )

# KeyError


# grades["history"] = 78
# print(grades)


# {"math": 90, "science": 85, "history":78}


# grades = {"math": 90, "science": 85}
# Delete a key-value pair using del
# del grades["science"]
# print(grades)

# {"math": 90,}



#  a={"math": 90, "science": 85, "history":78}

# del a["math"]
# print(a)

# {"science": 85, "history":78}



#  a={"math": 90, "science": 85, "history":78}


#methods 


#.pop()

# print(a.pop("science"))


# {"math": 90, "history":78}























