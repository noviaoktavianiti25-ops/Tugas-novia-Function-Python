# Function untuk membalik setiap kata dalam kalimat
def reverse_per_kata(kalimat):
    kata_list = kalimat.split()
    hasil = []

    for kata in kata_list:
        hasil.append(kata[::-1])

    return " ".join(hasil)


# Function untuk mengurutkan kata berdasarkan indeks list
def urutkan_kalimat(kalimat, urutan):
    kata_list = kalimat.split()
    hasil = []

    for i in urutan:
        hasil.append(kata_list[i - 1])

    return " ".join(hasil)


# Function untuk mengganti huruf vokal
def ganti_vokal(kalimat, opsi):

    if opsi == 1:
        hasil = ""

        for huruf in kalimat:
            if huruf == "a":
                hasil += "4"
            elif huruf == "i":
                hasil += "1"
            elif huruf == "u":
                hasil += "|_|"
            elif huruf == "e":
                hasil += "3"
            elif huruf == "o":
                hasil += "0"
            else:
                hasil += huruf

        return hasil

    elif opsi == 2:
        hasil = ""

        for huruf in kalimat:
            if huruf == "A":
                hasil += "4"
            elif huruf == "I":
                hasil += "1"
            elif huruf == "U":
                hasil += "|_|"
            elif huruf == "E":
                hasil += "3"
            elif huruf == "O":
                hasil += "0"
            else:
                hasil += huruf

        return hasil


# Uji program
print(reverse_per_kata("AKU CINTA KAMU"))

print(
    urutkan_kalimat(
        "HARI INI SEDANG BELAJAR PYTHON",
        [5, 1, 4, 3, 2]
    )
)

print(ganti_vokal("Aku Cinta Kamu", 1))
print(ganti_vokal("Aku Cinta Kamu", 2))