dna=input("enter the dna sequence:").upper()
rna=dna.replace("T","U")
print("DNA:",dna)
print("RNA:",rna)
print("length:",len(dna))
if rna.startswith("AUG"):
    print("Starts with a star codon(AUG)")
else:
    print("Does not start with a start codon(AUG)")