change_hat(Hats.Green_Hat) 

for g in range(8):
	for i in range(8):
		till()
		move(North)

	move(East)
	
while True:
	for i in range(8):
		if can_harvest():
			harvest()
		plant(Entities.Pumpkin)
		move(North)

	move(East)