# ini permulaan
# print("Hello USH")
# a = 1
# print(a)
# Tipe data
# Integer
# a = 1
# print(a)
# print(type(a))
# # float
# b = 3.14
# print(b)
# print(type(b))
# # String
# c  = "Hello USH"
# print(c)
# print(type(c))
# # Boolean
# d= True
# print(d)    
# print(type(d))
# # List
# e=[1,2,3,4,5]
# print(e)
# print(type(e))
# # Tuple
# f=(1,2,3,4,5)
# print(f)
# print(type(f))
# # set
# g={1,2,3,4,5}
# print(g)
# print(type(g))
# # Dictionary
# h={"nama":"John","umur":30,"kota":"New York"}
# print(h)
# print(type(h))

# Variabel dan Operator dasar = nama yang digunakan untuk menyimpan data
# nilai = 1 + 2
# nilaiA = 2 - 3
# nilai_B = 3 * 4
# nilaiAKU = 4 / 5
# nilai_AKU = 5 // 2
# nilaiaku = 6 % 2
# nilai_akuu = 7 ** 2
# nilai_aku = "nilai aku"
# # Operator Relasional
# a = 5 == 5
# print(a)
# b = 5 != 3
# print(b)
# c = 5 >= 5 
# print(c)
# d = 5 > 5
# print(d)
# Operator Logika
# x = 2
# x = int(input("Masukkan nilai x anda: "))
# print(x >= 0 and x < 10) 

# x = int(input("Masukkan nilai x anda: "))
# y = int(input("Masukkan nilai y anda: "))
# # print("Hasil dari x+y= ", x+y)
# luas_persegi = x * y
# print("Luas persegi panjang dengan panjang ", x, " dan lebar ", y, " adalah ", luas_persegi)

# list
# data = [1, 2, 3, 4, 5] # ini adalah list dengan nama data yang berisi angka 1 sampai 5
# print(data[0]) #akses elemen pertama dari list data, yaitu angka 1
# # Operasi pada list
# data.append(6) #menambahkan elemen 6 ke dalam list data
# print(data) #menampilkan isi list data setelah penambahan elemen 6
# data.remove(3) #menghapus elemen 3 dari list data
# print(data) #menampilkan isi list data setelah penghapusan elemen 3
# # insert
# data.insert(2, 5) #menambahkan elemen 10 pada indeks ke-2
# print(data) #menampilkan isi list data setelah penambahan elemen 10
# # pop
# data.pop(1) #menghapus elemen pada indeks ke-1
# print(data) #menampilkan isi list data setelah penghapusan elemen pada indeks ke-1
# # len
# print(len(data)) #menampilkan jumlah elemen dalam list data
# data.append("Apel")
# print(data) #menampilkan isi list data setelah penambahan elemen "Apel"
# # akses elemen
# data[1] = "Jeruk" #mengubah elemen pada indeks
# print(data) #menampilkan isi list data setelah mengubah elemen pada indeks 1    

# # Percabangan
# berat = float(input("Masukkan berat badan anda: "))
# tinggi = float(input("Masukkan tinggi badan anda: "))
# bmi = berat / (tinggi * tinggi)
# print("BMI anda adalah: ", bmi)

# # kondisi
# if bmi < 18.5:
#     print("Anda termasuk kategori kurus")
#     # Operator Logika
# elif bmi >= 18.5 and bmi <= 22.9:
#     print("Anda termasuk kategori normal")
# elif bmi > 22.9 and bmi <= 24.9:
#     print("Anda termasuk kategori gemuk")
# elif bmi > 24.9 and bmi <= 29.9:
#     print("Anda termasuk kategori obesitas ringan")
# else:
#     print("Anda termasuk kategori obesitas berat")

# Perulangan
# Function
# Procedure
20
# Struktur Data

# Stack (LIFO):
# Operator dasar pada stack adalah:
# Push : menambahkan elemen ke atas stack
# Pop : menghapus elemen dari atas stack
# Peek : melihat elemen teratas stack tanpa menghapusnya
# isEmpty : mengecek apakah stack kosong
# stack = [] #membuat stack kosong, yang diwakili oleh sebuah list kosong

# # Push
# stack.append(10) #menambahkan elemen 10 ke atas stack (Hasil stack: [10])
# stack.append(20) #menambahkan elemen 20 ke atas stack (Hasil stack: [10, 20])
# stack.append(30) #menambahkan elemen 30 ke atas stack (Hasil stack: [10, 20, 30])
# print("Stack setelah push: ", stack) #menampilkan isi stack setelah operasi push

# # Pop : menghapus elemen dari atas stack
# top_element = stack.pop() #menghapus elemen teratas stack
# print("Elemen yang di-pop: ", top_element) #menampilkan elemen yang di-pop
# print("Stack setelah pop: ", stack) #menampilkan isi stack setelah operasi pop

# # Peek : melihat elemen teratas stack tanpa menghapusnya
# puncak = stack[-1] #mengakses elemen teratas stack tanpa menghapusnya
# print("Elemen teratas stack (peek): ", puncak) #menampilkan elemen teratas stack

# # isEmpty : mengecek apakah stack kosong
# if len(stack) == 0: #mengecek apakah stack kosong dengan memeriksa panjang stack
#     print("Stack kosong") #menampilkan pesan jika stack kosong
# else:
#     print("Stack tidak kosong") #menampilkan pesan jika stack tidak kosong

# Queue (FIFO): antrian loket
# Operator dasar pada queue adalah:
# Enqueue : menambahkan elemen ke belakang
# Dequeue : menghapus elemen dari depan
# Peek : melihat elemen terdepan tanpa menghapusnya
# isEmpty : mengecek apakah queue kosong
# front = [] #membuat queue kosong, yang diwakili oleh sebuah list kosong
# rear = [] #membuat queue kosong, yang diwakili oleh sebuah list kosong
# collections.deque() #membuat queue kosong menggunakan deque dari modul collections
from collections import deque

class Queue:
    # __init__ adalah metode konstruktor yang digunakan untuk menginisialisasi objek Queue
    def __init__(self):
        self.items = deque() #membuat atribut items yang merupakan sebuah deque kosong untuk menyimpan elemen-elemen dalam queue
    # isEmpty
    def isEmpty(self):
        return len(self.items) == 0 #mengembalikan True jika panjang items adalah 0, yang berarti queue kosong, dan False jika tidak kosong
    # Enqueue: menambahkan elemen ke belakang queue
    def enqueue(self, item):
        self.items.append(item) #menambahkan item ke belakang queue dengan menggunakan metode append dari deque
    # Dequeue: menghapus elemen dari depan queue
    def dequeue(self):
        # Validasi untuk memastikan queue tidak kosong sebelum melakukan operasi dequeue
        if self.isEmpty():
            return None #mengembalikan None jika queue kosong, karena tidak ada elemen yang dapat di-dequeue
        return self.items.popleft() #menghapus dan mengembalikan elemen dari depan queue dengan menggunakan metode popleft dari deque
    
# Cara Pakai
aku = Queue() #membuat objek aku dari kelas Queue
aku.enqueue("Apel"); aku.enqueue("Jeruk"); aku.enqueue("Mangga") #menambahkan elemen "Apel", "Jeruk", dan "Mangga" ke dalam queue aku
print("Queue setelah enqueue: ", aku.items) #menampilkan isi queue aku setelah operasi enqueue
print("Elemen yang di-dequeue: ", aku.dequeue()) #menghapus dan menampilkan elemen dari depan queue aku dengan operasi dequeue
print("Queue setelah dequeue: ", aku.items) #menampilkan isi queue aku setelah operasi dequeue
