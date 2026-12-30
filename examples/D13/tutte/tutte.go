// Package tutte has the programs of D13 Chapter 11. It computes the Tutte polynomial T(M; x, y) of a matroid in three
// ways: by the sum over all subsets, by deletion and contraction, and by the activities of the bases. It also
// evaluates the polynomial, counts acyclic orientations and nowhere-zero flows of multigraphs, computes the
// reliability polynomial, and works with linear codes over the field with p elements, so that the tests can check
// each theorem of the chapter on small graphs and matroids.
package tutte

import (
	"fmt"
	"slices"
	"strings"

	"github.com/tamnd/math3-handbook/examples/D13/matroid"
)

// Set is a set of elements of a ground set, element i as bit i.
type Set = matroid.Set

// Full returns the ground set {0, ..., n - 1}.
func Full(n int) Set { return Set(1)<<uint(n) - 1 }

// Poly is a polynomial in x and y with integer coefficients: the coefficient of x^i y^j is P[i][j]. Missing entries
// are 0.
type Poly [][]int64

// newPoly returns the zero polynomial with room for the degrees up to dx in x and dy in y.
func newPoly(dx, dy int) Poly {
	p := make(Poly, dx+1)
	for i := range p {
		p[i] = make([]int64, dy+1)
	}
	return p
}

// Coeff returns the coefficient of x^i y^j.
func (p Poly) Coeff(i, j int) int64 {
	if i < 0 || j < 0 || i >= len(p) || j >= len(p[i]) {
		return 0
	}
	return p[i][j]
}

// Equal reports whether p and q have the same coefficients.
func (p Poly) Equal(q Poly) bool {
	n := max(len(p), len(q))
	for i := range n {
		for j := range max(len(p.row(i)), len(q.row(i))) {
			if p.Coeff(i, j) != q.Coeff(i, j) {
				return false
			}
		}
	}
	return true
}

func (p Poly) row(i int) []int64 {
	if i < len(p) {
		return p[i]
	}
	return nil
}

// Eval returns the value of p at (x, y).
func (p Poly) Eval(x, y int64) int64 {
	var s, xi int64 = 0, 1
	for i := range p {
		var yj int64 = 1
		for j := range p[i] {
			s += p[i][j] * xi * yj
			yj *= y
		}
		xi *= x
	}
	return s
}

// String writes p with the terms in the order of falling powers of x, and for the same power of x in the order of
// rising powers of y, as x^3 + 3x^2 + 2x + 4xy + 2y + 3y^2 + y^3.
func (p Poly) String() string {
	var b strings.Builder
	for i := len(p) - 1; i >= 0; i-- {
		for j := range p[i] {
			c := p[i][j]
			if c == 0 {
				continue
			}
			if b.Len() > 0 {
				if c < 0 {
					b.WriteString(" - ")
					c = -c
				} else {
					b.WriteString(" + ")
				}
			} else if c < 0 {
				b.WriteString("-")
				c = -c
			}
			mono := ""
			if i > 0 {
				mono += "x"
				if i > 1 {
					mono += fmt.Sprintf("^%d", i)
				}
			}
			if j > 0 {
				mono += "y"
				if j > 1 {
					mono += fmt.Sprintf("^%d", j)
				}
			}
			if c != 1 || mono == "" {
				b.WriteString(fmt.Sprint(c))
			}
			b.WriteString(mono)
		}
	}
	if b.Len() == 0 {
		return "0"
	}
	return b.String()
}

// binom returns the binomial coefficient C(n, k).
func binom(n, k int) int64 {
	if k < 0 || k > n {
		return 0
	}
	var c int64 = 1
	for i := range k {
		c = c * int64(n-i) / int64(i+1)
	}
	return c
}

// RankCounts returns the table N with N[i][j] the number of sets A with r(E) - r(A) = i and |A| - r(A) = j. The rank
// generating polynomial is the sum of N[i][j] u^i v^j.
func RankCounts(m *matroid.Matroid) [][]int64 {
	r := m.Rank()
	n := newPoly(r, m.N-r)
	for a := range m.Rk {
		s := Set(a)
		n[r-m.Rk[a]][s.Len()-m.Rk[a]]++
	}
	return n
}

// region subsets
// BySubsets returns T(M; x, y), the sum over all A of (x - 1)^(r(E) - r(A)) (y - 1)^(|A| - r(A)), with each power
// expanded by the binomial theorem.
func BySubsets(m *matroid.Matroid) Poly {
	n := RankCounts(m)
	t := newPoly(len(n)-1, len(n[0])-1)
	for i := range n {
		for j := range n[i] {
			for a := 0; a <= i; a++ {
				for b := 0; b <= j; b++ {
					sign := int64(1 - 2*((i-a+j-b)%2))
					t[a][b] += sign * n[i][j] * binom(i, a) * binom(j, b)
				}
			}
		}
	}
	return t
}

// endregion

// minor is the minor M / c \ d of the matroid m, with the rank r(A ∪ c) - r(c) on the sets A of the elements left.
type minor struct {
	m    *matroid.Matroid
	c, d Set
}

func (q minor) rest() Set         { return Full(q.m.N) &^ (q.c | q.d) }
func (q minor) rank(a Set) int    { return q.m.Rk[a|q.c] - q.m.Rk[q.c] }
func (q minor) isLoop(e int) bool { return q.rank(1<<uint(e)) == 0 }
func (q minor) isColoop(e int) bool {
	s := q.rest()
	return q.rank(s&^(1<<uint(e))) < q.rank(s)
}

// region recursion
// ByRecursion returns T(M; x, y) by the recursion of Section 11.3. The function
// pick chooses the element to remove from the set of the elements that are left;
// nil means the least element. A loop gives the factor y, a coloop the factor x,
// and any other element e gives T(M \ e) + T(M / e). The empty matroid gives 1.
func ByRecursion(m *matroid.Matroid, pick func(rest Set) int) Poly {
	if pick == nil {
		pick = func(rest Set) int { return least(rest) }
	}
	return recurse(minor{m, 0, 0}, pick)
}

func recurse(q minor, pick func(Set) int) Poly {
	s := q.rest()
	if s == 0 {
		return Poly{{1}}
	}
	e := pick(s)
	bit := Set(1) << uint(e)
	switch {
	case q.isLoop(e):
		return shift(recurse(minor{q.m, q.c, q.d | bit}, pick), 0, 1)
	case q.isColoop(e):
		return shift(recurse(minor{q.m, q.c | bit, q.d}, pick), 1, 0)
	}
	del := recurse(minor{q.m, q.c, q.d | bit}, pick)
	con := recurse(minor{q.m, q.c | bit, q.d}, pick)
	return add(del, con)
}

// endregion

func least(s Set) int {
	for i := 0; ; i++ {
		if s.Has(i) {
			return i
		}
	}
}

// shift returns x^a y^b p.
func shift(p Poly, a, b int) Poly {
	q := newPoly(len(p)-1+a, maxLen(p)-1+b)
	for i := range p {
		for j := range p[i] {
			q[i+a][j+b] = p[i][j]
		}
	}
	return q
}

func maxLen(p Poly) int {
	l := 0
	for _, row := range p {
		l = max(l, len(row))
	}
	return l
}

func add(p, q Poly) Poly {
	s := newPoly(max(len(p), len(q))-1, max(maxLen(p), maxLen(q))-1)
	for i := range s {
		for j := range s[i] {
			s[i][j] = p.Coeff(i, j) + q.Coeff(i, j)
		}
	}
	return s
}

// region activities
// Activity returns the numbers of internally and externally active elements of the base b, for the order in which
// pos[e] is the place of the element e. An element e of b is internally active when it is the least element of its
// fundamental cocircuit C*(e, b); an element e outside b is externally active when it is the least element of its
// fundamental circuit C(e, b).
func Activity(m *matroid.Matroid, pos []int, b Set) (in, ex int) {
	for e := range m.N {
		if b.Has(e) && leastIn(pos, e, Cocircuit(m, b, e)) {
			in++
		}
		if !b.Has(e) && leastIn(pos, e, Circuit(m, b, e)) {
			ex++
		}
	}
	return in, ex
}

// ByActivities returns the sum of x^i(B) y^e(B) over all bases B, where i(B) and e(B) count the internally and
// externally active elements of B for the order pos.
func ByActivities(m *matroid.Matroid, pos []int) Poly {
	r := m.Rank()
	t := newPoly(r, m.N-r)
	for _, b := range m.Bases() {
		in, ex := Activity(m, pos, b)
		t[in][ex]++
	}
	return t
}

// Interval returns the ends of the interval [B \ IA(B), B ∪ EA(B)] of the base b, where IA(B) and EA(B) are the sets
// of the internally and externally active elements.
func Interval(m *matroid.Matroid, pos []int, b Set) (lo, hi Set) {
	lo, hi = b, b
	for e := range m.N {
		if b.Has(e) && leastIn(pos, e, Cocircuit(m, b, e)) {
			lo &^= 1 << uint(e)
		}
		if !b.Has(e) && leastIn(pos, e, Circuit(m, b, e)) {
			hi |= 1 << uint(e)
		}
	}
	return lo, hi
}

// endregion

// Circuit returns C(e, b) for a base b and an element e outside b: e and the elements f of b for which
// (b \ f) ∪ e is a base. For a loop it is {e}.
func Circuit(m *matroid.Matroid, b Set, e int) Set {
	c := Set(1) << uint(e)
	for f := range m.N {
		if b.Has(f) && m.Indep[b&^(1<<uint(f))|1<<uint(e)] {
			c |= 1 << uint(f)
		}
	}
	return c
}

// Cocircuit returns C*(e, b) for a base b and an element e of b: e and the elements f outside b for which
// (b \ e) ∪ f is a base. For a coloop it is {e}.
func Cocircuit(m *matroid.Matroid, b Set, e int) Set {
	c := Set(1) << uint(e)
	for f := range m.N {
		if !b.Has(f) && m.Indep[b&^(1<<uint(e))|1<<uint(f)] {
			c |= 1 << uint(f)
		}
	}
	return c
}

// leastIn reports whether e is the element of c with the smallest place.
func leastIn(pos []int, e int, c Set) bool {
	for f := range len(pos) {
		if c.Has(f) && pos[f] < pos[e] {
			return false
		}
	}
	return true
}

// Identity returns the order 0 < 1 < ... < n - 1 as a table of places.
func Identity(n int) []int {
	pos := make([]int, n)
	for i := range pos {
		pos[i] = i
	}
	return pos
}

// Places turns a list of the elements, from the least to the greatest, into the table of places.
func Places(order []int) []int {
	pos := make([]int, len(order))
	for k, e := range order {
		pos[e] = k
	}
	return pos
}

// Independent returns the number of independent sets of m.
func Independent(m *matroid.Matroid) int64 {
	return int64(len(slices.DeleteFunc(slices.Clone(m.Indep), func(b bool) bool { return !b })))
}

// Spanning returns the number of sets A with r(A) = r(E).
func Spanning(m *matroid.Matroid) int64 {
	var c int64
	for _, r := range m.Rk {
		if r == m.Rank() {
			c++
		}
	}
	return c
}
