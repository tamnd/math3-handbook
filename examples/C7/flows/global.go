package flows

import "math/rand/v2"

// Phase is one phase of the algorithm of Stoer and Wagner: the order in which the vertices came, and the capacity of
// the cut around the last one. A vertex that was made by merging has the number of one of its parts.
type Phase struct {
	Order []int
	Value int
}

// StoerWagner returns the capacity of a smallest cut of a graph with n ≥ 2 vertices, one side of such a cut, and the
// phases.
func StoerWagner(n int, edges []Edge) (int, []bool, []Phase) {
	weight := make([][]int, n) // weight[v][w] is the sum of the capacities between v and w
	part := make([][]int, n)   // part[v] has the vertices that were merged into v
	for v := range n {
		weight[v], part[v] = make([]int, n), []int{v}
	}
	for _, e := range edges {
		if e.U != e.V {
			weight[e.U][e.V] += e.Cap
			weight[e.V][e.U] += e.Cap
		}
	}
	best, side := Infinite, []bool(nil)
	var phases []Phase
	alive := make([]int, n)
	for v := range alive {
		alive[v] = v
	}
	for len(alive) > 1 {
		// region stoer-wagner
		order := []int{alive[0]}
		sum := make([]int, n) // sum[v] is the capacity between v and the vertices of the order
		inOrder := make([]bool, n)
		inOrder[alive[0]] = true
		for len(order) < len(alive) {
			last, u := order[len(order)-1], -1
			for _, v := range alive {
				if !inOrder[v] {
					sum[v] += weight[last][v]
					if u < 0 || sum[v] > sum[u] {
						u = v
					}
				}
			}
			order, inOrder[u] = append(order, u), true
		}
		s, t := order[len(order)-2], order[len(order)-1]
		if sum[t] < best { // the cut around t is a smallest cut between s and t
			best, side = sum[t], set(n, part[t]...)
		}
		// endregion
		phases = append(phases, Phase{order, sum[t]})
		part[s] = append(part[s], part[t]...)
		for _, v := range alive {
			if v != s && v != t {
				weight[s][v] += weight[t][v]
				weight[v][s] += weight[v][t]
			}
		}
		rest := alive[:0]
		for _, v := range alive {
			if v != t {
				rest = append(rest, v)
			}
		}
		alive = rest
	}
	return best, side, phases
}

// Contract contracts random edges of a connected graph until k vertices are left. An edge is chosen with a probability
// in proportion to its capacity. It returns the class of each vertex and the chosen edges.
func Contract(n, k int, edges []Edge, rng *rand.Rand) (class []int, chosen []Edge) {
	class = make([]int, n)
	for v := range class {
		class[v] = v
	}
	// region contract
	left := n
	for left > k {
		total := 0
		for _, e := range edges {
			if class[e.U] != class[e.V] {
				total += e.Cap
			}
		}
		x := rng.IntN(total)
		for _, e := range edges {
			if a, b := class[e.U], class[e.V]; a != b {
				if x -= e.Cap; x < 0 { // the edge e is chosen: merge its ends
					for v := range class {
						if class[v] == b {
							class[v] = a
						}
					}
					chosen = append(chosen, e)
					left--
					break
				}
			}
		}
	}
	// endregion
	return class, chosen
}
