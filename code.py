def max_friends(candies):
    list_candy_count = []
    for candy in set(candies):
        list_candy_count.append(candies.count(candy))
    

    mini = min(list_candy_count)
    while max(list_candy_count) % mini != 0:
        if max(list_candy_count) % mini == 0:
            break
        else:
            mini -= 1
    return mini

candies_input = input().split(',')
result = max_friends(candies_input)
print(result)
