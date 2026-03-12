def OR (a,b):
    return int (a or b)

print("tabla de verdad OR")
print("A B | A A OR B")
for A in [0,1]:
   for b in [0,1]:
      print(A,b, "|", OR(A,b))
      
