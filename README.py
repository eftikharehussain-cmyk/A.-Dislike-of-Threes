# A.-Dislike-of-Threes
t = int(input())
for _ in range(t):
	k = int(input())
	x = 1
	count = 0
	while True:
		if x % 3 != 0 and x % 10 != 3:
			count += 1
			if count == k:
				print(x)
				break
		x += 1
