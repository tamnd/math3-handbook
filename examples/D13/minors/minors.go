// Package minors has the programs of D13 Chapter 10. It builds the dual matroid M*, the deletion M \ D and the
// contraction M / C from the rank table of the package matroid, and it tests whether one matroid is a minor of
// another. It searches for vectors over the field with p elements whose matroid is a given matroid. It also checks
// the conditions of Tutte's theorem on binary matroids, Ingleton's inequality and the components of a matroid, so
// that the tests can check each theorem of the chapter on all matroids with at most six elements.
package minors

import (
	"fmt"
	"slices"

	"github.com/tamnd/math3-handbook/examples/D13/flats"
	"github.com/tamnd/math3-handbook/examples/D13/matroid"
)

// Set is a set of elements of a ground set, element i as bit i.
type Set = matroid.Set

// Full returns the ground set {0, ..., n - 1}.
func Full(n int) Set { return Set(1)<<uint(n) - 1 }

// must returns m and stops the program if err is not nil.
func must(m *matroid.Matroid, err error) *matroid.Matroid {
	if err != nil {
		panic(err)
	}
	return m
}

// RankLaws checks (R1), (R2) and (R3) for the table rk of a map on the subsets of {0, ..., n - 1}. For (R2) it is
// enough to add one element at a time.
func RankLaws(n int, rk []int) error {
	for a := range rk {
		s := Set(a)
		if rk[a] < 0 || rk[a] > s.Len() {
			return fmt.Errorf("minors: (R1) fails at %b", a)
		}
		for i := range n {
			if !s.Has(i) && rk[a] > rk[a|1<<i] {
				return fmt.Errorf("minors: (R2) fails at %b", a)
			}
		}
	}
	for a := range rk {
		for b := range rk {
			if rk[a|b]+rk[a&b] > rk[a]+rk[b] {
				return fmt.Errorf("minors: (R3) fails at %b and %b", a, b)
			}
		}
	}
	return nil
}

// DualRank returns r*(a) = |a| - r(E) + r(E \ a), the rank of a in the dual matroid M*.
func DualRank(m *matroid.Matroid, a Set) int { return a.Len() - m.Rank() + m.Rk[Full(m.N)&^a] }

// Dual returns the dual matroid M*, whose independent sets are the sets a with r*(a) = |a|.
func Dual(m *matroid.Matroid) *matroid.Matroid {
	return must(matroid.New(m.N, func(a Set) bool { return DualRank(m, a) == a.Len() }))
}

// Squeeze returns the positions of the elements of s in the increasing list of the elements of keep.
func Squeeze(keep, s Set) Set {
	var t Set
	for i, k := 0, 0; keep>>uint(i) != 0; i++ {
		if keep.Has(i) {
			if s.Has(i) {
				t |= 1 << uint(k)
			}
			k++
		}
	}
	return t
}

// Spread is the inverse of Squeeze: it returns the elements of keep at the positions in t.
func Spread(keep, t Set) Set {
	var s Set
	for i, k := 0, 0; keep>>uint(i) != 0; i++ {
		if keep.Has(i) {
			if t.Has(k) {
				s |= 1 << uint(i)
			}
			k++
		}
	}
	return s
}

// Minor returns M / c \ d for disjoint sets c and d: the contraction of c and the deletion of d. Its elements are
// the elements of E \ (c ∪ d), numbered 0, 1, ... in increasing order, and a set a has the rank r(a ∪ c) - r(c).
func Minor(m *matroid.Matroid, c, d Set) *matroid.Matroid {
	if c&d != 0 {
		panic("minors: the contracted set and the deleted set meet")
	}
	keep := Full(m.N) &^ (c | d)
	return must(matroid.New(keep.Len(), func(t Set) bool {
		a := Spread(keep, t)
		return m.Rk[a|c]-m.Rk[c] == a.Len()
	}))
}

// Delete returns M \ d.
func Delete(m *matroid.Matroid, d Set) *matroid.Matroid { return Minor(m, 0, d) }

// Contract returns M / c.
func Contract(m *matroid.Matroid, c Set) *matroid.Matroid { return Minor(m, c, 0) }

// Equal reports whether m and n have the same independent sets on the same ground set.
func Equal(m, n *matroid.Matroid) bool { return m.N == n.N && slices.Equal(m.Indep, n.Indep) }

// image returns the set {p(i) : i in a}.
func image(p []int, a Set) Set {
	var t Set
	for i, pi := range p {
		if a.Has(i) {
			t |= 1 << uint(pi)
		}
	}
	return t
}

// search extends a map p from the elements of m to the elements of n one element at a time. After it fixes p(k),
// it tests the sets that contain k and lie in {0, ..., k}: such a set must be independent in m exactly when its
// image is independent in n. For each bijection that passes it calls found, and it stops when found returns true.
func search(m, n *matroid.Matroid, found func([]int) bool) bool {
	if m.N != n.N {
		return false
	}
	p := make([]int, m.N)
	used := make([]bool, m.N)
	var walk func(k int) bool
	walk = func(k int) bool {
		if k == m.N {
			return found(p)
		}
		for j := range m.N {
			if used[j] {
				continue
			}
			p[k] = j
			ok := true
			for s := Set(0); s < 1<<uint(k) && ok; s++ {
				a := s | 1<<uint(k)
				ok = m.Indep[a] == n.Indep[image(p[:k+1], a)]
			}
			if ok {
				used[j] = true
				if walk(k + 1) {
					return true
				}
				used[j] = false
			}
		}
		return false
	}
	return walk(0)
}

// Iso returns an isomorphism from m to n, as the list of the images of the elements, or nil if there is none.
func Iso(m, n *matroid.Matroid) []int {
	var out []int
	search(m, n, func(p []int) bool { out = slices.Clone(p); return true })
	return out
}

// Automorphisms returns the number of isomorphisms from m to m.
func Automorphisms(m *matroid.Matroid) int {
	k := 0
	search(m, m, func([]int) bool { k++; return false })
	return k
}

// FindMinor returns disjoint sets c and d such that M / c \ d is isomorphic to n, or ok = false if n is not a minor
// of m. It tries each set of n.N elements to keep and each split of the other elements.
func FindMinor(m, n *matroid.Matroid) (c, d Set, ok bool) {
	all := Full(m.N)
	for keep := Set(0); keep <= all; keep++ {
		if keep.Len() != n.N {
			continue
		}
		rest := all &^ keep
		for c := rest; ; c = (c - 1) & rest { // each subset c of rest
			if m.Rk[keep|c]-m.Rk[c] == n.Rank() && Iso(Minor(m, c, rest&^c), n) != nil {
				return c, rest &^ c, true
			}
			if c == 0 {
				break
			}
		}
	}
	return 0, 0, false
}

// Fundamental returns C(e, b) for a base b and an element e outside b that is not a loop: the elements x of b with
// b - x + e a base, and e itself. For a loop it returns {e}.
func Fundamental(m *matroid.Matroid, b Set, e int) Set {
	c := Set(1) << uint(e)
	for x := range m.N {
		if b.Has(x) && m.Indep[b&^(1<<uint(x))|1<<uint(e)] {
			c |= 1 << uint(x)
		}
	}
	return c
}

// Represent searches for vectors over the field with p elements, p a prime, whose vector matroid is m. It returns
// one vector of length r(M) for each element, or nil if there are none. It takes the first base B, puts the unit
// vectors on the elements of B, and gives each other element e a vector whose nonzero entries are exactly at the
// elements of C(e, B) - e, the first of them equal to 1. No matrix is lost: in a matrix (I | D) for the base B the
// entry of b and e is nonzero exactly when B - b + e is a base, and a column may be multiplied by a nonzero number.
func Represent(m *matroid.Matroid, p int) [][]int {
	b := m.Bases()[0]
	r := m.Rank()
	pos := make([]int, m.N)
	for x, k := 0, 0; x < m.N; x++ {
		if b.Has(x) {
			pos[x] = k
			k++
		}
	}
	vs := make([][]int, m.N)
	supp := make([][]int, m.N)
	for e := range m.N {
		vs[e] = make([]int, r)
		if b.Has(e) {
			vs[e][pos[e]] = 1
			continue
		}
		c := Fundamental(m, b, e)
		for x := range m.N {
			if x != e && c.Has(x) {
				supp[e] = append(supp[e], pos[x])
			}
		}
	}
	// good tests the sets that contain e and lie in {0, ..., e}.
	good := func(e int) bool {
		for s := Set(0); s < 1<<uint(e); s++ {
			a := s | 1<<uint(e)
			if flats.RankMod(p, vs, a) != m.Rk[a] {
				return false
			}
		}
		return true
	}
	var walk func(e, j int) bool // fill the entry j of the support of e, then go on
	walk = func(e, j int) bool {
		if e == m.N {
			return true
		}
		if j == len(supp[e]) {
			return good(e) && walk(e+1, 0)
		}
		lo, hi := 1, p-1
		if j == 0 {
			hi = 1
		}
		for v := lo; v <= hi; v++ {
			vs[e][supp[e][j]] = v
			if walk(e, j+1) {
				return true
			}
		}
		vs[e][supp[e][j]] = 0
		return false
	}
	if !walk(0, 0) {
		return nil
	}
	return vs
}

// Parity reports whether each circuit of m meets each circuit of M*, a cocircuit of m, in an even number of
// elements.
func Parity(m *matroid.Matroid) bool {
	co := Dual(m).Circuits()
	for _, c := range m.Circuits() {
		for _, d := range co {
			if (c&d).Len()%2 == 1 {
				return false
			}
		}
	}
	return true
}

// BinaryOf returns the matroid N_B of the base b over the field with two elements: the element x of b has the unit
// vector of x, and each other element e has the vector of the set C(e, b) - e.
func BinaryOf(m *matroid.Matroid, b Set) *matroid.Matroid {
	vec := make([]uint32, m.N)
	for e := range m.N {
		if b.Has(e) {
			vec[e] = 1 << uint(e)
		} else if !m.Indep[1<<uint(e)] {
			vec[e] = 0
		} else {
			vec[e] = uint32(Fundamental(m, b, e) &^ (1 << uint(e)))
		}
	}
	return matroid.Binary(vec)
}

// AllBinaryOf reports whether m = N_B for each base B.
func AllBinaryOf(m *matroid.Matroid) bool {
	for _, b := range m.Bases() {
		if !Equal(m, BinaryOf(m, b)) {
			return false
		}
	}
	return true
}

// HasU24 reports whether m has a minor isomorphic to U_{2,4}.
func HasU24(m *matroid.Matroid) bool {
	_, _, ok := FindMinor(m, matroid.Uniform(2, 4))
	return ok
}

// LeastGap returns the least k = |Y \ B| over the pairs of a base B of m and a set Y that is a base of exactly one
// of m and N_B, or 0 if there is no such pair. The proof of Tutte's theorem shows k >= 2.
func LeastGap(m *matroid.Matroid) int {
	least := 0
	r := m.Rank()
	for _, b := range m.Bases() {
		nb := BinaryOf(m, b)
		for y := range m.Indep {
			if Set(y).Len() == r && m.Indep[y] != nb.Indep[y] {
				k := (Set(y) &^ b).Len()
				if least == 0 || k < least {
					least = k
				}
			}
		}
	}
	return least
}

// Related reports whether x = y or some circuit of m contains both x and y.
func Related(m *matroid.Matroid, x, y int) bool {
	if x == y {
		return true
	}
	for _, c := range m.Circuits() {
		if c.Has(x) && c.Has(y) {
			return true
		}
	}
	return false
}

// Components returns the classes of the relation Related, in the order of their least elements. The tests check
// that Related is an equivalence relation, so that the classes are well defined.
func Components(m *matroid.Matroid) []Set {
	var out []Set
	var done Set
	for x := range m.N {
		if done.Has(x) {
			continue
		}
		var k Set
		for y := range m.N {
			if Related(m, x, y) {
				k |= 1 << uint(y)
			}
		}
		out = append(out, k)
		done |= k
	}
	return out
}

// Connected reports whether every two elements of m are related. The empty matroid is connected.
func Connected(m *matroid.Matroid) bool { return len(Components(m)) <= 1 }

// Separator reports whether r(x) + r(E \ x) = r(E).
func Separator(m *matroid.Matroid, x Set) bool {
	return m.Rk[x]+m.Rk[Full(m.N)&^x] == m.Rank()
}

// Sum returns the direct sum of m and n: the elements of m keep their numbers, the element i of n becomes m.N + i,
// and a set is independent when its parts in m and in n are independent.
func Sum(m, n *matroid.Matroid) *matroid.Matroid {
	return must(matroid.New(m.N+n.N, func(s Set) bool {
		return m.Indep[s&Full(m.N)] && n.Indep[s>>uint(m.N)]
	}))
}

// Ingleton returns the two sides of Ingleton's inequality for the sets a, b, c and d:
// r(a) + r(b) + r(c ∪ d) + r(a ∪ b ∪ c) + r(a ∪ b ∪ d) and r(a ∪ b) + r(a ∪ c) + r(a ∪ d) + r(b ∪ c) + r(b ∪ d).
func Ingleton(m *matroid.Matroid, a, b, c, d Set) (left, right int) {
	r := m.Rk
	left = r[a] + r[b] + r[c|d] + r[a|b|c] + r[a|b|d]
	right = r[a|b] + r[a|c] + r[a|d] + r[b|c] + r[b|d]
	return left, right
}

// Complete returns the edges of the complete graph K_n on the vertices 0, ..., n - 1, in the order 01, 02, ..., 12, ...
func Complete(n int) [][2]int {
	var out [][2]int
	for i := range n {
		for j := i + 1; j < n; j++ {
			out = append(out, [2]int{i, j})
		}
	}
	return out
}

// Bipartite returns the edges of K_{a,b}, with the vertices 0, ..., a - 1 on one side and a, ..., a + b - 1 on the
// other.
func Bipartite(a, b int) [][2]int {
	var out [][2]int
	for i := range a {
		for j := range b {
			out = append(out, [2]int{i, a + j})
		}
	}
	return out
}

// Wheel returns the edges of the wheel W_n: the rim edges i(i + 1) first, then the spokes from the hub n to i.
func Wheel(n int) [][2]int {
	var out [][2]int
	for i := range n {
		out = append(out, [2]int{i, (i + 1) % n})
	}
	for i := range n {
		out = append(out, [2]int{n, i})
	}
	return out
}

// GraphComponents returns the number of components of the graph with the vertices 0, ..., nv - 1 and the edges in s.
func GraphComponents(nv int, edges [][2]int, s Set) int {
	parent := make([]int, nv)
	for v := range parent {
		parent[v] = v
	}
	var find func(v int) int
	find = func(v int) int {
		if parent[v] != v {
			parent[v] = find(parent[v])
		}
		return parent[v]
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

// Bonds returns the bonds of the graph: the minimal sets s of edges such that the removal of s raises the number of
// components.
func Bonds(nv int, edges [][2]int) []Set {
	all := Full(len(edges))
	c := GraphComponents(nv, edges, all)
	cut := func(s Set) bool { return GraphComponents(nv, edges, all&^s) > c }
	var out []Set
	for s := Set(1); s <= all; s++ {
		if !cut(s) {
			continue
		}
		minimal := true
		for i := range len(edges) {
			if s.Has(i) && cut(s&^(1<<uint(i))) {
				minimal = false
				break
			}
		}
		if minimal {
			out = append(out, s)
		}
	}
	return out
}

// ContractEdge returns the multigraph G / e. If e is a loop, G / e = G \ e. Otherwise the ends x < y of e become
// the one vertex x, the vertices above y move down by one, e goes, and the other edges keep their order, so that an
// edge parallel to e becomes a loop.
func ContractEdge(nv int, edges [][2]int, e int) (int, [][2]int) {
	x, y := min(edges[e][0], edges[e][1]), max(edges[e][0], edges[e][1])
	move := func(v int) int {
		if x == y {
			return v
		}
		switch {
		case v == y:
			return x
		case v > y:
			return v - 1
		}
		return v
	}
	var out [][2]int
	for i, f := range edges {
		if i != e {
			out = append(out, [2]int{move(f[0]), move(f[1])})
		}
	}
	if x == y {
		return nv, out
	}
	return nv - 1, out
}
