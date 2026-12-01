
# CPSC 335 Final Project Report

Export this file as a PDF named `Report_<Theme>_<LastName1>_<LastName2>.pdf` and submit it on Canvas.

## 1. Team and project
- Project option: ShipSmart
- Student A : **Caleb McMullin**
- Student B : **Emily Velasco**
- Student C : **Bryan Zavala**
- Why we chose this project: We chose it since it brings an interesting real world problem that aligns good with the team's skills and interests.

## 2. Links
- Live app (Streamlit Community Cloud): https://shipsmart-f4cywdpne3gmw8fycyhzsk.streamlit.app
- GitHub repository: https://github.com/calebmcmullin/ShipSmart

## 3. Self-check result
![img.png](docs/images/img.png)

## 4. Big-O table
| Part | Function | Time complexity | One sentence: why |
|---|---|---|---|
| 1 | build_index | O(n) | We go through each record once using a hash table. |
| 2 | merge_sort | O(n log n) | We split the list in half recursively and merge the results. |
| 2 | lower_bound | O(log n) | Each iteration cuts the search space in half. |
| 3 | MinHeap.push / pop | O(log n) | Elements move up or down the binary heap. |
| 4 | greedy_select | O(n log n) | We sort the items before selecting them. |
| 5 | dp_select | O(nC) | We check every item against every possible capacity. |
| 6 | bfs_reachable | O(V + E) | We visit each reachable vertex and examine its edges. |
| 6 | dijkstra | O((V + E) log V) | We use a min-heap to find the shortest paths. |
| 6 | mst_kruskal | O(E log E) | Most of the work comes from sorting the edges. |
| 7 | kmp_search | O(n + m) | We build a failure table and scan the text once. |
| 8 | tour_brute_force | O(n * n!) | We calculate the cost of every possible route. |
| 8 | tour_heuristic | O(kn^3) | We repeatedly check segment reversals to improve the route. |

C is capacity, V is vertices, E is edges, m is pattern length, and k is the number of improvement passes.

## 5. Doubling test (Speed report tab)
### merge_sort
![Merge sort doubling test](docs/images/merge_sort.png)

- What ratio do you see when n doubles?
  - The ratio stays between 2.11 and 2.20, averaging around 2.16.
- Does it match your Big-O? If not, why might that be?
  - Yes, this matches O(n log n) because the runtime increases slightly more than double as the input size doubles.

### dp_select
![DP doubling test](docs/images/dp_select.png)

- What ratio do you see when n doubles?
  - The ratio stays between 1.95 and 2.17, averaging around 2.07.
- Does it match your Big-O? If not, why might that be?
  - Yes, this matches O(nC) because we are doubling the capacity while keeping the number of items the same, resulting in linear growth.

## 6. Greedy vs dynamic programming
- Van capacity: 75 kg
- Candidates: 19
- Greedy delivery value: 327
- DP delivery value: 352
- Difference: 25

Greedy chooses packages based on the best value per kilogram without considering other combinations. DP was able to find a better combination of packages within the same weight limit, resulting in 25 more delivery value.


## 7. The NP-hard part
- Up to how many stops does brute force finish in under 5 seconds on your laptop?
  - 9 stops in 0.442 seconds, which is the maximum supported by our app.
- In one example, how far was the heuristic from the exact answer?
  - With 7 stops, both the heuristic and brute force returned a route of 94 minutes. The difference was 0 minutes.
- In 2-3 sentences: why can't we use brute force for 50 stops?

Brute force would have to check 50! possible routes, which would take an unrealistic amount of time. A heuristic gives us a good route much faster without having to check every possible combination.

## 8. Limitations
- Our app uses simulated data and does not account for real world traffic or changing road conditions.
- Our heuristic does not guarantee the shortest possible delivery route.

## 9. Contributions
**Caleb McMullin:** I built and managed the git repo and worked on implementing the sorting and searching algorithms. I also helped debug and test the application.

**Emily Velasco:** I implemented greedy and dynamic programming algorithms.  I tested and debugged parts of the application as well.
