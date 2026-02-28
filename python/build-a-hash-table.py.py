** start of main.py **

class HashTable:
    def __init__(self):
        self.collection = {}

    def hash(self, string):
        hashed = 0
        for i in string:
            hashed += ord(i)
        return hashed

    def add(self, key, value):
        hashed = self.hash(key)
        if hashed in self.collection.keys():
            self.collection[hashed][key] = value
        else:
            self.collection[hashed] = {key: value}

    def remove(self, key):
        hashed = self.hash(key)
        if hashed in self.collection.keys() and key in self.collection[hashed]:
            self.collection[hashed].pop(key)
        else:
            return

    def lookup(self, key):
        hashed = self.hash(key)
        if hashed in self.collection.keys() and key in self.collection[hashed]:
            return self.collection[hashed][key]
        else:
            return None
            

** end of main.py **

