#input
try:
    suhu = float(input("Inputkan Besaran Suhu :"))
except ValueError as e :
    print("error :" , e)
    exit ()
suhu = float (input("input besaran suhu :"))
format_suhu = input("format suhu (c/f/k) :")
konvers_suhu = input("konversi suhu (c/f/k) :")
hasil = ""

#proses

def konversSuhu(x,  y, z):
    global hasil
    #cek kondisi untuk c ke f
    if y == 'c' and z == 'f':
        f = (9/5) * x + 32
        hasil = f'{f}{z.upper()}'
    #cek kondisi untuk c ke k
    if y == 'c' and z == 'k' :
        k == x + 273.15
        hasil = f'{k}{z.upper()}'
    if y == 'f' and z == 'c':
        c =(x - 32) * (5/9)
        hasil = f'{c}{z.upper()}'
    if y == 'f' and z == 'k':
        k = (5/9) * x + 459.65
        hasil = f'{k}{z.upper()}'
    if y == 'k' and z == 'c':
        k == x - 273.15
        hasil = f'{c}{z.upper()}'
    if y == 'k' and z == 'f' :
        f = (x -273.15) * (9/5) + 32
        hasil = f'{f}{z.upper()}'
    else :
        hasil = "konversi nilai tidak valid"
if(format_suhu == konvers_suhu):
    hasil = f'{suhu}{format_suhu}'
else :
    konversSuhu(suhu, format_suhu, konvers_suhu)
#output
print(hasil)