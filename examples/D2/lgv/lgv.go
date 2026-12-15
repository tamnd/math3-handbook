// Package lgv holds the programs of Chapter 2 of D2: the path matrix of a
// weighted acyclic graph, the determinant over the integers by fraction-free
// elimination, a brute-force signed count of the families of paths that do
// not meet, and the counts of plane partitions, Hankel determinants and
// semistandard tableaux that the chapter derives from the lemma of
// Lindström, Gessel and Viennot.
package lgv

import (
	"math/big"
	"sort"
)

// Edge is a directed edge with a weight. The vertices of a graph are the
// numbers 0, ..., n-1, in an order in which each edge goes forward: From < To.
type Edge struct {
	From, To int
	W        *big.Int
}

// PathMatrix returns the matrix whose entry (i, j) is the sum of the weights
// of the paths from src[i] to snk[j] (def:lgv-path-matrix). The weight of a
// path is the product of the weights of its edges, and the path of length 0
// from a vertex to itself has the weight 1.
func PathMatrix(n int, edges []Edge, src, snk []int) [][]*big.Int {
	es := append([]Edge(nil), edges...)
	sort.Slice(es, func(i, j int) bool { return es[i].From < es[j].From })
	m := make([][]*big.Int, len(src))
	for i, s := range src {
		// region path-matrix
		f := make([]*big.Int, n) // f[v]: the sum of the weights of the paths from s to v
		for v := range f {
			f[v] = new(big.Int)
		}
		f[s].SetInt64(1)
		for _, e := range es { // all edges into e.From come earlier
			f[e.To].Add(f[e.To], new(big.Int).Mul(f[e.From], e.W))
		}
		// endregion
		m[i] = make([]*big.Int, len(snk))
		for j, t := range snk {
			m[i][j] = f[t]
		}
	}
	return m
}

// Det returns the determinant of the square matrix m by fraction-free
// elimination (alg:lgv-bareiss). Each division in the loop is exact, and all
// intermediate entries are minors of m, so they stay small. The matrix m is
// not changed.
func Det(m [][]*big.Int) *big.Int {
	n := len(m)
	a := make([][]*big.Int, n)
	for i := range m {
		a[i] = make([]*big.Int, n)
		for j := range m[i] {
			a[i][j] = new(big.Int).Set(m[i][j])
		}
	}
	if n == 0 {
		return big.NewInt(1)
	}
	// region bareiss
	sign, prev := 1, big.NewInt(1)
	for k := 0; k < n-1; k++ {
		if a[k][k].Sign() == 0 { // find a row with a nonzero pivot
			p := k + 1
			for p < n && a[p][k].Sign() == 0 {
				p++
			}
			if p == n {
				return new(big.Int)
			}
			a[k], a[p] = a[p], a[k]
			sign = -sign
		}
		for i := k + 1; i < n; i++ {
			for j := k + 1; j < n; j++ {
				t := new(big.Int).Mul(a[i][j], a[k][k])
				t.Sub(t, new(big.Int).Mul(a[i][k], a[k][j]))
				a[i][j] = t.Quo(t, prev) // exact
			}
		}
		prev = a[k][k]
	}
	d := new(big.Int).Set(a[n-1][n-1])
	if sign < 0 {
		d.Neg(d)
	}
	// endregion
	return d
}

// SignedFamilies returns the sum of sgn(sigma) w(P_1) ... w(P_k) over the
// families of paths P_i from src[i] to snk[sigma(i)] that share no vertex,
// over all permutations sigma. It lists the families one by one, so it is
// meant for small graphs; thm:lgv-lemma says that the sum is the
// determinant of the path matrix.
func SignedFamilies(n int, edges []Edge, src, snk []int) *big.Int {
	out := make([][]Edge, n)
	for _, e := range edges {
		out[e.From] = append(out[e.From], e)
	}
	isSink := make(map[int]int)
	for j, t := range snk {
		isSink[t] = j
	}
	k := len(src)
	used := make([]bool, n)
	sigma := make([]int, k)
	taken := make([]bool, k)
	total := new(big.Int)
	var family func(i int, w *big.Int)
	var walk func(i, v int, w *big.Int)
	family = func(i int, w *big.Int) {
		if i == k {
			if permSign(sigma) > 0 {
				total.Add(total, w)
			} else {
				total.Sub(total, w)
			}
			return
		}
		if used[src[i]] {
			return
		}
		walk(i, src[i], w)
	}
	// walk extends the path of src[i], which has reached v, one edge at a time.
	walk = func(i, v int, w *big.Int) {
		used[v] = true
		if j, ok := isSink[v]; ok && !taken[j] {
			taken[j], sigma[i] = true, j
			family(i+1, w)
			taken[j] = false
		}
		for _, e := range out[v] {
			if !used[e.To] {
				walk(i, e.To, new(big.Int).Mul(w, e.W))
			}
		}
		used[v] = false
	}
	family(0, big.NewInt(1))
	return total
}

func permSign(p []int) int {
	s := 1
	for i := range p {
		for j := i + 1; j < len(p); j++ {
			if p[i] > p[j] {
				s = -s
			}
		}
	}
	return s
}

// Grid returns the lattice graph on the points (x, y) with 0 <= x <= w and
// 0 <= y <= h, with the steps E = (1, 0) and N = (0, 1), all of weight 1. The
// point (x, y) is the vertex y(w+1) + x, so that each edge goes forward.
func Grid(w, h int) (n int, edges []Edge) {
	one := big.NewInt(1)
	for y := 0; y <= h; y++ {
		for x := 0; x <= w; x++ {
			v := y*(w+1) + x
			if x < w {
				edges = append(edges, Edge{v, v + 1, one})
			}
			if y < h {
				edges = append(edges, Edge{v, v + w + 1, one})
			}
		}
	}
	return (w + 1) * (h + 1), edges
}

// Binom returns C(n, k), which is 0 when k < 0 or k > n.
func Binom(n, k int) *big.Int {
	if k < 0 || k > n || n < 0 {
		return new(big.Int)
	}
	return new(big.Int).Binomial(int64(n), int64(k))
}
