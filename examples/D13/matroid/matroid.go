// Package matroid has the programs of D13 Chapter 8. It stores a matroid on a small ground set by the table of its
// independent sets, one entry for each subset, and computes from the table the rank function, the bases, the circuits
// and the closure, so that the tests can check the laws of each description against each other. It also runs the
// greedy algorithm of Section 8.6, and it counts the matroids with at most four elements, as in Section 8.8.
package matroid

import (
	"cmp"
	"errors"
	"fmt"
	"math/bits"
	"slices"
)

// Set is a set of elements 0, 1, ..., n - 1 of a ground set, stored as bits: element i is bit i.
type Set uint32

// Has reports whether i is in s.
func (s Set) Has(i int) bool { return s>>uint(i)&1 == 1 }

// Len returns the number of elements of s.
func (s Set) Len() int { return bits.OnesCount32(uint32(s)) }

// Matroid is a matroid on the elements 0, 1, ..., N - 1. Indep[s] tells whether the set s is independent, and Rk[s]
// is the rank r(s).
type Matroid struct {
	N     int
	Indep []bool
	Rk    []int
}

// MaxN is the largest ground set that New accepts. The table has 2^N entries.
const MaxN = 20

// New builds the matroid on N = n elements whose independent sets are the sets s with indep(s). It returns an error
// if the family breaks (I1), (I2) or (I3).
func New(n int, indep func(Set) bool) (*Matroid, error) {
	if n < 0 || n > MaxN {
		return nil, fmt.Errorf("matroid: %d elements is out of range", n)
	}
	m := &Matroid{N: n, Indep: make([]bool, 1<<n), Rk: make([]int, 1<<n)}
	for s := range m.Indep {
		m.Indep[s] = indep(Set(s))
	}
	if err := Laws(n, m.Indep); err != nil {
		return nil, err
	}
	// The rank of a dependent set s is the largest rank of s minus one element, since a largest independent subset
	// of s misses some element of s.
	for s := range m.Rk {
		if m.Indep[s] {
			m.Rk[s] = Set(s).Len()
			continue
		}
		for i := range n {
			if Set(s).Has(i) {
				m.Rk[s] = max(m.Rk[s], m.Rk[s&^(1<<i)])
			}
		}
	}
	return m, nil
}

// Laws checks (I1), (I2) and (I3) for the family whose members are the sets s with indep[s], on n elements.
func Laws(n int, indep []bool) error {
	if !indep[0] {
		return errors.New("matroid: (I1) fails, the empty set is not independent")
	}
	for s := range indep {
		if !indep[s] {
			continue
		}
		for i := range n {
			if Set(s).Has(i) && !indep[s&^(1<<i)] {
				return fmt.Errorf("matroid: (I2) fails, %b is independent but %b is not", s, s&^(1<<i))
			}
		}
	}
	for i := range indep {
		if !indep[i] {
			continue
		}
		for j := range indep {
			if !indep[j] || Set(i).Len() >= Set(j).Len() {
				continue
			}
			ok := false
			for e := range n {
				if Set(j).Has(e) && !Set(i).Has(e) && indep[i|1<<e] {
					ok = true
					break
				}
			}
			if !ok {
				return fmt.Errorf("matroid: (I3) fails for I = %b and J = %b", i, j)
			}
		}
	}
	return nil
}

// Rank returns r(M), the rank of the whole ground set.
func (m *Matroid) Rank() int { return m.Rk[len(m.Rk)-1] }

// Bases returns the bases, the independent sets with r(M) elements.
func (m *Matroid) Bases() []Set {
	var out []Set
	for s, ok := range m.Indep {
		if ok && Set(s).Len() == m.Rank() {
			out = append(out, Set(s))
		}
	}
	return out
}

// Circuits returns the circuits, the dependent sets all of whose proper subsets are independent. It is enough to
// remove one element at a time, by (I2).
func (m *Matroid) Circuits() []Set {
	var out []Set
	for s, ok := range m.Indep {
		if ok {
			continue
		}
		minimal := true
		for i := range m.N {
			if Set(s).Has(i) && !m.Indep[s&^(1<<i)] {
				minimal = false
				break
			}
		}
		if minimal {
			out = append(out, Set(s))
		}
	}
	return out
}

// Closure returns cl(a), the set of the elements e with r(a + e) = r(a).
func (m *Matroid) Closure(a Set) Set {
	var c Set
	for e := range m.N {
		if m.Rk[a|1<<e] == m.Rk[a] {
			c |= 1 << e
		}
	}
	return c
}

// Uniform returns the uniform matroid U_{k,n}, whose independent sets are the sets with at most k elements.
func Uniform(k, n int) *Matroid {
	m, err := New(n, func(s Set) bool { return s.Len() <= k })
	if err != nil {
		panic(err)
	}
	return m
}

// Sparse returns the matroid of lem:mtd-sparse on n elements: the independent sets are the sets with
// fewer than r elements and the sets with r elements that are not in h. It returns an error if two members of h
// share more than r - 2 elements and the family is not a matroid.
func Sparse(n, r int, h []Set) (*Matroid, error) {
	return New(n, func(s Set) bool { return s.Len() < r || s.Len() == r && !slices.Contains(h, s) })
}

// Vamos returns the Vámos matroid V_8. The elements a, a', b, b', c, c', d, d' are 0, 1, ..., 7.
func Vamos() *Matroid {
	const a, b, c, d = 0b11, 0b11 << 2, 0b11 << 4, 0b11 << 6
	m, err := Sparse(8, 4, []Set{a | b, a | c, a | d, b | c, b | d})
	if err != nil {
		panic(err)
	}
	return m
}

// Binary returns the vector matroid over the field with two elements of the vectors vec[0], ..., vec[n - 1], each a
// vector of bits. A set is independent when no nonempty part of it sums to zero.
func Binary(vec []uint32) *Matroid {
	m, err := New(len(vec), func(s Set) bool {
		for t := s; t != 0; t = (t - 1) & s { // each nonempty subset t of s
			var sum uint32
			for i, v := range vec {
				if t.Has(i) {
					sum ^= v
				}
			}
			if sum == 0 {
				return false
			}
		}
		return true
	})
	if err != nil {
		panic(err)
	}
	return m
}

// Graphic returns the cycle matroid M(G) of the graph with vertices 0, ..., nv - 1 and the given edges. A set of
// edges is independent when it is a forest.
func Graphic(nv int, edges [][2]int) *Matroid {
	m, err := New(len(edges), func(s Set) bool { return isForest(nv, edges, s) })
	if err != nil {
		panic(err)
	}
	return m
}

// isForest reports whether the edges in s form a forest, with a union-find over the vertices.
func isForest(nv int, edges [][2]int, s Set) bool {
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
	for i, e := range edges {
		if !s.Has(i) {
			continue
		}
		x, y := find(e[0]), find(e[1])
		if x == y {
			return false
		}
		parent[x] = y
	}
	return true
}

// Greedy runs the greedy algorithm of Section 8.6 (alg:mtd-greedy) on the family with the membership test indep, over
// the elements 0, ..., n - 1 with the weights w. Elements of equal weight are met in the order of their numbers.
func Greedy(n int, indep func(Set) bool, w []float64) Set {
	// region greedy
	order := make([]int, n)
	for i := range order {
		order[i] = i
	}
	slices.SortStableFunc(order, func(i, j int) int { return cmp.Compare(w[j], w[i]) })
	var x Set
	for _, e := range order {
		if indep(x | 1<<e) {
			x |= 1 << e
		}
	}
	return x
	// endregion
}

// Weight returns w(s), the sum of the weights of the elements of s.
func Weight(w []float64, s Set) float64 {
	t := 0.0
	for i, wi := range w {
		if s.Has(i) {
			t += wi
		}
	}
	return t
}

// Family is a family of subsets of {0, ..., n - 1} for n <= 4, stored as bits: the set s is a member when bit s is 1.
type Family uint64

// table returns the family f on n elements as a table of 2^n entries.
func (f Family) table(n int) []bool {
	t := make([]bool, 1<<n)
	for s := range t {
		t[s] = f>>uint(s)&1 == 1
	}
	return t
}

// AllMatroids returns, in increasing order, all families on {0, ..., n - 1} with (I1), (I2) and (I3), for 0 <= n <= 4.
// It tests all 2^(2^n) families.
func AllMatroids(n int) []Family {
	if n < 0 || n > 4 {
		panic("matroid: AllMatroids needs 0 <= n <= 4")
	}
	var out []Family
	for f := Family(0); f < 1<<(1<<n); f++ {
		if f&1 == 1 && Laws(n, f.table(n)) == nil {
			out = append(out, f)
		}
	}
	return out
}

// permute returns the family whose members are the images of the members of f under the permutation p.
func permute(f Family, p []int) Family {
	var g Family
	for s := range 1 << len(p) {
		if f>>uint(s)&1 == 0 {
			continue
		}
		var t Set
		for i, pi := range p {
			if Set(s).Has(i) {
				t |= 1 << pi
			}
		}
		g |= 1 << t
	}
	return g
}

// permutations returns the n! permutations of {0, ..., n - 1}.
func permutations(n int) [][]int {
	if n == 0 {
		return [][]int{{}}
	}
	var out [][]int
	for _, p := range permutations(n - 1) {
		for k := 0; k <= len(p); k++ {
			q := append(append(append([]int{}, p[:k]...), n-1), p[k:]...)
			out = append(out, q)
		}
	}
	return out
}

// Canonical returns the least family among the images of f under the n! permutations of {0, ..., n - 1}. Two
// families are isomorphic exactly when their canonical forms are equal.
func Canonical(n int, f Family) Family {
	best := f
	for _, p := range permutations(n) {
		best = min(best, permute(f, p))
	}
	return best
}

// IsoClasses returns, in increasing order, the canonical forms of the matroids on {0, ..., n - 1}, one for each class
// of isomorphic matroids, for 0 <= n <= 4.
func IsoClasses(n int) []Family {
	var out []Family
	for _, f := range AllMatroids(n) {
		out = append(out, Canonical(n, f))
	}
	slices.Sort(out)
	return slices.Compact(out)
}

// FamilyRank returns the largest size of a member of the family f.
func FamilyRank(f Family) int {
	r := 0
	for s := range 64 {
		if f>>uint(s)&1 == 1 {
			r = max(r, Set(s).Len())
		}
	}
	return r
}
