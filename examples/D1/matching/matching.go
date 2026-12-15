// Package matching finds a maximum matching of a bipartite graph by augmenting paths (D1 Chapter 12,
// alg:bipartite-matching), and a minimum vertex cover of the same size, as in Kőnig's theorem.
package matching

// Graph is a bipartite graph with the left vertices 0, ..., L-1 and the right vertices 0, ..., R-1.
// Adj[u] lists the right neighbours of the left vertex u.
type Graph struct {
	L, R int
	Adj  [][]int
}

// Max returns a maximum matching: MatchL[u] is the right partner of u or -1, and MatchR[v] is the left partner
// of v or -1. It also returns the size of the matching.
func Max(g Graph) (matchL, matchR []int, size int) {
	matchL = make([]int, g.L)
	matchR = make([]int, g.R)
	for i := range matchL {
		matchL[i] = -1
	}
	for i := range matchR {
		matchR[i] = -1
	}
	// region augment
	var seen []bool
	var try func(u int) bool
	try = func(u int) bool { // look for an augmenting path from the left vertex u
		for _, v := range g.Adj[u] {
			if seen[v] {
				continue
			}
			seen[v] = true
			if matchR[v] < 0 || try(matchR[v]) { // v is free, or its partner can move on
				matchL[u], matchR[v] = v, u
				return true
			}
		}
		return false
	}
	for u := 0; u < g.L; u++ {
		seen = make([]bool, g.R)
		if try(u) {
			size++
		}
	}
	// endregion
	return matchL, matchR, size
}

// Cover returns a minimum vertex cover from a maximum matching: the left vertices that the alternating paths from
// the free left vertices do not reach, and the right vertices that they reach.
func Cover(g Graph, matchL, matchR []int) (left, right []int) {
	// region cover
	reachL := make([]bool, g.L)
	reachR := make([]bool, g.R)
	var stack []int
	for u := 0; u < g.L; u++ {
		if matchL[u] < 0 {
			reachL[u] = true
			stack = append(stack, u)
		}
	}
	for len(stack) > 0 {
		u := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		for _, v := range g.Adj[u] {
			if !reachR[v] && matchL[u] != v { // leave the left side along an edge not in the matching
				reachR[v] = true
				if w := matchR[v]; w >= 0 && !reachL[w] { // come back along the matching
					reachL[w] = true
					stack = append(stack, w)
				}
			}
		}
	}
	for u := 0; u < g.L; u++ {
		if !reachL[u] {
			left = append(left, u)
		}
	}
	for v := 0; v < g.R; v++ {
		if reachR[v] {
			right = append(right, v)
		}
	}
	// endregion
	return left, right
}
