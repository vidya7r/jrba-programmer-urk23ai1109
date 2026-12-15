# Algorithm Complexity

## Notation

- n = Number of input elements
- k = Number of heaviest parcels requested
- m = Minimum of k and n, when k > 0
- d = Number of distinct repeated IDs
- V = Number of towns (vertices)
- E = Number of roads (edges)

## Complexity table

| Function | Time | Extra space | Reason |
| --- | --- | --- | --- |
| `binary_search` | O(log n) | O(1) | Each comparison removes half of the remaining search range. Only a few variables are used to track the positions, so no additional list is needed. |
| `merge_sort` | O(n log n) | O(n) | The size of the sorted groups doubles after each pass. All elements are processed during every pass, and extra memory is used to store the merged elements. |
| `find_duplicates` | O(n) expected for VPS IDs | O(n) | Two sets are used to keep track of visited and repeated IDs. Since VPS IDs have only four digits to sort, the number of sorting passes remains constant. |
| `top_k_heaviest` | O(n log(m + 1)) for k > 0 | O(m) | The heap stores only the required number of heaviest parcels. Each parcel is checked and the heap is updated when necessary. If k reaches n, all parcels are sorted. |
| `shortest_route` | O((V + E) log(V + 1)) | O(V + E) | Dijkstra's algorithm checks neighbouring towns and uses a heap to find the shortest route. Extra memory is needed to store distances, previous towns and both current and older heap entries. |

## Edge cases

- For IDs that do not follow the VPS format, merge sort is used to arrange the distinct repeated IDs. The expected time complexity becomes O(n + d log(d + 1)) for bounded-length IDs.
- When k is zero or negative, the function returns immediately using O(1) time and space. When k is 1, it takes O(n) time. When k is greater than or equal to n, all parcels are sorted.
- The shortest-route complexity is based on a simple graph stored using an adjacency dictionary. The heap may contain more than one entry for the same town when shorter routes are discovered.
