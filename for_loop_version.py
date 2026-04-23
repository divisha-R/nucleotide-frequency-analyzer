sequence = "AATGCCGTAAGCTA"

a_count = 0
c_count = 0
g_count = 0
t_count = 0

for base in sequence :
    if base == "A":
        a_count +=1 
    if base == "C":
        c_count +=1 
    if base == "G":
        g_count +=1 
    if base == "T":
        t_count +=1 

total = len(sequence ) 


print(f"Sequence: {sequence}")
print(f"Length  : {total}")
print(f"A: {a_count} ({round(a_count/total*100)}%)")
print(f"T: {t_count} ({round(t_count/total*100)}%)")
print(f"G: {g_count} ({round(g_count/total*100)}%)")
print(f"C: {c_count} ({round(c_count/total*100)}%)")