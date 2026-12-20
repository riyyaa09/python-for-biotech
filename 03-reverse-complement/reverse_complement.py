dna =input("Enter the dna sequence:").upper()
pairs = {"A":"T","T":"A", "C" : "G", "G" : "C"}
complement = ""
for base in dna:
    complement = complement + pairs[base]
reverse_complement = complement [::-1]
print("original:", dna)
print("complement:",complement)
print("reverse complement:",reverse_complement)
if dna == reverse_complement:
    print("The sequence is palindromic")
else:
    print("The sequence is not palindromic")
