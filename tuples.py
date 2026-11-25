mytuple = ("apple", "banana", "cherry")
print(len(mytuple));

# Update Tuples and convert to list
x = ("apple", "banana", "cherry")
y = list(x);
y.append(4);
print(y);
print(type(y));

# Unpacking a Tuple

name = ("ibrahim", "tamim", "rahim")
(a,b,c) =name
print(b)

friends = ("ibrahim", "tamim", "rahim", "ratul", "samim", "samiha")
(g,h,*i) = friends
print(g)
print(i)

# Loop Tuples

for j in mytuple:
    print(j)


# while loop
k=0 
while k < len(friends):
    print(friends[k])
    k=k+1

    # join tuples
    tuple1 = ("a", "b" , "c")
    tuple2 = (1, 2, 3)

tuple3 = tuple1 + tuple2
print(tuple3)

# multiply tuples
fruits = ("apple", "banana", "cherry")
mytupl = fruits * 2

print(mytupl)