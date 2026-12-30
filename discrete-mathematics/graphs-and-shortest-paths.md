# Graphs and shortest paths

Status: draft (not independently reviewed)

## Concepts

A graph has vertices and edges; edges may be directed or weighted. Shortest paths minimize total edge cost. Dijkstra's algorithm requires nonnegative edge weights.

## Worked example

With A→B cost 2, B→C cost 3, A→C cost 8, the least-cost path A→B→C costs 5.

## Limitations and assumptions

Negative edges require a different algorithm; a negative reachable cycle may make a shortest cost undefined.

## References

- https://openstax.org/student-hub
