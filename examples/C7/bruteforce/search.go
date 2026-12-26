package bruteforce

import "iter"

// Family lists the feasible sets of an instance one after the other. The list that it yields is used again for the
// next set, so a caller that keeps a set makes a copy.
type Family = iter.Seq[[]int]

// Cost returns the sum of the costs of the elements of F.
func Cost(c []int, F []int) int {
	sum := 0
	for _, e := range F {
		sum += c[e]
	}
	return sum
}

// Best returns a feasible set of smallest cost, its cost, and false if the family is empty.
func Best(family Family, c []int) (best []int, value int, ok bool) {
	// region brute-force
	for F := range family {
		if cost := Cost(c, F); !ok || cost < value {
			best, value, ok = append([]int(nil), F...), cost, true
		}
	}
	// endregion brute-force
	return best, value, ok
}

// Subsets lists the subsets of {0, ..., m-1} that pass the test feasible, in 2^m steps.
func Subsets(m int, feasible func(F []int) bool) Family {
	return func(yield func([]int) bool) {
		F := make([]int, 0, m)
		for mask := range 1 << m {
			F = F[:0]
			for e := range m {
				if mask>>e&1 == 1 {
					F = append(F, e)
				}
			}
			if feasible(F) && !yield(F) {
				return
			}
		}
	}
}

// Networks lists the edge sets that connect all n vertices.
func Networks(n int, edges []Edge) Family {
	return Subsets(len(edges), func(F []int) bool { return components(n, edges, F) == 1 })
}

// Routes lists the edge sets of the paths from s to t.
func Routes(n int, edges []Edge, s, t int) Family {
	return Subsets(len(edges), func(F []int) bool {
		deg := degrees(n, edges, F)
		used := 1 // the vertex s
		for v, d := range deg {
			end := v == s || v == t
			if (end && d != 1) || (!end && d != 0 && d != 2) {
				return false
			}
			if d > 0 && v != s {
				used++
			}
		}
		// A path has one edge less than vertices, and one component among the used vertices.
		return len(F) == used-1 && components(n, edges, F) == n-used+1
	})
}

// Pairings lists the perfect matchings.
func Pairings(n int, edges []Edge) Family {
	at := make([][]int, n) // at[v]: the edges at v
	for i, e := range edges {
		at[e.U] = append(at[e.U], i)
		at[e.V] = append(at[e.V], i)
	}
	return func(yield func([]int) bool) {
		used := make([]bool, n)
		var F []int
		var extend func() bool
		extend = func() bool {
			v := 0
			for v < n && used[v] {
				v++
			}
			if v == n {
				return yield(F)
			}
			for _, i := range at[v] {
				u := edges[i].U + edges[i].V - v
				if used[u] {
					continue
				}
				used[u], used[v] = true, true
				F = append(F, i)
				ok := extend()
				F = F[:len(F)-1]
				used[u], used[v] = false, false
				if !ok {
					return false
				}
			}
			return true
		}
		extend()
	}
}

// Tours lists the tours of the complete graph on n >= 3 vertices, each one once. An edge ij with i < j has the number
// of Complete.
func Tours(n int) Family {
	number := func(i, j int) int {
		i, j = min(i, j), max(i, j)
		return i*(2*n-i-1)/2 + j - i - 1
	}
	return func(yield func([]int) bool) {
		order := make([]int, n) // the tour starts at the vertex 0
		for i := range order {
			order[i] = i
		}
		F := make([]int, n)
		var extend func(k int) bool
		extend = func(k int) bool {
			if k == n {
				if order[1] > order[n-1] { // the same tour in the other direction
					return true
				}
				for i := range n {
					F[i] = number(order[i], order[(i+1)%n])
				}
				return yield(F)
			}
			for i := k; i < n; i++ {
				order[k], order[i] = order[i], order[k]
				ok := extend(k + 1)
				order[k], order[i] = order[i], order[k]
				if !ok {
					return false
				}
			}
			return true
		}
		extend(1)
	}
}

// Splits lists for each split of the n vertices in two groups the edges between the groups. The vertex 0 stays in the
// first group, so there are 2^(n-1) splits, and one of them has an empty group.
func Splits(n int, edges []Edge) Family {
	return func(yield func([]int) bool) {
		var F []int
		for group := range 1 << (n - 1) {
			side := group << 1
			F = F[:0]
			for i, e := range edges {
				if side>>e.U&1 != side>>e.V&1 {
					F = append(F, i)
				}
			}
			if !yield(F) {
				return
			}
		}
	}
}

func degrees(n int, edges []Edge, F []int) []int {
	deg := make([]int, n)
	for _, i := range F {
		deg[edges[i].U]++
		deg[edges[i].V]++
	}
	return deg
}

// components returns the number of components of the graph with n vertices and the edges F.
func components(n int, edges []Edge, F []int) int {
	parent := make([]int, n)
	for v := range parent {
		parent[v] = v
	}
	find := func(v int) int {
		for parent[v] != v {
			v = parent[v]
		}
		return v
	}
	count := n
	for _, i := range F {
		if u, v := find(edges[i].U), find(edges[i].V); u != v {
			parent[u] = v
			count--
		}
	}
	return count
}

// Growth is a row of the table of Section 1.9 for n towns.
type Growth struct {
	Towns, Tours, Additions, Splits, HeldKarp int
}

// CountGrowth runs through all tours and all splits of n towns and counts them. Additions counts the additions of the
// tour search, n for each tour, and HeldKarp the additions of the dynamic program over the subsets.
func CountGrowth(n int) Growth {
	g := Growth{Towns: n}
	for F := range Tours(n) {
		g.Tours++
		g.Additions += len(F)
	}
	for range Splits(n, nil) {
		g.Splits++
	}
	// A state (S, j) with |S| = s >= 2 takes a minimum over s-1 cities, with one addition for each.
	for S := range 1 << (n - 1) {
		s := 0
		for r := S; r > 0; r &= r - 1 {
			s++
		}
		g.HeldKarp += s * max(s-1, 0)
	}
	g.HeldKarp += n - 1 // the way back
	return g
}
