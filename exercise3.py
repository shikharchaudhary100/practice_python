#Write a program to read through a mail log,
#use file mbox-short.txt, build a histogram using 
# a dictionary to count the most number of mails 
#come from

name = input("Enter file:")
if len(name) < 1:
    name = "mbox-short.txt"
handle = open(name)
w=[]
counts=dict()
for line in handle:
    line=line.rstrip()
    if not line.startswith('From:'):
        continue
    words=(line.split())
    email=(words[1])
    counts[email]=counts.get(email, 0)+1

bigcount=None
bigword=None
for word,count in counts.items():
    if bigcount is None or count > bigcount:
        bigcount=count
        bigword=word
print(bigword,bigcount)