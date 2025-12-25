class HashTable:
    def __init__(self, size=10):
        self.size = size
        self.table = [[] for _ in range(size)] 

    def hash_func(self, key):
        return hash(key) % self.size

    def insert(self, key, value):
        index = self.hash_func(key)
        for i, (k, v) in enumerate(self.table[index]):
            if k == key:
                self.table[index][i] = (key, value)
                return
        self.table[index].append((key, value))

    def search(self, key):
        index = self.hash_func(key)
        for k, v in self.table[index]:
            if k == key:
                return v
        return None

    def delete(self, key):
        index = self.hash_func(key)
        for i, (k, v) in enumerate(self.table[index]):
            if k == key:
                self.table[index].pop(i)
                print(f"Ключ '{key}' видалено")
                return
        print(f"Ключ '{key}' не знайдено")

    def __str__(self):
        result = ""
        for i, bucket in enumerate(self.table):
            result += f"{i}: {bucket}\n"
        return result
    

ht = HashTable()

ht.insert("apple", 10)
ht.insert("banana", 20)
ht.insert("orange", 30)

print("Початкова таблиця:")
print(ht)

ht.delete("banana")
print("\nПісля видалення 'banana':")
print(ht)

ht.delete("grape")
