def word_break(s, dictionary):
    memo = {}
    word_set = set(dictionary)

    def dfs(sub):
        if sub in memo:
            return memo[sub]
        if not sub:
            return [""]
        result = []
        for i in range(1, len(sub) + 1):
            prefix = sub[:i]
            if prefix in word_set:
                for way in dfs(sub[i:]):
                    if way:
                        result.append(prefix + " " + way)
                    else:
                        result.append(prefix)
        memo[sub] = result
        return result

    return dfs(s)

D = ["nepal", "travel", "visit", "kathmandu"]
print(word_break("nepaltravel", D))       # ['nepal travel']
print(word_break("visitkathmandu", D))    # ['visit kathmandu']
print(word_break("everesthiking", D))     # []