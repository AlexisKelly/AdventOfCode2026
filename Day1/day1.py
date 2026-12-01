from collections import Counter

def getValues(ids_sorted):
    id = list(ids_sorted.keys())
    first = int(id[0])
    second = int(id[1])
    third = int(id[2])
    Total = first * second * third

    print(f"id1 = {id[0]}")
    print(f"id2 = {id[1]}")
    print(f"id3 = {id[2]}")
    print(f"Total = {Total}")


day1_Input = open("input.txt", "r")

ids = dict(Counter(day1_Input.read().split()))

# sorting values in descending order
ids_sorted = dict(sorted(ids.items(), key=lambda item: item[1], reverse=True))

getValues(ids_sorted)


# sorting values in ascending order
ids_sorted = dict(sorted(ids.items(), key=lambda item: item[1], reverse=False))

getValues(ids_sorted)

