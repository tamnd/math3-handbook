// Package euler finds Eulerian trails and circuits by Hierholzer's algorithm (D1 Chapter 10, alg:hierholzer). It
// works on multigraphs: the graph is a number n of vertices and a list of edges, and two edges may join the same
// two vertices. A graph of package graphs gives the list g.Edges().
package euler

// Trail returns an Eulerian trail of the multigraph as the list of its vertices, with one more vertex than there
// are edges. It is a circuit, with the same first and last vertex, when all degrees are even. It returns nil when no
// Eulerian trail exists: when more than two vertices have an odd degree, or when the edges do not all lie in one
// connected component.
func Trail(n int, edges [][2]int) []int {
	inc := make([][]int, n) // inc[v] lists the numbers of the edges at v
	for i, e := range edges {
		inc[e[0]] = append(inc[e[0]], i)
		inc[e[1]] = append(inc[e[1]], i)
	}
	start, odd := 0, 0
	for v := n - 1; v >= 0; v-- {
		if len(inc[v])%2 == 1 {
			start, odd = v, odd+1
		} else if len(inc[v]) > 0 && odd == 0 {
			start = v
		}
	}
	if odd > 2 || n == 0 {
		return nil
	}
	used := make([]bool, len(edges))
	next := make([]int, n) // inc[v][:next[v]] holds only used edges
	other := func(e, u int) int { return edges[e][0] + edges[e][1] - u }
	// region hierholzer
	stack := []int{start}
	var trail []int
	for len(stack) > 0 {
		u := stack[len(stack)-1]
		for next[u] < len(inc[u]) && used[inc[u][next[u]]] {
			next[u]++ // skip the edges at u that are used
		}
		if next[u] == len(inc[u]) { // no edge is left at u
			trail = append(trail, u)
			stack = stack[:len(stack)-1]
			continue
		}
		e := inc[u][next[u]]
		used[e] = true
		stack = append(stack, other(e, u)) // walk on along e
	}
	// endregion
	if len(trail) != len(edges)+1 {
		return nil // some edges lie in another component
	}
	return trail
}

// Circuit returns an Eulerian circuit, or nil when there is none.
func Circuit(n int, edges [][2]int) []int {
	t := Trail(n, edges)
	if t == nil || t[0] != t[len(t)-1] {
		return nil
	}
	return t
}
