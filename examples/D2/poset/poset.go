// Package poset holds the programs of Chapter 9 of D2: finite posets, their
// zeta and Möbius functions as triangular matrices, the Boolean, divisor,
// subspace and partition lattices, the connected graphs by Möbius inversion
// on the partition lattice, and the Lyndon words by Duval's algorithm.
//
// A poset has the elements 0 to N-1, listed in a linear extension: if s is
// below t, then s comes before t. So the matrices of the zeta and Möbius
// functions are upper triangular.
package poset

import "math/bits"

// Poset is a finite poset with the elements 0 to N-1 in a linear extension.
// Leq[s][t] tells whether s <= t.
type Poset struct {
	N   int
	Leq [][]bool
}

// New builds the poset on 0 to n-1 with the order leq. The order must be a
// partial order, and leq(s, t) with s != t must imply s < t.
func New(n int, leq func(s, t int) bool) *Poset {
	p := &Poset{N: n, Leq: make([][]bool, n)}
	for s := range n {
		p.Leq[s] = make([]bool, n)
		for t := range n {
			p.Leq[s][t] = leq(s, t)
			if p.Leq[s][t] && s > t {
				panic("poset: the order of the elements is not a linear extension")
			}
		}
	}
	return p
}

// FromCovers builds the poset on 0 to n-1 from its cover relation, given as
// pairs (s, t) with s covered by t and s < t. The order is the reflexive and
// transitive closure of the covers.
func FromCovers(n int, covers [][2]int) *Poset {
	below := make([][]int, n)
	for _, c := range covers {
		if c[0] >= c[1] {
			panic("poset: a cover (s, t) needs s < t")
		}
		below[c[1]] = append(below[c[1]], c[0])
	}
	p := &Poset{N: n, Leq: make([][]bool, n)}
	for t := range n {
		p.Leq[t] = make([]bool, n)
	}
	for t := range n {
		p.Leq[t][t] = true
		for _, s := range below[t] {
			for u := 0; u <= s; u++ {
				if p.Leq[u][s] {
					p.Leq[u][t] = true
				}
			}
		}
	}
	return p
}

// Interval returns the elements u with s <= u <= t, in increasing order.
func (p *Poset) Interval(s, t int) []int {
	var out []int
	for u := s; u <= t; u++ {
		if p.Leq[s][u] && p.Leq[u][t] {
			out = append(out, u)
		}
	}
	return out
}

// Matrix is a function on the intervals of a poset, stored as a square
// matrix with 0 off the intervals.
type Matrix [][]int64

func square(n int) Matrix {
	m := make(Matrix, n)
	for i := range m {
		m[i] = make([]int64, n)
	}
	return m
}

// Delta returns the identity of the incidence algebra.
func (p *Poset) Delta() Matrix {
	d := square(p.N)
	for s := range p.N {
		d[s][s] = 1
	}
	return d
}

// Zeta returns the zeta function: 1 on each interval.
func (p *Poset) Zeta() Matrix {
	z := square(p.N)
	for s := range p.N {
		for t := range p.N {
			if p.Leq[s][t] {
				z[s][t] = 1
			}
		}
	}
	return z
}

// Mul returns the convolution of f and g: the sum of f(s, u) g(u, t) over
// the elements u of the interval [s, t].
func (p *Poset) Mul(f, g Matrix) Matrix {
	h := square(p.N)
	for s := range p.N {
		for t := s; t < p.N; t++ {
			if !p.Leq[s][t] {
				continue
			}
			var sum int64
			for u := s; u <= t; u++ {
				if p.Leq[s][u] && p.Leq[u][t] {
					sum += f[s][u] * g[u][t]
				}
			}
			h[s][t] = sum
		}
	}
	return h
}

// Mobius returns the Möbius function by the recursion: mu(s, s) = 1, and
// mu(s, t) is minus the sum of mu(s, u) over s <= u < t.
func (p *Poset) Mobius() Matrix {
	mu := square(p.N)
	// region mobius
	for s := 0; s < p.N; s++ {
		mu[s][s] = 1
		for t := s + 1; t < p.N; t++ {
			if !p.Leq[s][t] {
				continue
			}
			var sum int64
			for u := s; u < t; u++ {
				if p.Leq[s][u] && p.Leq[u][t] {
					sum += mu[s][u]
				}
			}
			mu[s][t] = -sum
		}
	}
	// endregion
	return mu
}

// Chains returns the numbers c[i] of the chains s = u_0 < u_1 < ... < u_i = t,
// the entries of the powers of zeta - delta.
func (p *Poset) Chains(s, t int) []int64 {
	eta := p.Zeta()
	for u := range p.N {
		eta[u][u] = 0
	}
	c := []int64{p.Delta()[s][t]}
	pow := p.Delta()
	for i := 1; i < p.N; i++ {
		pow = p.Mul(pow, eta)
		c = append(c, pow[s][t])
	}
	return c
}

// Boolean returns the lattice of the subsets of an n-set. The element m is
// the set of the i with bit i of m set.
func Boolean(n int) *Poset {
	return New(1<<n, func(s, t int) bool { return s&^t == 0 })
}

// Divisors returns the lattice of the divisors of n under divisibility, and
// the divisors in increasing order.
func Divisors(n int) (*Poset, []int) {
	var ds []int
	for d := 1; d <= n; d++ {
		if n%d == 0 {
			ds = append(ds, d)
		}
	}
	return New(len(ds), func(s, t int) bool { return ds[t]%ds[s] == 0 }), ds
}

// Subspaces returns the lattice of the subspaces of F_2^k, for k <= 5, and
// the subspaces as sets of vectors: bit v of a set is 1 when the vector with
// the coordinates of v lies in the subspace. They are ordered by dimension.
func Subspaces(k int) (*Poset, []uint64) {
	seen := map[uint64]bool{1: true}
	all := []uint64{1} // the zero subspace {0}
	for i := 0; i < len(all); i++ {
		for v := range 1 << k {
			if all[i]>>v&1 == 1 {
				continue
			}
			// add v: the span of the subspace and v is the subspace and its
			// translate by v.
			w := all[i]
			for u := range 1 << k {
				if all[i]>>u&1 == 1 {
					w |= 1 << (u ^ v)
				}
			}
			if !seen[w] {
				seen[w] = true
				all = append(all, w)
			}
		}
	}
	sortBy(all, func(m uint64) int { return bits.OnesCount64(m) })
	return New(len(all), func(s, t int) bool { return all[s]&^all[t] == 0 }), all
}

// Partitions returns the lattice of the set partitions of [n] under
// refinement, and the partitions as words: a[i] is the block of i, with the
// blocks numbered in the order of their least elements. The finest partition
// comes first and the partition with one block last.
func Partitions(n int) (*Poset, [][]int) {
	var all [][]int
	var grow func(a []int, m int)
	grow = func(a []int, m int) {
		if len(a) == n {
			all = append(all, append([]int(nil), a...))
			return
		}
		for b := 0; b <= m; b++ {
			next := m
			if b == m {
				next = m + 1
			}
			grow(append(a, b), next)
		}
	}
	grow(nil, 0)
	sortBy(all, func(a []int) int { return n - Blocks(a) })
	finer := func(s, t int) bool {
		for i := range n {
			for j := range n {
				if all[s][i] == all[s][j] && all[t][i] != all[t][j] {
					return false
				}
			}
		}
		return true
	}
	return New(len(all), finer), all
}

// Blocks returns the number of blocks of a set partition given as a word.
func Blocks(a []int) int {
	m := 0
	for _, b := range a {
		m = max(m, b+1)
	}
	return m
}

func sortBy[T any](xs []T, key func(T) int) {
	// insertion sort, stable, so that equal keys keep their order
	for i := 1; i < len(xs); i++ {
		for j := i; j > 0 && key(xs[j-1]) > key(xs[j]); j-- {
			xs[j-1], xs[j] = xs[j], xs[j-1]
		}
	}
}

// ConnectedByInversion returns the number of connected graphs on [n] as the
// sum over the partitions tau of [n] of mu(tau, 1) times the number of graphs
// with no edge between two blocks of tau.
func ConnectedByInversion(n int) int64 {
	p, parts := Partitions(n)
	mu := p.Mobius()
	top := p.N - 1
	var c int64
	for t, a := range parts {
		size := make([]int, n)
		for _, b := range a {
			size[b]++
		}
		edges := 0
		for _, k := range size {
			edges += k * (k - 1) / 2
		}
		c += mu[t][top] << edges
	}
	return c
}

// MobiusNumber returns the Möbius function of number theory: 0 when a square
// greater than 1 divides n, and (-1)^r when n is a product of r different
// primes. It is mu(1, n) of the divisor lattice.
func MobiusNumber(n int) int64 {
	m := int64(1)
	for p := 2; p*p <= n; p++ {
		if n%p == 0 {
			n /= p
			if n%p == 0 {
				return 0
			}
			m = -m
		}
	}
	if n > 1 {
		m = -m
	}
	return m
}

// LyndonCount returns the number of Lyndon words of length n over k letters
// by the formula (1/n) sum over d | n of mu(d) k^(n/d).
func LyndonCount(k, n int) int64 {
	var sum int64
	for d := 1; d <= n; d++ {
		if n%d == 0 {
			sum += MobiusNumber(d) * pow(int64(k), n/d)
		}
	}
	return sum / int64(n)
}

func pow(b int64, e int) int64 {
	r := int64(1)
	for range e {
		r *= b
	}
	return r
}

// Duval returns the Lyndon factorization of w: the Lyndon words
// w_1 >= w_2 >= ... >= w_m whose concatenation is w.
func Duval(w []int) [][]int {
	var out [][]int
	n := len(w)
	// region duval
	i := 0
	for i < n {
		j, k := i+1, i
		for j < n && w[k] <= w[j] {
			if w[k] < w[j] {
				k = i
			} else {
				k++
			}
			j++
		}
		for i <= k {
			out = append(out, w[i:i+j-k])
			i += j - k
		}
	}
	// endregion
	return out
}

// IsLyndon tells whether w is a Lyndon word: w is not empty and its Lyndon
// factorization has one factor.
func IsLyndon(w []int) bool {
	return len(w) > 0 && len(Duval(w)) == 1
}

// LyndonWords returns the Lyndon words of length n over the letters 0 to
// k-1, in lexicographic order, by testing each word with Duval's algorithm.
func LyndonWords(k, n int) [][]int {
	var out [][]int
	w := make([]int, n)
	for {
		if IsLyndon(w) {
			out = append(out, append([]int(nil), w...))
		}
		// next word in lexicographic order
		i := n - 1
		for i >= 0 && w[i] == k-1 {
			w[i] = 0
			i--
		}
		if i < 0 {
			return out
		}
		w[i]++
	}
}
