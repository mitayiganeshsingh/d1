l = [1,24,3,5,7,8,6,9,17,16]
for i in range(len(l)):
	for j in range(len(l) - i - 1):
		if l[j] > l[j + 1]:
			l[j],l[j+1] = l[j+1],l[j]
print(l)
print(f'The first max is : {l[-1]}')
print(f'The first min is : {l[0]}')

