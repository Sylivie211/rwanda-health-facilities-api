from dateutil.parser import parse

date1 = parse("March 30, 2026")
date2 = parse("30/03/26")
date3 = parse("2026-03-30T08:00:00")

print(date1)
print(date2)
print(date3)
