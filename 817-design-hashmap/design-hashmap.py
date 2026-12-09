class MyHashMap(object):

    def __init__(self):
        self.d = [-1] * 1000001

    def put(self, key, value):
        self.d[key] = value

    def get(self, key):
        return self.d[key]

    def remove(self, key):
        self.d[key] = -1