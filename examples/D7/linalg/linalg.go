// Package linalg computes the numbers of D7 Chapter 8: ranks over a prime field, largest families of clubs, inclusion
// matrices, the Ramsey graph and the Borsuk numbers of Frankl, Wilson, Kahn and Kalai, two-distance sets among the
// vertices of a cube, and weakly saturated graphs.
package linalg

import (
	"math/big"
	"math/bits"
)

// RankMod returns the rank of an integer matrix modulo the prime p. It does not change the rows.
func RankMod(rows [][]int, p int) int {
	a := make([][]int, len(rows))
	for i, row := range rows {
		a[i] = make([]int, len(row))
		for j, x := range row {
			a[i][j] = (x%p + p) % p
		}
	}
	if len(a) == 0 {
		return 0
	}
	// region rank
	r := 0 // the rows a[0], ..., a[r-1] are finished
	for c := 0; c < len(a[0]) && r < len(a); c++ {
		i := r
		for i < len(a) && a[i][c] == 0 {
			i++
		}
		if i == len(a) {
			continue // no pivot in column c
		}
		a[r], a[i] = a[i], a[r]
		inv := power(a[r][c], p-2, p)
		for i := r + 1; i < len(a); i++ {
			f := a[i][c] * inv % p
			for j := c; j < len(a[i]); j++ {
				a[i][j] = (a[i][j] + (p-f)*a[r][j]) % p
			}
		}
		r++
	}
	// endregion
	return r
}

// power returns x to the power e modulo p.
func power(x, e, p int) int {
	y := 1
	for ; e > 0; e >>= 1 {
		if e&1 == 1 {
			y = y * x % p
		}
		x = x * x % p
	}
	return y
}

// RankTwo returns the rank over the field with two elements of the 0/1 vectors that are the bits of the words.
func RankTwo(words []uint64) int {
	// region ranktwo
	var pivot [64]uint64 // pivot[b] is 0 or a word with highest bit b
	r := 0
	for _, w := range words {
		for w != 0 {
			b := bits.Len64(w) - 1
			if pivot[b] == 0 {
				pivot[b] = w
				r++
				break
			}
			w ^= pivot[b]
		}
	}
	// endregion
	return r
}

// MaxClique returns a largest set of pairwise adjacent vertices of a graph with at most 64 vertices. The word adj[v]
// has the neighbors of v, and the result is a word with the vertices of the clique.
func MaxClique(adj []uint64) uint64 {
	var best uint64
	// region clique
	var grow func(clique, cand uint64)
	grow = func(clique, cand uint64) {
		if bits.OnesCount64(clique) > bits.OnesCount64(best) {
			best = clique
		}
		// each round takes one vertex v: first all cliques with v, then v leaves cand
		for cand != 0 && bits.OnesCount64(clique)+bits.OnesCount64(cand) > bits.OnesCount64(best) {
			v := bits.TrailingZeros64(cand)
			grow(clique|1<<v, cand&adj[v])
			cand &^= 1 << v
		}
	}
	// endregion
	grow(0, ^uint64(0)>>(64-len(adj)))
	return best
}

// graph returns the graph on the list of words in which two different words are adjacent when join says so.
func graph(words []uint64, join func(a, b uint64) bool) []uint64 {
	adj := make([]uint64, len(words))
	for i, a := range words {
		for j, b := range words {
			if i != j && join(a, b) {
				adj[i] |= 1 << j
			}
		}
	}
	return adj
}

// pick returns the words whose positions are the bits of set.
func pick(words []uint64, set uint64) []uint64 {
	var out []uint64
	for ; set != 0; set &= set - 1 {
		out = append(out, words[bits.TrailingZeros64(set)])
	}
	return out
}

// Clubs returns a largest family of different subsets of an n-set, n at most 6, in which each size has the parity size
// and each two members have an intersection with the parity common.
func Clubs(n, size, common int) []uint64 {
	var words []uint64
	for w := uint64(0); w < 1<<n; w++ {
		if bits.OnesCount64(w)%2 == size {
			words = append(words, w)
		}
	}
	adj := graph(words, func(a, b uint64) bool { return bits.OnesCount64(a&b)%2 == common })
	return pick(words, MaxClique(adj))
}

// Subsets lists the k-subsets of an n-set as words, in increasing order.
func Subsets(n, k int) []uint64 {
	var out []uint64
	for w := uint64(0); w < 1<<n; w++ {
		if bits.OnesCount64(w) == k {
			out = append(out, w)
		}
	}
	return out
}

// Inclusion returns the matrix with a row for each i-subset I and a column for each member A of the family. The entry
// is 1 when I lies in A.
func Inclusion(n, i int, family []uint64) [][]int {
	var m [][]int
	for _, s := range Subsets(n, i) {
		row := make([]int, len(family))
		for j, a := range family {
			if s&^a == 0 {
				row[j] = 1
			}
		}
		m = append(m, row)
	}
	return m
}

// RamseyGraph returns the vertices and the adjacency words of the graph of Frankl and Wilson for p = 2: the triples of
// an 8-set, adjacent when the size of the intersection is congruent to -1 modulo 2.
func RamseyGraph() (vertices, adj []uint64) {
	vertices = Subsets(8, 3)
	return vertices, graph(vertices, func(a, b uint64) bool { return bits.OnesCount64(a&b)%2 == 1 })
}

// Parts returns the smallest integer m with m*binom(4p-1, p-1) >= binom(4p-1, 2p-1). A cover of the point set of Kahn
// and Kalai by sets of smaller diameter has at least m members.
func Parts(p int64) *big.Int {
	// region parts
	all := new(big.Int).Binomial(4*p-1, 2*p-1)
	part := new(big.Int).Binomial(4*p-1, p-1)
	m, rest := new(big.Int).DivMod(all, part, new(big.Int))
	if rest.Sign() > 0 {
		m.Add(m, big.NewInt(1))
	}
	// endregion
	return m
}

// Dimension returns binom(4p, 2) - 1, a dimension that contains the point set of Kahn and Kalai.
func Dimension(p int64) *big.Int {
	d := new(big.Int).Binomial(4*p, 2)
	return d.Sub(d, big.NewInt(1))
}

// CubeTwoDistance returns the largest size of a set of vertices of the n-cube, n at most 6, in which only two numbers
// occur as the number of different coordinates of two points. It also returns the two numbers.
func CubeTwoDistance(n int) (size, a, b int) {
	words := make([]uint64, 1<<n)
	for i := range words {
		words[i] = uint64(i)
	}
	for x := 1; x <= n; x++ {
		for y := x + 1; y <= n; y++ {
			adj := graph(words, func(u, v uint64) bool {
				d := bits.OnesCount64(u ^ v)
				return d == x || d == y
			})
			if s := bits.OnesCount64(MaxClique(adj)); s > size {
				size, a, b = s, x, y
			}
		}
	}
	return size, a, b
}

// Close adds edges to a graph with n vertices as long as a new edge completes a copy of the complete graph with r
// vertices, r at least 3. The word g[v] has the neighbors of v. It returns the closed graph.
func Close(g []uint64, r int) []uint64 {
	g = append([]uint64(nil), g...)
	// region close
	for again := true; again; {
		again = false
		for u := range g {
			for v := range u {
				if g[u]>>v&1 == 0 && hasClique(g, g[u]&g[v], r-2) {
					g[u] |= 1 << v
					g[v] |= 1 << u
					again = true
				}
			}
		}
	}
	// endregion
	return g
}

// hasClique tells if the graph g has a complete subgraph with k vertices inside the set cand.
func hasClique(g []uint64, cand uint64, k int) bool {
	if k == 0 {
		return true
	}
	for ; cand != 0; cand &= cand - 1 {
		if hasClique(g, cand&(cand-1)&g[bits.TrailingZeros64(cand)], k-1) {
			return true
		}
	}
	return false
}

// WeakSaturation returns the smallest number of edges of a graph with n vertices that is weakly saturated for the
// complete graph with r vertices, and one such graph. It tries all graphs with 0, 1, 2, ... edges, so n is at most 7.
func WeakSaturation(n, r int) (int, []uint64) {
	var pairs [][2]int
	for u := range n {
		for v := range u {
			pairs = append(pairs, [2]int{v, u})
		}
	}
	for m := 0; ; m++ {
		for w := uint64(1)<<m - 1; w < 1<<len(pairs); w = next(w) {
			g := make([]uint64, n)
			for i, e := range pairs {
				if w>>i&1 == 1 {
					g[e[0]] |= 1 << e[1]
					g[e[1]] |= 1 << e[0]
				}
			}
			if Complete(Close(g, r)) {
				return m, g
			}
			if m == 0 {
				break
			}
		}
	}
}

// Complete tells if g is the complete graph.
func Complete(g []uint64) bool {
	for _, x := range g {
		if bits.OnesCount64(x) != len(g)-1 {
			return false
		}
	}
	return true
}

// next returns the next larger word with the same number of ones, for a word that is not 0.
func next(w uint64) uint64 {
	low := w & -w
	up := w + low
	return up | (w^up)>>2/low
}
