immutable_var = (1, 2, 'a', 'b')
print("Immutable tuple:", immutable_var)

mutable_list = [1, 2, 'a', 'b']
mutable_list.append('Modified')
mutable_list[0] = 10
print("Mutable list:", mutable_list)

immutable_var[0] = 100