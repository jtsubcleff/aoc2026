import math


def find_password(seed, start, length):
    print(seed, start, length)
    # base case: helps us avoid weird boundary bugs
    if start < 20000:
        n = 1
        password = seed
        while len(password) < start+length:
            substring = password[n-1:2*n-1]
            password += substring[::-1]
            n+=1
        return password[start-1:start+length-1]

    required_password_length = start + length - 1
    # password_length = len(seed) + n*(n+1)/2
    # so we need to find n such that len(seed) + n*(n+1)/2 > required_password_length
    # n^2 + n + 2(len(seed) - required_password_length) > 0

    x = (-1 + math.isqrt(1 - 8*(len(seed) - required_password_length))) // 2
    n_before = int(x)
    n_after = n_before + 1
    len_before = len(seed) + n_before*(n_before+1)//2
    len_after = len(seed) + n_after*(n_after+1)//2
    #print(len(seed) + n_after*(n_after+1)/2 - len_before, n_after)

    #password before has indices 0...len_before-1
    if start > len_before: # this means the actual password segment is fully in the flipped piece (of length n_after) generated on turn n_after
        # the distance of the desired end position from the end of the string is
        # the same as the distance from n_after to the start of the substring we care about

        epos = start + length - 1
        dist_from_end = len_after - epos
        return find_password(seed, int(n_after + dist_from_end), length)[::-1]


file = open("day8in.txt", "r")
a = file.readline().strip().split()
seed = a[1]
start = int(file.readline().strip().split()[2])
length = int(file.readline().strip().split()[2])

print(seed, start, length)

n = 1
password = seed
while len(password) < start+length:
    substring = password[n-1:2*n-1]
    password += substring[::-1]
    n+=1

print("Part 1:")
print(password[start-1:start+length-1])


"""
------------ Part 2 -------------
"""
print()
print("Part 2:")
print()
part2start = start + 100000000000000

print(find_password(seed,part2start,length))