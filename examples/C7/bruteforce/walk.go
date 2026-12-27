package bruteforce

// ShortestClosedWalk returns the length of a shortest closed walk that visits each vertex of the list T, in a connected
// graph with n vertices and costs that are not negative. It uses only the graph and not its metric closure: a state is
// the set of the vertices of T that the walk has seen and the vertex where it stands.
func ShortestClosedWalk(n int, edges []Edge, T []int) int {
	bit := make([]int, n)
	for i, v := range T {
		bit[v] = 1 << i
	}
	size := 1 << len(T)
	dist := make([]int, size*n)
	done := make([]bool, size*n)
	for i := range dist {
		dist[i] = None
	}
	start := T[0]
	dist[bit[start]*n+start] = 0
	for {
		s := -1 // the open state with the smallest distance
		for i, d := range dist {
			if !done[i] && d < None && (s < 0 || d < dist[s]) {
				s = i
			}
		}
		if s < 0 {
			return None
		}
		done[s] = true
		seen, v := s/n, s%n
		if seen == size-1 && v == start {
			return dist[s]
		}
		for _, e := range edges {
			u := -1
			if e.U == v {
				u = e.V
			} else if e.V == v {
				u = e.U
			}
			if u >= 0 {
				next := (seen|bit[u])*n + u
				dist[next] = min(dist[next], dist[s]+e.Cost)
			}
		}
	}
}

// HeldKarp returns the length of a shortest tour through the n >= 2 vertices of the matrix d.
func HeldKarp(d [][]int) int {
	n := len(d)
	full := 1 << (n - 1)
	c := make([][]int, full) // c[S][j]: the shortest path from 0 through S that ends at j
	for S := range c {
		c[S] = make([]int, n)
		for j := range c[S] {
			c[S][j] = None
		}
		for j := 1; j < n; j++ {
			if S>>(j-1)&1 == 0 {
				continue
			}
			rest := S &^ (1 << (j - 1))
			if rest == 0 {
				c[S][j] = d[0][j]
			}
			for i := 1; i < n; i++ {
				if rest>>(i-1)&1 == 1 {
					c[S][j] = min(c[S][j], c[rest][i]+d[i][j])
				}
			}
		}
	}
	best := None
	for j := 1; j < n; j++ {
		best = min(best, c[full-1][j]+d[j][0])
	}
	return best
}
