// Package shearer computes the examples of P5 Chapter 3 on the inequalities
// of Han and Shearer and their use for counting.
//
// It has the entropies of all subsets of a list of variables with their
// averages, the submodularity test for a function on subsets, counts of
// independent sets, homomorphisms, perfect matchings and Latin squares, the
// largest stack with given shadows, and a list of all bipartite graphs in
// which each vertex has the degree 3.
//
// A set of elements 0, ..., n-1 is a number whose bit i is 1 if i is in the
// set. All logarithms have the base 2.
package shearer

import (
	"fmt"
	"math"
	"math/bits"
	"slices"
)

// Entropy returns the entropy of the law with the weights w, which are not
// negative and have the total 1.
func Entropy(w []float64) float64 {
	h := 0.0
	for _, a := range w {
		if a > 0 {
			h -= a * math.Log2(a)
		}
	}
	return h
}

// SubsetEntropies returns H(X_S) for each set S of coordinates, when X is a
// uniform random element of the list words. All words have the same length.
func SubsetEntropies(words []string) []float64 {
	n := len(words[0])
	h := make([]float64, 1<<n)
	for s := range h {
		count := map[string]float64{}
		for _, w := range words {
			var part []byte
			for i := range n {
				if s>>i&1 == 1 {
					part = append(part, w[i])
				}
			}
			count[string(part)] += 1 / float64(len(words))
		}
		var law []float64
		for _, a := range count {
			law = append(law, a)
		}
		h[s] = Entropy(law)
	}
	return h
}

// region averages

// Averages returns h_1, ..., h_n: the mean of H(X_S) over the sets S with k
// elements, divided by k. The number h[s] is the entropy of the set s.
func Averages(h []float64) []float64 {
	n := bits.Len(uint(len(h))) - 1
	sum := make([]float64, n+1)
	sets := make([]float64, n+1)
	for s, value := range h {
		k := bits.OnesCount(uint(s))
		sum[k] += value
		sets[k]++
	}
	for k := 1; k <= n; k++ {
		sum[k] /= sets[k] * float64(k)
	}
	return sum[1:]
}

// endregion

// LowerAverages returns g_1, ..., g_n: the mean of H(X_S | all other
// variables) over the sets S with k elements, divided by k.
func LowerAverages(h []float64) []float64 {
	all := len(h) - 1
	g := make([]float64, len(h))
	for s := range g {
		g[s] = h[all] - h[all&^s]
	}
	return Averages(g)
}

// Submodular reports whether f(S) + f(T) >= f(S ∪ T) + f(S ∩ T) for all sets
// S and T, and whether f(S) <= f(T) if S is a subset of T.
func Submodular(f []float64) bool {
	const tol = 1e-12
	for s := range f {
		for t := range f {
			if f[s]+f[t] < f[s|t]+f[s&t]-tol {
				return false
			}
			if s&t == s && f[s] > f[t]+tol {
				return false
			}
		}
	}
	return true
}

// Elemental checks f(K+i) + f(K+j) >= f(K+i+j) + f(K) for all sets K and all
// i < j outside K. It returns the number of the cases and whether all hold.
func Elemental(f []float64) (cases int, ok bool) {
	n := bits.Len(uint(len(f))) - 1
	ok = true
	for k := range f {
		for i := range n {
			for j := i + 1; j < n; j++ {
				a, b := 1<<i, 1<<j
				if k&(a|b) != 0 {
					continue
				}
				cases++
				if f[k|a]+f[k|b] < f[k|a|b]+f[k]-1e-12 {
					ok = false
				}
			}
		}
	}
	return cases, ok
}

// ZhangYeung returns both sides of the inequality of Zhang and Yeung for a
// function f on the subsets of A, B, C, D, which are the bits 0 to 3.
func ZhangYeung(f []float64) (left, right float64) {
	const a, b, c, d = 1, 2, 4, 8
	info := func(x, y, z int) float64 { return f[x|z] + f[y|z] - f[x|y|z] - f[z] }
	left = 2 * info(c, d, 0)
	right = info(a, b, 0) + info(a, c|d, 0) + 3*info(c, d, a) + info(c, d, b)
	return left, right
}

// Graph returns the neighbourhoods of the vertices 0, ..., n-1.
func Graph(n int, edges [][2]int) []uint32 {
	near := make([]uint32, n)
	for _, e := range edges {
		near[e[0]] |= 1 << e[1]
		near[e[1]] |= 1 << e[0]
	}
	return near
}

// region independent

// IndependentSets counts the independent subsets of the set free, where
// near[v] is the neighbourhood of the vertex v. The empty set counts.
func IndependentSets(near []uint32, free uint32) int {
	if free == 0 {
		return 1
	}
	v := bits.TrailingZeros32(free)
	free &^= 1 << v
	return IndependentSets(near, free) + IndependentSets(near, free&^near[v])
}

// endregion

// Homomorphisms counts the maps from the vertices 0, ..., k-1 to the vertices
// of a graph that send each of the given edges to an edge.
func Homomorphisms(k int, edges [][2]int, near []uint32) int {
	image := make([]int, k)
	var place func(v int) int
	place = func(v int) int {
		if v == k {
			return 1
		}
		total := 0
		for w := range near {
			image[v] = w
			ok := true
			for _, e := range edges {
				if max(e[0], e[1]) == v && near[image[e[0]]]>>image[e[1]]&1 == 0 {
					ok = false
				}
			}
			if ok {
				total += place(v + 1)
			}
		}
		return total
	}
	return place(0)
}

// Matchings counts the perfect matchings of a bipartite graph. The columns
// that the row i may use are the bits of rows[i].
func Matchings(rows []uint32) int {
	var place func(i int, used uint32) int
	place = func(i int, used uint32) int {
		if i == len(rows) {
			return 1
		}
		total := 0
		for free := rows[i] &^ used; free != 0; free &= free - 1 {
			total += place(i+1, used|free&-free)
		}
		return total
	}
	return place(0, 0)
}

// Bregman returns the product of (r!)^(1/r) over the degrees r of the rows.
func Bregman(rows []uint32) float64 {
	s := 0.0
	for _, m := range rows {
		r := float64(bits.OnesCount32(m))
		lg, _ := math.Lgamma(r + 1)
		s += lg / r
	}
	return math.Exp(s)
}

// LatinSquares counts the Latin squares of order n.
func LatinSquares(n int) int {
	columns := make([]uint32, n)
	var fill func(cell int, row uint32) int
	fill = func(cell int, row uint32) int {
		if cell == n*n {
			return 1
		}
		j := cell % n
		if j == 0 {
			row = 0
		}
		total := 0
		for x := range n {
			b := uint32(1) << x
			if (row|columns[j])&b == 0 {
				columns[j] |= b
				total += fill(cell+1, row|b)
				columns[j] &^= b
			}
		}
		return total
	}
	return fill(0, 0)
}

// LargestStack returns the largest number of points in a stack over a floor
// set with k points, if the two other shadows have at most a and b points.
func LargestStack(k, a, b int) int {
	best := 0
	top := min(a, b)
	rows, cols := make([]int, k), make([]int, k)
	var add func(cell, left, total int)
	add = func(cell, left, total int) {
		if left == 0 {
			sa, sb := 0, 0
			for i := range k {
				sa += rows[i]
				sb += cols[i]
			}
			if sa <= a && sb <= b {
				best = max(best, total)
			}
			return
		}
		if k*k-cell < left {
			return
		}
		add(cell+1, left, total)
		i, j := cell/k, cell%k
		r, c := rows[i], cols[j]
		for z := 1; z <= top; z++ {
			rows[i], cols[j] = max(r, z), max(c, z)
			if rows[i] <= a && cols[j] <= b {
				add(cell+1, left-1, total+z)
			}
		}
		rows[i], cols[j] = r, c
	}
	add(0, k, 0)
	return best
}

// Cubic lists the bipartite graphs with k and k vertices in which each vertex
// has the degree 3, one for each class of isomorphic graphs, for k <= 6. A
// graph is the sorted list of the neighbourhoods of one side. Two connected
// graphs are isomorphic exactly if one list arises from the other by a
// permutation of the columns, or by an exchange of the two sides and such a
// permutation. For k <= 6 the only graph that is not connected is the union of
// two complete graphs with 3 and 3 vertices.
func Cubic(k int) [][]uint32 {
	var sets []uint32
	for m := range uint32(1) << k {
		if bits.OnesCount32(m) == 3 {
			sets = append(sets, m)
		}
	}
	perms := permutations(k)
	seen := map[string]bool{}
	var out [][]uint32
	var rows []uint32
	var add func(from int, once, twice, thrice uint32)
	add = func(from int, once, twice, thrice uint32) {
		if len(rows) == k {
			if seen[fmt.Sprint(rows)] {
				return
			}
			out = append(out, slices.Clone(rows))
			for _, g := range [][]uint32{rows, turn(rows)} {
				for _, p := range perms {
					seen[fmt.Sprint(move(g, p))] = true
				}
			}
			return
		}
		for i := from; i < len(sets); i++ {
			m := sets[i]
			if m&thrice != 0 {
				continue
			}
			rows = append(rows, m)
			add(i, once|m, twice|once&m, thrice|twice&m)
			rows = rows[:len(rows)-1]
		}
	}
	add(0, 0, 0, 0)
	return out
}

// move permutes the columns of a graph and sorts the rows.
func move(rows []uint32, p []int) []uint32 {
	out := make([]uint32, len(rows))
	for i, m := range rows {
		for j, q := range p {
			out[i] |= m >> j & 1 << q
		}
	}
	slices.Sort(out)
	return out
}

// turn exchanges the two sides of a graph.
func turn(rows []uint32) []uint32 {
	out := make([]uint32, len(rows))
	for i, m := range rows {
		for j := range out {
			out[j] |= m >> j & 1 << i
		}
	}
	return out
}

// permutations lists the permutations of 0, ..., k-1.
func permutations(k int) [][]int {
	if k == 0 {
		return [][]int{{}}
	}
	var out [][]int
	for _, p := range permutations(k - 1) {
		for i := 0; i < k; i++ {
			out = append(out, slices.Insert(slices.Clone(p), i, k-1))
		}
	}
	return out
}

// Sides returns the neighbourhoods of all 2k vertices of a graph from Cubic.
func Sides(rows []uint32) []uint32 {
	k := len(rows)
	near := make([]uint32, 2*k)
	for i, m := range rows {
		near[i] = m << k
	}
	for j, m := range turn(rows) {
		near[k+j] = m
	}
	return near
}

// Connected reports whether the graph is connected.
func Connected(near []uint32) bool {
	reached := uint32(1)
	for range near {
		for v, m := range near {
			if reached>>v&1 == 1 {
				reached |= m
			}
		}
	}
	return reached == 1<<len(near)-1
}

// Difference returns H(X - Y) and the Ruzsa distance for independent X and Y
// that are uniform on 0, ..., a-1 and on 0, ..., b-1.
func Difference(a, b int) (entropy, distance float64) {
	law := make([]float64, a+b)
	for x := range a {
		for y := range b {
			law[x-y+b] += 1 / float64(a*b)
		}
	}
	entropy = Entropy(law)
	return entropy, entropy - (math.Log2(float64(a))+math.Log2(float64(b)))/2
}
