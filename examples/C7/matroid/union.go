package matroid

import "slices"

// Copies is the matroid on k copies of the elements 0, ..., n-1 in which the copy number i of the elements belongs to
// the matroid M[i]. The element e of the copy i has the number i*n + e.
type Copies struct{ M []Matroid }

// Size returns k*n.
func (c Copies) Size() int { return len(c.M) * c.M[0].Size() }

// Independent asks each matroid for its part.
func (c Copies) Independent(S []int) bool {
	part := make([][]int, len(c.M))
	n := c.M[0].Size()
	for _, e := range S {
		part[e/n] = append(part[e/n], e%n)
	}
	for i, m := range c.M {
		if len(part[i]) > 0 && !m.Independent(part[i]) {
			return false
		}
	}
	return true
}

// Union returns disjoint sets I[i], independent in m[i], with the largest union, and a set T with
// |E \ T| + r_1(T) + ... + r_k(T) equal to the number of elements of the union.
func Union(m []Matroid) (I [][]int, T []int) {
	// region union
	n := m[0].Size()
	class := make([]int, len(m)*n) // all copies of an element have the same class
	for e := range class {
		class[e] = e % n
	}
	common, S, _ := Intersect(Copies{m}, Colors(class))
	I = make([][]int, len(m))
	for _, e := range common {
		I[e/n] = append(I[e/n], e%n)
	}
	for e := range n { // T has the elements with all copies in S
		all := true
		for i := range m {
			all = all && slices.Contains(S, i*n+e)
		}
		if all {
			T = append(T, e)
		}
	}
	// endregion union
	return I, T
}

// Trees returns k spanning trees without a common edge, or a partition of the vertices with fewer than k*(p-1) edges
// between its p classes.
func Trees(g Graphic, k int) (trees [][]int, classes [][]int) {
	I, T := Union(slices.Repeat([]Matroid{g}, k))
	size := 0
	for _, F := range I {
		size += len(F)
	}
	if size == k*(g.N-1) {
		return I, nil
	}
	return nil, g.Parts(T)
}

// Between returns the number of edges between different classes.
func Between(g Graphic, classes [][]int) (count int) {
	at := make([]int, g.N)
	for i, c := range classes {
		for _, v := range c {
			at[v] = i
		}
	}
	for _, e := range g.Edges {
		if at[e.U] != at[e.V] {
			count++
		}
	}
	return count
}

// Forests returns the smallest number of forests that contain all edges of a graph without loops.
func Forests(g Graphic) (forests [][]int) {
	for k, covered := 1, 0; covered < len(g.Edges); k++ {
		forests, _ = Union(slices.Repeat([]Matroid{g}, k))
		covered = 0
		for _, F := range forests {
			covered += len(F)
		}
	}
	return forests
}

// Densest returns the largest quotient |E[U]| / (|U| - 1), rounded up, over the sets U with at least two vertices, and
// a smallest set U that has it, by a complete search.
func Densest(g Graphic) (best int, U []int) {
	for mask := range 1 << g.N {
		var W []int
		for v := range g.N {
			if mask>>v&1 == 1 {
				W = append(W, v)
			}
		}
		if len(W) < 2 {
			continue
		}
		inside := 0
		for _, e := range g.Edges {
			if mask>>e.U&1 == 1 && mask>>e.V&1 == 1 {
				inside++
			}
		}
		q := (inside + len(W) - 2) / (len(W) - 1)
		if q > best || q == best && len(W) < len(U) {
			best, U = q, W
		}
	}
	return best, U
}
