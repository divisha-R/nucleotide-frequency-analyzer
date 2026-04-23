dnaseq =  "AATGCCGTAAGCTA"

i = 0 
a_count = 0
c_count = 0
g_count = 0
t_count = 0

while i < len(dnaseq):
    base = dnaseq[i]

    if base == "A":
        a_count +=1 
    elif base == "C":
        c_count +=1 
    elif base == "G":
        g_count +=1 
    elif base == "T":
        t_count +=1 
    
    i += 1 
    
total = len(dnaseq)

print(f" sequence : {dnaseq}")
print(f"A: {a_count} ({round (a_count/total*100)}%)")
print(f"C: {c_count} ({round (c_count/total*100)}%)")
print(f"G: {g_count} ({round (g_count/total*100)}%)")
print(f"T: {t_count} ({round (t_count/total*100)}%)")