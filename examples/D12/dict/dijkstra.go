package dict

// Edge is an edge to the vertex To with the weight W >= 0.
type Edge struct{ To, W int }

// Inf marks a vertex that cannot be reached.
const Inf = int(^uint(0) >> 1)

// Dijkstra returns the distances from s in the graph with the adjacency lists g,
// with Inf for the vertices that s does not reach. It keeps the tentative
// distances in a heap and lowers them with DecreaseKey.
func Dijkstra(g [][]Edge, s int) []int {
	d := make([]int, len(g))
	for v := range d {
		d[v] = Inf
	}
	q := NewHeap(len(g))
	d[s] = 0
	q.Insert(s, 0)
	for q.Len() > 0 {
		u, du, _ := q.ExtractMin()
		for _, e := range g[u] {
			if du+e.W < d[e.To] {
				if d[e.To] == Inf {
					q.Insert(e.To, du+e.W)
				} else {
					q.DecreaseKey(e.To, du+e.W)
				}
				d[e.To] = du + e.W
			}
		}
	}
	return d
}
