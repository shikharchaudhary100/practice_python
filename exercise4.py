#counts the distribution of the hour of the day 
# for each of the messages, use file mbox-short.txt

name = input("Enter file:")
if len(name) < 1:
    name = "mbox-short.txt"
handle = open(name)
counts=dict()
for line in handle:
    line=line.rstrip()
    if not line.startswith('From '):
        continue
    wrds=line.split()
    date=wrds[5]
    #print(date)
    dt=date.split(":")
    #print(hr)
    hrs=dt[0]
    #print(hr)
    counts[hrs]=counts.get(hrs, 0)+1
lst=counts.items()
lst=sorted(lst)
for key,val in lst:
    print(key,val)