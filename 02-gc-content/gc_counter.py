dna = input("Enter the DNA sequence :").upper()
g = dna.count("G")
c = dna.count("C")
gc_percentage=(g+c)/len(dna)*100
print("length:",len(dna))
print("gc percentage:", round(gc_percentage,2),"%")
if gc_percentage >50:
    print("GC RICH DNA")
elif gc_percentage <50:
    print("AT RICH DNA")
else:
    print("balanced DNA")
