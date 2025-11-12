names=["Tung","Manh","Anh","Duc","Minh"]
uniqe_name=set(names)
print(uniqe_name)

uniqe_names={"Thanh","Huy","Long","Duc","Minh"}
print(uniqe_names)

numbers={1,2,3,4,5,6,7,8,9,1,2,3,4}
print(numbers)
numbers.add(10,)
print(numbers)
numbers.update([11,12,13])
print(numbers)

numbers.remove(1)
numbers.discard(2)
numbers.pop()
print(numbers)

for names in uniqe_name:
    print(names)


squares = {numbers**2 for numbers in range(1,7)}
print(squares)
