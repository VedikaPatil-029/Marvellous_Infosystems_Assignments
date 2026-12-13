import sys

a = 10
b = 10.5
c = "Hello"
d = [10, 20, 30]
e = (10, 20, 30)

print("Integer:", sys.getsizeof(a), "bytes")
print("Float:", sys.getsizeof(b), "bytes")
print("String:", sys.getsizeof(c), "bytes")
print("List:", sys.getsizeof(d), "bytes")
print("Tuple:", sys.getsizeof(e), "bytes")