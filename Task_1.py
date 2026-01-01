string = '1h 45m,360s,25m,30m 120s,2h 60s'
sum = 0

for s in (string.replace(',', ' ').split(' ')):
    if s[-1] == 'h':
        s = int(s[:-1]) * 60
        sum += s
    elif s[-1] == 'm':
        s = int(s[:-1])
        sum += s
    else:
        s = int(s[:-1]) // 60
        sum += s

print(sum)

    



