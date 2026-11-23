thislist = ["apple", "banana", "cherry"]
print(thislist[1])


thislist = ["apple", "banana", "cherry", "hdg"]
print(thislist[-1])

thislist[1] = "blackcurrant"
print(thislist)

# thislist[2:3] = ["blackcurrant", "watermelon"]
# print(thislist)

# add list

name = ["ibrahim", "tamim", "rahim"]
name.append("ratul")
print(name);

name.insert(2, "samim")
print(name)

# remove list 

name.remove("tamim")
print(name)

# loop list
for i in name : print(i) 


friends = ["ibrahim", "tamim", "rahim", "ratul", "samim", "samiha"]
for j in range(len(friends)):
    print(friends[j])
    j=j+1

# Comprehension list
nums = [1, 2, 3, 4, 5]
num = [num * 2 for num in nums]
print(num)
u = [f / 2 for f in nums ]
print(u)

# short list 
nums.sort()
print(nums)

nums.sort(reverse=True)
print(nums)

# copy list
nams = ["ibrahim", "tamim", "rahim"]
new_nams = nams.copy()
print(new_nams)

# add list 
list1 = [ 1,2,3,4]
list2 = [5,6,7,8]
list3 = list1 + list2
print(list3)

list1.extend(list2)
print(list1);