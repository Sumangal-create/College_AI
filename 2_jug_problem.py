jug1 = 0
jug2 = 0

while jug1 != 2:

    if jug1 == 0:
        jug1 = 4
        print("Fill Jug1 ->", (jug1, jug2))

    elif jug2 == 3:
        jug2 = 0
        print("Empty Jug2 ->", (jug1, jug2))

    else:
        transfer = min(jug1, 3 - jug2)
        jug1 -= transfer
        jug2 += transfer
        print("Pour Jug1 to Jug2 ->", (jug1, jug2))

print("\nGoal Achieved!")
print("Jug1 =", jug1, "litres")
print("Jug2 =", jug2, "litres")