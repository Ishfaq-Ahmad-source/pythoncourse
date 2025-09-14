"""Set: Set is the collection of unordered items,
Each element in the set must be unique and immutable
set contains the unique elements in it
Repeated elements stored only once"""
collection = {11,2,3,14,5,16,17,84,9,10}
collection_1 = {11,12,13,14,15,15,16,17,17}
print(collection)
print(type(collection))
print(collection_1)
print(type(collection_1))
print(collection_1.union(collection)) #Union: combine both set values and return new set
print(collection_1.intersection(collection)) #Intersection: Combine common values and return a newt set
