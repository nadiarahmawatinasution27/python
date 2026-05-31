import heapq  

# Membuat adjacency list dengan nama graph_antar_kota
# Setiap kota menjadi simpul, dan tetangganya dicantumkan beserta jaraknya
graph_antar_kota = {
    "Pekanbaru": [("Kampar", 60), ("Siak", 70), ("Dumai", 200)],
    "Kampar": [("Pekanbaru", 60), ("Kuantan Singingi", 90)],
    "Siak": [("Pekanbaru", 70), ("Bengkalis", 110)],
    "Kuantan Singingi": [("Kampar", 90)],
    "Bengkalis": [("Siak", 110), ("Dumai", 60)],
    "Dumai": [("Pekanbaru", 200), ("Bengkalis", 60)]
}

# Fungsi Dijkstra untuk mencari jarak terpendek dari kota awal ke semua kota
def dijkstra(graph_antar_kota, start):
    distances = {node: float('inf') for node in graph_antar_kota}
    distances[start] = 0  # Jarak ke kota awal sendiri = 0

    # Priority queue untuk memilih kota dengan jarak terpendek
    priority_queue = [(0, start)] 

    while priority_queue:
        jarak_sekarang, kota_sekarang = heapq.heappop(priority_queue)  # Ambil kota dengan jarak terkecil


        if jarak_sekarang > distances[kota_sekarang]:
            continue

        # Mengecek semua tetangga kota saat ini
        for tetangga, bobot in graph_antar_kota[kota_sekarang]:
            jarak_baru = jarak_sekarang + bobot  # Hitung jarak total ke tetangga

            # Jika jarak baru lebih kecil, update jarak dan masukkan ke priority queue
            if jarak_baru < distances[tetangga]:
                distances[tetangga] = jarak_baru
                heapq.heappush(priority_queue, (jarak_baru, tetangga))

    return distances 

# Menjalankan Dijkstra dari Pekanbaru
hasil = dijkstra(graph_antar_kota, "Pekanbaru")

# Menampilkan hasil jarak terpendek
for kota, jarak in hasil.items():
    print(f"Jarak terpendek dari Pekanbaru ke {kota} adalah {jarak} km")
