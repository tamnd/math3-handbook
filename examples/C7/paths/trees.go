package paths

import "sort"

// Tree is a spanning tree with a dual solution: the sets with their numbers, which are not positive except for the set
// of all vertices.
type Tree struct {
	Edges []int
	Sets  []Cut
}

// Kruskal returns a cheapest spanning tree of a connected graph and the dual solution of Section 3.5. Edges with equal
// costs are taken in their order in the list. Sets with the number 0 are in the list too.
func Kruskal(n int, edges []Edge) Tree {
	order := make([]int, len(edges))
	comp := make([][]int, n) // comp[v] is the component of v
	at := make([]int, n)     // at[v] is the index in t.Sets of the component of v, or −1 for a single vertex
	for i := range order {
		order[i] = i
	}
	for v := range n {
		comp[v], at[v] = []int{v}, -1
	}
	sort.SliceStable(order, func(i, j int) bool { return edges[order[i]].Cost < edges[order[j]].Cost })
	var t Tree
	// region dual
	for _, i := range order {
		e := edges[i]
		if &comp[e.U][0] == &comp[e.V][0] {
			continue // both ends are in the same component
		}
		for _, v := range []int{e.U, e.V} { // the two sets below the new one get their final numbers
			if at[v] >= 0 {
				t.Sets[at[v]].Times -= e.Cost
			}
		}
		set := append(append([]int{}, comp[e.U]...), comp[e.V]...)
		sort.Ints(set)
		for _, v := range set {
			comp[v], at[v] = set, len(t.Sets)
		}
		t.Edges, t.Sets = append(t.Edges, i), append(t.Sets, Cut{set, e.Cost})
	}
	// endregion
	return t
}

// Phase is a partition of the vertices that lasts for a time: the components of the edges with cost at most tau, for
// tau in an interval of the length Time.
type Phase struct {
	Parts [][]int
	Time  int
}

// Growth returns the phases with more than one component, for costs that are not negative.
func Growth(n int, edges []Edge) []Phase {
	var phases []Phase
	for tau := 0; ; {
		seen, next := make([]bool, n), None
		var parts [][]int
		for v := range n {
			if seen[v] {
				continue
			}
			part := []int{v}
			seen[v] = true
			for i := 0; i < len(part); i++ {
				for _, e := range edges {
					for _, p := range [][2]int{{e.U, e.V}, {e.V, e.U}} {
						if e.Cost <= tau && p[0] == part[i] && !seen[p[1]] {
							seen[p[1]], part = true, append(part, p[1])
						}
					}
				}
			}
			sort.Ints(part)
			parts = append(parts, part)
		}
		if len(parts) == 1 {
			return phases
		}
		for _, e := range edges {
			if e.Cost > tau {
				next = min(next, e.Cost)
			}
		}
		if next == None {
			return nil // the graph is not connected
		}
		phases = append(phases, Phase{parts, next - tau})
		tau = next
	}
}
