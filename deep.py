x = input("what is the meaning of life, the universe and everything? ")
y = " ".join(x.lower().split())
if y == "42" or y == "forty-two" or y == "forty two":
 print("yes")

else:
 print("no")
