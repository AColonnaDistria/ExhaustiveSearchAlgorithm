import time

"""
    c1 = abs(41 - (a[0] + a[1] + a[2] + 11 - a[3]))
    c2 = abs(205 - (a[4] * a[5] + 16 / a[6] - 19))
    c3 = abs(11 - (a[7] - a[8] + a[9] + a[10] + 3))
    c4 = abs(36 - (a[11] + 14 - a[12] + a[13] + a[14])) 
    c5 = abs(40 - (a[15] + a[16] - a[17] - a[18] + a[19])) 

    c6 = abs(-12 - (a[0] + a[4] - a[7] * a[11] + a[15]))
    c7 = abs(51 - (a[1] / a[5] + a[8] + 14 + a[16]))    
    c8 = abs(0 - (a[2] + 16 + a[9] - a[12] * a[17]))
    c9 = abs(21 - (11 - a[6] - a[10] - a[13] + a[18]))
    c10 = abs(218 - (a[3] + 19 - 3 + a[14] * a[19]))

    must verify (c1 == c2 == c3 == c4 == c5 == c6 == c7 == c8 == c9 == c10 == 0)
"""

def test(sol):
    a0, a1, a2, a3, a4, a5, a6, a7, a8, a9, a10, a11, a12, a13, a14, a15, a16, a17, a18, a19 = sol

    c1 = abs(41 - (a0 + a1 + a2 + 11 - a3))
    c2 = abs(205 - (a4 * a5 + 16 / a6 - 19))
    c3 = abs(11 - (a7 - a8 + a9 + a10 + 3))
    c4 = abs(36 - (a11 + 14 - a12 + a13 + a14)) 
    c5 = abs(40 - (a15 + a16 - a17 - a18 + a19))

    c6 = abs(-12 - (a0 + a4 - a7 * a11 + a15))
    c7 = abs(51 - (a1 / a5 + a8 + 14 + a16))    
    c8 = abs(0 - (a2 + 16 + a9 - a12 * a17))
    c9 = abs(21 - (11 - a6 - a10 - a13 + a18))
    c10 = abs(218 - (a3 + 19 - 3 + a14 * a19))

    return (c1 + c2 + c3 + c4 + c5 + c6 + c7 + c8 + c9 + c10 == 0)

# list of all possibles triples (a3, a14, a19), by examining each possibility from a3=1 to a3=25 we can deduce only 20 possibilities
S0_dict = {2: [(8,25), (25,8)], 7: [(13,15), (15,13)], 10: [(16, 12), (12, 16), (8, 24), (24, 8)], 12: [(10, 19), (19, 10)], 13: [(21, 9), (9, 21)], 15: [(11,17),(17,11)], 18: [(8,23), (23, 8)], 22: [(20,9), (9, 20), (12,15), (15,12)]}

S0 = []
for a3 in S0_dict.keys():
    for a14, a19 in S0_dict[a3]:
        # verifies c10
        S0.append((a3, a14, a19))

S = []
for s in S0:
    a3, a14, a19 = s
    for a4 in range(1, 26):
        for a5 in range(1, 26):
            for a6 in range(1, 26):
                # verifies c2 == c10 == 0
                if len(set([a3, a4, a5, a6, a14, a19])) == len([a3, a4, a5, a6, a14, a19]):     # each one is different
                    if 16 % a6 == 0 and a4 * a5 + 16 / a6 == 224:
                        print("a3=", a3, "a4=", a4, "a5 = ", a5, "a6 =", a6, "a14 =", a14, "a19=", a19)
                        S.append((a3, a4, a5, a6, a14, a19))

print("S verifies c2 == c10 == 0, |S|=", len(S))

S2 = []
for s in S:
    a3, a4, a5, a6, a14, a19 = s
    for a1 in range(1, 26):
        for a16 in range(1, 26):
            # verifies c2 == c7 == c10 == 0
            # a1 % a5 == 0 and a1 / a5 + a8 + a16 == 37
            if a1 % a5 == 0:
                a8 = 37 - a1 / a5 - a16  # needed if c7 is true
                if 1 <= a8 <= 25 and len(set([a1, a3, a4, a5, a6, a8, a14, a16, a19])) == len([a1, a3, a4, a5, a6, a8, a14, a16, a19]): # each one is different
                    print("a1=", a1, "a3=", a3, "a5=", a5, "a8=", a8, "a14=", a14, "a16=", a16, "a19=", a19)
                    S2.append((a1, a3, a4, a5, a6, a8, a14, a16, a19))

print("S2 verifies c2 == c7 == c10 == 0, |S2|=", len(S2))

S3 = []
for s in S2:
    a1, a3, a4, a5, a6, a8, a14, a16, a19 = s
    for a7 in range(1, 26):
        for a11 in range(1, 26):
            for a15 in range(1, 26):
                # verifies c2 == c6 == c7 == 0
                a0 = -12 - (a4 - a7 * a11 + a15) # needed if c6 is true
                if 1 <= a0 <= 25 and len(set([a0, a1, a3, a4, a5, a6, a7, a8, a11, a15, a14, a16, a19])) == len([a0, a1, a3, a4, a5, a6, a7, a8, a11, a15, a14, a16, a19]):# each one is different
                    print("a0=", a0, "a1=", a1, "a3=", a3, "a4=", a4, "a5=", a5, "a6=", a6, "a7=", a7, "a8=", a8, "a11=", a11, "a14=", a14, "a15=", a15, "a16=", a16, "a19=", a19)
                    S3.append((a0, a1, a3, a4, a5, a6, a7, a8, a11, a15, a14, a16, a19))

print("S3 verifies c2 == c6 == c7 == 0, |S3|=", len(S3))

check = 0
S4 = []
for s in S3:
    # (a[2] + 16 + a[9] - a[12] * a[17]) = 0
    a0, a1, a3, a4, a5, a6, a7, a8, a11, a15, a14, a16, a19 = s
    for a9 in range(1, 26):
        for a12 in range(1, 26):
            for a17 in range(1, 26):
                a2 = -16 - (a9 - a12 * a17)
                a3 = a0 + a1 + a2 - 30  # needed if c1 is true
                a10 = 8 - (a7 - a8 + a9) # needed if c3 is true
                a14_times_a19 = 202 - a3 # needed if c10 is true
                check += 1

                a13 = 22 - (a11 - a12 + a14)
                a18 = 10 - (-a6 - a10 - a13) 
                
                # verifies c1 == c2 == c3 == c4 == c6 == c7 == c8 == c9 == c10 == 0
                # needs to verify c5 == 0
                if (a15 + a16 - a17 - a18 + a19 == 40) and 1 <= a14 <= 25 and 1 <= a19 <= 25 and 1 <= a13 <= 25 and 1 <= a18 <= 25 and 1 <= a2 <= 25 and 1 <= a3 <= 25 and 1 <= a10 <= 25 and len(set([a0, a1, a2, a3, a4, a5, a6, a7, a8, a9, a10, a11, a12, a13, a14, a15, a16, a17, a18, a19])) == len([a0, a1, a2, a3, a4, a5, a6, a7, a8, a9, a10, a11, a12, a13, a14, a15, a16, a17, a18, a19]):
                    print("a0=", a0, "a1=", a1, "a2=", a2, "a3=", a3, "a4=", a4, "a5=", a5, "a6=", a6, "a7=", a7, "a8=", a8, "a9=", a9, "a10=", a10, "a11=", a11, "a12=", a12, "a13=", a13, "a14=", a14, "a15=", a15, "a16=", a16, "a17=", a17, "a18=", a18, "a19=", a19, "test=", test((a0, a1, a2, a3, a4, a5, a6, a7, a8, a9, a10, a11, a12, a13, a14, a15, a16, a17, a18, a19)))
                    S4.append((a0, a1, a2, a3, a4, a5, a6, a7, a8, a9, a10, a11, a12, a13, a14, a15, a16, a17, a18, a19))

print("S4 verifies c1 == c2 == c3 == c4 == c5 == c6 == c7 == c8 == c9 == c10 == 0, |S4|=", len(S4))

print(check)