
def interval_overlap(intervals):
    start,end = intervals[0]
    merged = []
    for i in range(1,len(intervals)):
        current_s,current_e = intervals[i]

        if current_s <= end :
            end = max(end,current_e)

        else :
            merged.append([start,end])
            start,end = current_s, current_e

    merged.append([start,end])
    return merged



n = int(input().strip())

intervals = []

for i in range(n):

    s,e = map(int, input().split(","))
    intervals.append([s,e])

result = interval_overlap(intervals)

for s,e in result:
    print(s,e)