// Package flats has the programs of D13 Chapter 9. It builds the lattice of flats L(M) of a matroid M from the rank
// table of the package matroid, and it works on finite lattices given by their order. It computes the Möbius
// function, the Whitney numbers and the characteristic polynomial, the sets with no broken circuit, the modular
// elements and the factor of Stanley's theorem, and a permutation τ with x ∨ τ(x) = 1̂. It also lists the matroids
// with at most six elements up to isomorphism, so that the tests can check each theorem of the chapter on all of them.
package flats

import (
	"cmp"
	"fmt"
	"slices"

	"github.com/tamnd/math3-handbook/examples/D13/matroid"
)

// Set is a set of elements of a ground set, element i as bit i.
type Set = matroid.Set

// Lat is a finite lattice on the elements 0, ..., N - 1. The elements are listed along a linear extension: x ≤ y
// implies x <= y as numbers. So 0 is the least element 0̂ and N - 1 is the greatest element 1̂.
type Lat struct {
	N    int
	Leq  [][]bool
	Join [][]int
	Meet [][]int
	Rank []int // the length of a longest chain from 0̂ to x
}

// NewLat builds the lattice with the order leq. It returns an error if the elements are not listed along a linear
// extension or if two elements have no join or no meet.
func NewLat(n int, leq func(x, y int) bool) (*Lat, error) {
	L := &Lat{N: n, Leq: make([][]bool, n), Join: make([][]int, n), Meet: make([][]int, n), Rank: make([]int, n)}
	for x := range n {
		L.Leq[x] = make([]bool, n)
		for y := range n {
			L.Leq[x][y] = leq(x, y)
			if L.Leq[x][y] && x > y {
				return nil, fmt.Errorf("flats: %d ≤ %d breaks the linear extension", x, y)
			}
		}
	}
	for x := range n {
		L.Join[x] = make([]int, n)
		L.Meet[x] = make([]int, n)
		for y := range n {
			j, m := -1, -1
			for z := range n { // the first upper bound and the last lower bound in the linear extension
				if j < 0 && L.Leq[x][z] && L.Leq[y][z] {
					j = z
				}
				if L.Leq[z][x] && L.Leq[z][y] {
					m = z
				}
			}
			if j < 0 || m < 0 {
				return nil, fmt.Errorf("flats: %d and %d have no join or no meet", x, y)
			}
			for z := range n {
				if L.Leq[x][z] && L.Leq[y][z] && !L.Leq[j][z] || L.Leq[z][x] && L.Leq[z][y] && !L.Leq[z][m] {
					return nil, fmt.Errorf("flats: %d and %d have no join or no meet", x, y)
				}
			}
			L.Join[x][y], L.Meet[x][y] = j, m
		}
	}
	for y := range n {
		for x := range y {
			if L.Leq[x][y] {
				L.Rank[y] = max(L.Rank[y], L.Rank[x]+1)
			}
		}
	}
	return L, nil
}

// Top returns 1̂.
func (L *Lat) Top() int { return L.N - 1 }

// Covers reports whether y covers x: x < y with no element strictly between.
func (L *Lat) Covers(x, y int) bool {
	if x == y || !L.Leq[x][y] {
		return false
	}
	for z := range L.N {
		if z != x && z != y && L.Leq[x][z] && L.Leq[z][y] {
			return false
		}
	}
	return true
}

// Atoms returns the elements that cover 0̂.
func (L *Lat) Atoms() []int {
	var out []int
	for x := range L.N {
		if L.Covers(0, x) {
			out = append(out, x)
		}
	}
	return out
}

// JoinOf returns the join of the elements in xs; the join of no element is 0̂.
func (L *Lat) JoinOf(xs []int) int {
	j := 0
	for _, x := range xs {
		j = L.Join[j][x]
	}
	return j
}

// Semimodular reports whether x ∧ y ⋖ x implies y ⋖ x ∨ y for all x and y.
func (L *Lat) Semimodular() bool {
	for x := range L.N {
		for y := range L.N {
			if L.Covers(L.Meet[x][y], x) && !L.Covers(y, L.Join[x][y]) {
				return false
			}
		}
	}
	return true
}

// Atomistic reports whether each element is the join of the atoms below it.
func (L *Lat) Atomistic() bool {
	at := L.Atoms()
	for x := range L.N {
		var below []int
		for _, a := range at {
			if L.Leq[a][x] {
				below = append(below, a)
			}
		}
		if L.JoinOf(below) != x {
			return false
		}
	}
	return true
}

// Geometric reports whether L is semimodular and atomistic.
func (L *Lat) Geometric() bool { return L.Semimodular() && L.Atomistic() }

// Modular reports whether ρ(x) + ρ(y) = ρ(x ∧ y) + ρ(x ∨ y) for every y. For a geometric lattice this is the
// definition of a modular element.
func (L *Lat) Modular(x int) bool {
	for y := range L.N {
		if L.Rank[x]+L.Rank[y] != L.Rank[L.Meet[x][y]]+L.Rank[L.Join[x][y]] {
			return false
		}
	}
	return true
}

// Mu returns the table m[s][t] = μ(s, t), by the recursion μ(s, t) = -Σ μ(s, u) over s ≤ u < t.
func (L *Lat) Mu() [][]int64 {
	m := make([][]int64, L.N)
	for s := range L.N {
		m[s] = make([]int64, L.N)
		for t := s; t < L.N; t++ {
			if !L.Leq[s][t] {
				continue
			}
			if s == t {
				m[s][t] = 1
				continue
			}
			var sum int64
			for u := s; u < t; u++ {
				if L.Leq[s][u] && L.Leq[u][t] {
					sum += m[s][u]
				}
			}
			m[s][t] = -sum
		}
	}
	return m
}

// Whitney returns the Whitney numbers of L: W[k] is the number of elements of rank k, and w[k] is the sum of
// μ(0̂, x) over the elements x of rank k. The characteristic polynomial is the sum of w[k] t^(r - k).
func (L *Lat) Whitney() (W []int, w []int64) {
	r := L.Rank[L.Top()]
	W, w = make([]int, r+1), make([]int64, r+1)
	mu := L.Mu()
	for x := range L.N {
		W[L.Rank[x]]++
		w[L.Rank[x]] += mu[0][x]
	}
	return W, w
}

// Interval returns the interval [x, y] as a lattice, with the map from its elements to the elements of L.
func (L *Lat) Interval(x, y int) (*Lat, []int) {
	var el []int
	for z := range L.N {
		if L.Leq[x][z] && L.Leq[z][y] {
			el = append(el, z)
		}
	}
	I, err := NewLat(len(el), func(i, j int) bool { return L.Leq[el[i]][el[j]] })
	if err != nil {
		panic(err)
	}
	return I, el
}

// ModularChain returns a maximal chain 0̂ = x_0 ⋖ x_1 ⋖ ... ⋖ x_r = 1̂ of modular elements, found by a search
// over the covers, or nil if there is none.
func (L *Lat) ModularChain() []int {
	var walk func(x int, chain []int) []int
	walk = func(x int, chain []int) []int {
		if x == L.Top() {
			return chain
		}
		for y := range L.N {
			if L.Covers(x, y) && L.Modular(y) {
				if c := walk(y, append(slices.Clone(chain), y)); c != nil {
					return c
				}
			}
		}
		return nil
	}
	return walk(0, []int{0})
}

// ModularFactors returns the two factors of Stanley's theorem for the element x of rank m in L of rank r: the
// characteristic polynomial of [0̂, x], and the sum of μ(0̂, y) t^(r - m - ρ(y)) over the y with y ∧ x = 0̂. Each
// polynomial is a list of coefficients, the entry k for the power t^k.
func (L *Lat) ModularFactors(x int) (left, right []int64) {
	r, m := L.Rank[L.Top()], L.Rank[x]
	mu := L.Mu()
	left, right = make([]int64, m+1), make([]int64, r-m+1)
	for v := range L.N {
		if L.Leq[v][x] {
			left[m-L.Rank[v]] += mu[0][v]
		}
		if L.Meet[v][x] == 0 && r-m-L.Rank[v] >= 0 {
			right[r-m-L.Rank[v]] += mu[0][v]
		}
	}
	return left, right
}

// CharPoly returns the characteristic polynomial of L as a list of coefficients, the entry k for the power t^k.
func (L *Lat) CharPoly() []int64 {
	_, w := L.Whitney()
	return Reverse(w)
}

// Reverse returns the list in the opposite order. It turns the Whitney numbers w_0, ..., w_r into the coefficients
// of t^0, ..., t^r.
func Reverse(w []int64) []int64 {
	out := slices.Clone(w)
	slices.Reverse(out)
	return out
}

// Mul returns the product of two polynomials, given by their coefficients.
func Mul(p, q []int64) []int64 {
	out := make([]int64, len(p)+len(q)-1)
	for i, a := range p {
		for j, b := range q {
			out[i+j] += a * b
		}
	}
	return out
}

// Eval returns the value of the polynomial p at t.
func Eval(p []int64, t int64) int64 {
	var v int64
	for i := len(p) - 1; i >= 0; i-- {
		v = v*t + p[i]
	}
	return v
}

// Roots returns the polynomial (t - e_1)(t - e_2)...(t - e_n).
func Roots(e []int64) []int64 {
	p := []int64{1}
	for _, a := range e {
		p = Mul(p, []int64{-a, 1})
	}
	return p
}

// Permutation returns a permutation p of the elements with x ∨ p[x] = 1̂ for each x, found as a perfect matching
// in the bipartite graph of the pairs with join 1̂, or nil if there is none.
func (L *Lat) Permutation() []int {
	// region matching
	partner := make([]int, L.N) // partner[y] is the x matched to y, or -1
	for y := range partner {
		partner[y] = -1
	}
	var try func(x int, seen []bool) bool
	try = func(x int, seen []bool) bool { // an augmenting path from x
		for y := range L.N {
			if L.Join[x][y] == L.Top() && !seen[y] {
				seen[y] = true
				if partner[y] < 0 || try(partner[y], seen) {
					partner[y] = x
					return true
				}
			}
		}
		return false
	}
	for x := range L.N {
		if !try(x, make([]bool, L.N)) {
			return nil
		}
	}
	p := make([]int, L.N)
	for y, x := range partner {
		p[x] = y
	}
	return p
	// endregion
}

// Simple returns the matroid M_L of a geometric lattice L on the set of its atoms, with the atom Atoms()[i] as the
// element i: a set S of atoms has the rank ρ(∨S).
func (L *Lat) Simple() (*matroid.Matroid, error) {
	at := L.Atoms()
	return matroid.New(len(at), func(s Set) bool {
		var xs []int
		for i, a := range at {
			if s.Has(i) {
				xs = append(xs, a)
			}
		}
		return L.Rank[L.JoinOf(xs)] == s.Len()
	})
}

// Flats is the lattice of flats L(M) of a matroid M. The element i of the lattice is the flat Sets[i]; the flats are
// listed by rank, so that the list is a linear extension of the inclusion order.
type Flats struct {
	*Lat
	M     *matroid.Matroid
	Sets  []Set
	index map[Set]int
}

// Of returns the lattice of flats of m.
func Of(m *matroid.Matroid) *Flats {
	F := &Flats{M: m, index: map[Set]int{}}
	for s := range Set(1 << m.N) {
		if m.Closure(s) == s {
			F.Sets = append(F.Sets, s)
		}
	}
	slices.SortStableFunc(F.Sets, func(a, b Set) int { return cmp.Compare(m.Rk[a], m.Rk[b]) })
	for i, s := range F.Sets {
		F.index[s] = i
	}
	L, err := NewLat(len(F.Sets), func(i, j int) bool { return F.Sets[i]&F.Sets[j] == F.Sets[i] })
	if err != nil {
		panic(err)
	}
	F.Lat = L
	return F
}

// Index returns the element of the lattice that is the flat s, or -1 if s is not a flat.
func (F *Flats) Index(s Set) int {
	if i, ok := F.index[s]; ok {
		return i
	}
	return -1
}

// Loops returns cl(∅), the set of the loops of M.
func Loops(m *matroid.Matroid) Set { return m.Closure(0) }

// CharPoly returns χ(M, t) as a list of coefficients: 0 if M has a loop, and the characteristic polynomial of L(M)
// otherwise.
func CharPoly(m *matroid.Matroid) []int64 {
	if Loops(m) != 0 {
		return make([]int64, m.Rank()+1)
	}
	return Of(m).CharPoly()
}

// SubsetSum returns the sum of (-1)^|A| t^(r(M) - r(A)) over all subsets A of the ground set.
func SubsetSum(m *matroid.Matroid) []int64 {
	r := m.Rank()
	out := make([]int64, r+1)
	for a := range Set(1 << m.N) {
		if a.Len()%2 == 0 {
			out[r-m.Rk[a]]++
		} else {
			out[r-m.Rk[a]]--
		}
	}
	return out
}

// BrokenCircuits returns the broken circuits of m for the order 0 < 1 < ... < N - 1 of the elements: each circuit
// without its least element.
func BrokenCircuits(m *matroid.Matroid) []Set {
	var out []Set
	for _, c := range m.Circuits() {
		out = append(out, c&(c-1)) // c - 1 flips the lowest bit of c and the zeros below it
	}
	return out
}

// HasBroken reports whether the set a contains one of the broken circuits bc.
func HasBroken(a Set, bc []Set) bool {
	for _, b := range bc {
		if a&b == b {
			return true
		}
	}
	return false
}

// NBC returns the numbers of the sets of each size that contain no broken circuit of m.
func NBC(m *matroid.Matroid) []int64 {
	// region nbc
	bc := BrokenCircuits(m)
	out := make([]int64, m.N+1)
	for a := range Set(1 << m.N) {
		if !HasBroken(a, bc) {
			out[a.Len()]++
		}
	}
	return out
	// endregion
}

// Partner returns the partner of a set a in the proof of the broken circuit theorem: let e be the least element with e in
// cl(a_{>e}), where a_{>e} is the set of the elements of a above e; the partner is a with e added or removed. It
// returns ok = false if there is no such e, which happens exactly when a contains no broken circuit.
func Partner(m *matroid.Matroid, a Set) (b Set, e int, ok bool) {
	for e := range m.N {
		above := a &^ (Set(1)<<uint(e+1) - 1)
		if m.Closure(above).Has(e) {
			return a ^ 1<<uint(e), e, true
		}
	}
	return a, -1, false
}

// RankMod returns the rank over the field with p elements, p a prime, of the vectors vs[i] with i in s.
func RankMod(p int, vs [][]int, s Set) int {
	var rows [][]int
	for i, v := range vs {
		if s.Has(i) {
			row := make([]int, len(v))
			for j, a := range v {
				row[j] = ((a % p) + p) % p
			}
			rows = append(rows, row)
		}
	}
	r := 0
	for col := 0; len(rows) > 0 && col < len(rows[0]); col++ {
		piv := -1
		for i := r; i < len(rows); i++ {
			if rows[i][col] != 0 {
				piv = i
				break
			}
		}
		if piv < 0 {
			continue
		}
		rows[r], rows[piv] = rows[piv], rows[r]
		inv := 1
		for inv*rows[r][col]%p != 1 {
			inv++
		}
		for i := range rows {
			if i != r && rows[i][col] != 0 {
				f := rows[i][col] * inv % p
				for j := range rows[i] {
					rows[i][j] = ((rows[i][j]-f*rows[r][j])%p + p) % p
				}
			}
		}
		r++
	}
	return r
}

// Vectors returns the matroid of the vectors vs over the field with p elements.
func Vectors(p int, vs [][]int) *matroid.Matroid {
	m, err := matroid.New(len(vs), func(s Set) bool { return RankMod(p, vs, s) == s.Len() })
	if err != nil {
		panic(err)
	}
	return m
}

// Space returns all vectors of length n over the field with p elements, in the order of their digits.
func Space(p, n int) [][]int {
	out := [][]int{{}}
	for range n {
		var next [][]int
		for _, v := range out {
			for a := range p {
				next = append(next, append(slices.Clone(v), a))
			}
		}
		out = next
	}
	return out
}

// Nonzero returns the nonzero vectors of length n over the field with p elements.
func Nonzero(p, n int) [][]int {
	return Space(p, n)[1:]
}

// AffinePoints returns the vectors (1, x) for the points x of the space of dimension n over the field with p elements.
func AffinePoints(p, n int) [][]int {
	var out [][]int
	for _, x := range Space(p, n) {
		out = append(out, append([]int{1}, x...))
	}
	return out
}

// Components returns the number of connected components of the graph with nv vertices and the edges in s.
func Components(nv int, edges [][2]int, s Set) int {
	parent := make([]int, nv)
	for v := range parent {
		parent[v] = v
	}
	find := func(v int) int {
		for parent[v] != v {
			v = parent[v]
		}
		return v
	}
	c := nv
	for i, e := range edges {
		if s.Has(i) {
			if x, y := find(e[0]), find(e[1]); x != y {
				parent[x] = y
				c--
			}
		}
	}
	return c
}

// Colorings returns the number of maps from the vertices to {1, ..., t} that give the two ends of each edge
// different colors. A loop has two equal ends, so a graph with a loop has no such map.
func Colorings(nv int, edges [][2]int, t int) int64 {
	col := make([]int, nv)
	var count func(v int) int64
	count = func(v int) int64 {
		if v == nv {
			for _, e := range edges {
				if col[e[0]] == col[e[1]] {
					return 0
				}
			}
			return 1
		}
		var s int64
		for c := range t {
			col[v] = c
			s += count(v + 1)
		}
		return s
	}
	return count(0)
}

// Complete returns the edges of the complete graph on n vertices, the edge ij for i < j, in the order 01, 02, 12,
// 03, 13, 23, ...: by the larger end, then by the smaller end.
func Complete(n int) [][2]int {
	var out [][2]int
	for j := range n {
		for i := range j {
			out = append(out, [2]int{i, j})
		}
	}
	return out
}

// Family returns the independent sets of a matroid with at most six elements as the bits of a number: bit s is 1
// when the set s is independent.
func Family(m *matroid.Matroid) uint64 {
	var f uint64
	for s, ok := range m.Indep {
		if ok {
			f |= 1 << uint(s)
		}
	}
	return f
}

// canonical returns the least image of the family f on n elements under the permutations perms.
func canonical(n int, f uint64, perms [][]int) uint64 {
	best := f
	for _, p := range perms {
		var g uint64
		for s := range 1 << n {
			if f>>uint(s)&1 == 1 {
				t := 0
				for i, pi := range p {
					if s>>uint(i)&1 == 1 {
						t |= 1 << uint(pi)
					}
				}
				g |= 1 << uint(t)
			}
		}
		best = min(best, g)
	}
	return best
}

// perms returns the n! permutations of {0, ..., n - 1}.
func perms(n int) [][]int {
	if n == 0 {
		return [][]int{{}}
	}
	var out [][]int
	for _, p := range perms(n - 1) {
		for k := 0; k <= len(p); k++ {
			out = append(out, append(append(append([]int{}, p[:k]...), n-1), p[k:]...))
		}
	}
	return out
}

// Extensions returns the matroids on N + 1 elements whose restriction to the first N elements is m. Such an
// extension is fixed by the set of the flats F with r(F + e) = r(F) for the new element e, and this set is closed
// upward. The function tries each upward closed set of flats and keeps the ones that give a matroid.
func Extensions(m *matroid.Matroid) []*matroid.Matroid {
	F := Of(m)
	e := Set(1) << uint(m.N)
	var out []*matroid.Matroid
	in := make([]bool, F.N)
	var walk func(i int)
	walk = func(i int) { // decide the flats F.N - 1, ..., i + 1 first; flat i may join only if all flats above it did
		if i < 0 {
			ext, err := matroid.New(m.N+1, func(s Set) bool {
				a := s &^ e
				r := m.Rk[a]
				if s&e != 0 && !in[F.Index(m.Closure(a))] {
					r++
				}
				return r == s.Len()
			})
			if err == nil {
				out = append(out, ext)
			}
			return
		}
		in[i] = false
		walk(i - 1)
		for j := i + 1; j < F.N; j++ {
			if F.Leq[i][j] && !in[j] {
				return
			}
		}
		in[i] = true
		walk(i - 1)
		in[i] = false
	}
	walk(F.N - 1)
	return out
}

// Classes returns one matroid from each class of isomorphic matroids on n elements, for 0 <= n <= 6.
func Classes(n int) []*matroid.Matroid {
	if n < 0 || n > 6 {
		panic("flats: Classes needs 0 <= n <= 6")
	}
	if n == 0 {
		m, _ := matroid.New(0, func(Set) bool { return true })
		return []*matroid.Matroid{m}
	}
	ps := perms(n)
	seen := map[uint64]bool{}
	var out []*matroid.Matroid
	for _, m := range Classes(n - 1) {
		for _, ext := range Extensions(m) {
			c := canonical(n, Family(ext), ps)
			if !seen[c] {
				seen[c] = true
				out = append(out, ext)
			}
		}
	}
	return out
}
