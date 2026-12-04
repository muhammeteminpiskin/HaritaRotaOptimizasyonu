import googlemaps

LOCATIONS = [
    ("Isparta Merkez", "Isparta Merkez, Isparta, Türkiye"),
    ("Aliköy", "Aliköy, Isparta, Türkiye"),
    ("Bozanönü", "Bozanönü Köyü, Isparta, Türkiye"),
    ("Büyükgökçeli", "Büyükgökçeli Köyü, Isparta, Türkiye"),
    ("Büyükhacılar", "Büyükhacılar Köyü, Isparta, Türkiye"),
    ("Çukurköy", "Çukurköy, Isparta, Türkiye"),
    ("Darıderesi", "Darıderesi Köyü, Isparta, Türkiye"),
    ("Deregümü", "Deregümü Köyü, Isparta, Türkiye"),
    ("Direkli", "Direkli Köyü, Isparta, Türkiye"),
    ("Gelincik", "Gelincik Köyü, Isparta, Türkiye"),
    ("Kayı", "Kayı Köyü, Isparta, Türkiye"),
    ("Kışlaköy", "Kışlaköy, Isparta, Türkiye"),
    ("Küçükgökçeli", "Küçükgökçeli Köyü, Isparta, Türkiye"),
    ("Küçükhacılar", "Küçükhacılar Köyü, Isparta, Türkiye"),
    ("Yakaören", "Yakaören Köyü, Isparta, Türkiye"),
    ("Yazısöğüt", "Yazısöğüt Köyü, Isparta, Türkiye"),
]


def fetch_coordinates(api_key):
    gmaps = googlemaps.Client(key=api_key)
    results = []
    for name, query in LOCATIONS:
        geocode_result = gmaps.geocode(query)
        if not geocode_result:
            raise ValueError(f"Koordinat bulunamadı: {query}")
        location = geocode_result[0]["geometry"]["location"]
        formatted_address = geocode_result[0].get("formatted_address", query)
        results.append(
            {
                "name": name,
                "address": formatted_address,
                "lat": float(location["lat"]),
                "lng": float(location["lng"]),
            }
        )
    return results
