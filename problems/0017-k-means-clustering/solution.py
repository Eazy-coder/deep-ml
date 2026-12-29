def k_means_clustering(points: list[tuple[float, ...]], k: int, initial_centroids: list[tuple[float, ...]], max_iterations: int) -> list[tuple[float, ...]]:
    # Your code here
    centroids = list(initial_centroids)

    for _ in range(max_iterations):

        groups = {i: [] for i in range(k)}

        # Assignment step
        for point in points:
            min_dist = float('inf')
            closest_centroid = 0

            for j, centroid in enumerate(centroids):
                dist = sum(
                    (a - b)**2
                    for a, b in zip(point, centroid)
                )

                if dist < min_dist:
                    min_dist = dist
                    closest_centroid = j

            groups[closest_centroid].append(point)

            #update

            new_centroids = []

            for j in range(k):
                if len(groups[j]) > 0:
                    new_centroid = tuple(
                        sum(p[d] for p in groups[j]) / len(groups[j])
                        for d in range(len(points[0]))
                    )
                    new_centroids.append(new_centroid)
                
                else:
                    new_centroids.append(centroids[j])
            

                if new_centroids == centroids:
                     break 
                
                
             
            
               
    return new_centroids