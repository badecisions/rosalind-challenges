# Strings and Lists - Python Village

# Given: A string s of length at most 200 letters and four integers a, b, c and d. 
# Return: The slice of this string from indices a through b and c through d (with space in between), inclusively.
# In other words, we should include elements s[b] and s[d] in our slice.

# the phrase
phrase = "4OsmodermaMuHVRQxgGGpmDfoEvEgIMHWclfOayrFSoyNqNqe64YmmE2dNefRW2WgUPR1pVcqKDIMX21o29Z8n93hpvNCGxsmrByiNjilh85MXNZoDixLeWSJjfLsJsryodoratusY8dYJCQS12ZhUwQnFTYKA6eV0dWea3ZcYWi1iH."

# the four indices
a = 1
b = 9
c = 129
d = 136

# printing the manipulated phrase
print(f'{phrase[a:b+1]} {phrase[c:d+1]}')
