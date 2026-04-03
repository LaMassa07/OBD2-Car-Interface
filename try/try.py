hex_value = "BE1FA813"
# Converti da hex a int
num = int(hex_value, 16)
# Converti da int a binario (stringa) senza il prefisso '0b'
bin_value = bin(num)[2:]

# Aggiungi zeri iniziali se vuoi sempre gruppi di 4 bit per cifra esadecimale
bin_value = bin_value.zfill(len(hex_value)*4)

print(bin_value)
print(type(bin_value))