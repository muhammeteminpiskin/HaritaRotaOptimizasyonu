import numpy as np


class AntColonyOptimization:
    def __init__(
        self,
        distance_matrix,
        num_ants=20,
        num_iterations=100,
        alpha=1.0,
        beta=2.0,
        evaporation_rate=0.5,
        q=100.0,
        start_index=0,
    ):
        self.distance_matrix = np.array(distance_matrix, dtype=float)
        self.num_cities = self.distance_matrix.shape[0]
        self.num_ants = num_ants
        self.num_iterations = num_iterations
        self.alpha = alpha
        self.beta = beta
        self.evaporation_rate = evaporation_rate
        self.q = q
        self.start_index = start_index
        self.pheromone = np.ones((self.num_cities, self.num_cities), dtype=float)
        self.heuristic = np.zeros((self.num_cities, self.num_cities), dtype=float)
        non_zero = self.distance_matrix > 0
        self.heuristic[non_zero] = 1.0 / self.distance_matrix[non_zero]

    def _select_next_city(self, current_city, unvisited):
        tau = self.pheromone[current_city, unvisited] ** self.alpha
        eta = self.heuristic[current_city, unvisited] ** self.beta
        weights = tau * eta
        total = weights.sum()
        if total <= 0 or np.isnan(total):
            probabilities = np.ones(len(unvisited), dtype=float) / len(unvisited)
        else:
            probabilities = weights / total
        return int(np.random.choice(unvisited, p=probabilities))

    def _construct_path(self):
        path = [self.start_index]
        unvisited = [i for i in range(self.num_cities) if i != self.start_index]
        current_city = self.start_index
        while unvisited:
            next_city = self._select_next_city(current_city, unvisited)
            path.append(next_city)
            unvisited.remove(next_city)
            current_city = next_city
        path.append(self.start_index)
        return path

    def _calculate_path_distance(self, path):
        total = 0.0
        for i in range(len(path) - 1):
            total += self.distance_matrix[path[i], path[i + 1]]
        return float(total)

    def _update_pheromones(self, all_paths, all_distances):
        self.pheromone *= 1.0 - self.evaporation_rate
        for path, distance in zip(all_paths, all_distances):
            if distance <= 0:
                continue
            deposit = self.q / distance
            for i in range(len(path) - 1):
                self.pheromone[path[i], path[i + 1]] += deposit

    def run(self):
        best_path = None
        best_distance = float("inf")
        history = []

        for _ in range(self.num_iterations):
            all_paths = []
            all_distances = []
            for _ in range(self.num_ants):
                path = self._construct_path()
                distance = self._calculate_path_distance(path)
                all_paths.append(path)
                all_distances.append(distance)
                if distance < best_distance:
                    best_distance = distance
                    best_path = path
            self._update_pheromones(all_paths, all_distances)
            history.append(best_distance)

        return best_path, best_distance, history
