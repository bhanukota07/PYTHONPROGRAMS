#list uses square brackets.
#lists are indexed
#allow duplictes

my_list  = ['Bhanu',"prakash", 27,"apple",8.85]
print(type(my_list))
print(my_list[0])
my_list.append("kota")
my_list.insert(1,0)
print(len(my_list))
#print((my_list))
my_list.pop()
#print((my_list))

#print(sorted([3,1,2],reverse=True||False))

list  = my_list.copy()
print(list , my_list)