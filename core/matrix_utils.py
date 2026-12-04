import googlemaps
import numpy as np
from core.haversine import haversine_distance


def build_distance_matrix(api_key, locations, batch_size=5):
    gmaps = googlemaps.Client(key=api_key)
    coords = [(loc["lat"], loc["lng"]) for loc in locations]
    n = len(coords)
    matrix = np.zeros((n, n), dtype=float)

    for start in range(0, n, batch_size):
        end = min(start + batch_size, n)
        origins = coords[start:end]
        response = gmaps.distance_matrix(
            origins=origins,
            destinations=coords,
            mode="driving",
            units="metric",
        )
        rows = response.get("rows", [])
        for row_offset, row in enumerate(rows):
            i = start + row_offset
            elements = row.get("elements", [])
            for j, element in enumerate(elements):
                if i == j:
                    matrix[i, j] = 0.0
                elif element.get("status") == "OK":
                    matrix[i, j] = element["distance"]["value"] / 1000.0
                else:
                    matrix[i, j] = haversine_distance(coords[i], coords[j])

    return matrix
