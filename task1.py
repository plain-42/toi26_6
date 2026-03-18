def average_num(list_num: list) -> floa | str:
    for ind, el in enumerate(list_num):
        if not isinstance(el, int | float):
            try:
                list_num[ind] = int(el)
            except:
                return "Bad request"
    return round(sum(list_num) / len(list_num), 2)

assert average_num([1, 1]) == 1
assert average_num([2.5, 3.5]) == 3
assert average_num([]) == "Bad request"
assert average_num([0]) == 0
assert average_num(["0.5" for _ in range(10)]) == 0.5
assert average_num(["str"]) == "Bad request"
assert average_num([float("inf")]) == float("inf")