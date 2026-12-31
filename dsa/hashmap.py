# This hashmap will have collision
# YT link: https://www.youtube.com/watch?v=54iv1si4YCM&list=PLeo1K3hjS3uu_n_a__MI_KktGTLYopZ12&index=6

class HashMap:
    def __init__(self):
        self.MAX = 100
        self.array = [None for i in range(self.MAX)]

    def get_hash(self, key):
        hash = 0
        for char in key:
            hash += ord(char)
        return hash % self.MAX

    def __setitem__ (self, key, value):
        key_hash = self.get_hash(key)
        self.array[key_hash] = value

    def __getitem__ (self, key):
        key_hash = self.get_hash(key)
        return self.array[key_hash]
    def __delitem__(self, key):
        key_hash = self.get_hash(key)
        self.array[key_hash] = None
    def __str__(self):
        return str(self.array)
# For every array in array we will store a tuple (key, value). We will always append tuples and if the same is to be updated, we will replace it.
class HashTable:
    def __init__(self):
        self.MAX = 100
        self.array = [[] for i in range(self.MAX)]

    def get_hash(self, key):
        hash = 0
        for char in key:
            hash += ord(char)
        return hash % self.MAX

    def __setitem__ (self, key, value):
        key_hash = self.get_hash(key)
        print(key, key_hash, value)
        found = False
        for idx, element in enumerate(self.array[key_hash]):
            if len(element) == 2 and element[0] == key:
                self.array[key_hash][idx] = (key,value)
                found = True
                break
        if not found:
            self.array[key_hash].append((key, value))

    def __getitem__ (self, key):
        key_hash = self.get_hash(key)
        for element in self.array[key_hash]:
            if element[0] == key:
                return element[1]
        return None

    def __delitem__(self, key):
        key_hash = self.get_hash(key)
        for idx, element in enumerate(self.array[key_hash]):
            if element[0] == key:
                del self.array[key_hash][idx]

    def __str__(self):
        return str(self.array)

hm = HashTable()


hm['march 6'] = 1

hm['6 march'] = 2
print(hm.array)

print(hm['march 6'])

del hm['march 6']
print(hm.array)


# Chaining - On every cell of the array you have a linkedlist, worst case TC - O(n)