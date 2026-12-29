// Package lattice has the programs of D13 Chapter 4. It stores a finite lattice by its order, computes the tables of
// join and meet, and tests the distributive, modular and semimodular laws. It searches for the sublattices N_5 and
// M_3, lists all lattices with a given number of elements up to isomorphism, and builds the sublattice that three
// elements generate in a distributive lattice. The tests check the theorems of the chapter on every lattice with at
// most seven elements.
package lattice

import (
	"errors"
	"math/big"
)

// Lattice is a finite lattice on the elements 0, 1, ..., N - 1. Leq[x][y] reports whether x <= y.
type Lattice struct {
	N        int
	Leq      [][]bool
	join     [][]int
	meet     [][]int
	bot, top int
}

// New builds the lattice with the order leq. It returns an error if leq is not a partial order, or if two elements
// have no least upper bound or no greatest lower bound.
func New(leq [][]bool) (*Lattice, error) {
	n := len(leq)
	if n == 0 {
		return nil, errors.New("lattice: a lattice has at least one element")
	}
	for x := range n {
		if !leq[x][x] {
			return nil, errors.New("lattice: the order is not reflexive")
		}
		for y := range n {
			if x != y && leq[x][y] && leq[y][x] {
				return nil, errors.New("lattice: the order is not antisymmetric")
			}
			for z := range n {
				if leq[x][y] && leq[y][z] && !leq[x][z] {
					return nil, errors.New("lattice: the order is not transitive")
				}
			}
		}
	}
	l := &Lattice{N: n, Leq: leq, join: make([][]int, n), meet: make([][]int, n)}
	for x := range n {
		l.join[x] = make([]int, n)
		l.meet[x] = make([]int, n)
		for y := range n {
			// The join is the upper bound of x and y that is below every upper bound.
			j, m := -1, -1
			for u := range n {
				if leq[x][u] && leq[y][u] && l.below(u, func(v int) bool { return leq[x][v] && leq[y][v] }) {
					j = u
				}
				if leq[u][x] && leq[u][y] && l.above(u, func(v int) bool { return leq[v][x] && leq[v][y] }) {
					m = u
				}
			}
			if j < 0 || m < 0 {
				return nil, errors.New("lattice: two elements have no join or no meet")
			}
			l.join[x][y], l.meet[x][y] = j, m
		}
	}
	l.bot, l.top = 0, 0
	for x := range n {
		l.bot = l.meet[l.bot][x]
		l.top = l.join[l.top][x]
	}
	return l, nil
}

// below reports whether u <= v for each v with p(v).
func (l *Lattice) below(u int, p func(int) bool) bool {
	for v := range l.N {
		if p(v) && !l.Leq[u][v] {
			return false
		}
	}
	return true
}

// above reports whether v <= u for each v with p(v).
func (l *Lattice) above(u int, p func(int) bool) bool {
	for v := range l.N {
		if p(v) && !l.Leq[v][u] {
			return false
		}
	}
	return true
}

// FromRelation builds the lattice on n elements whose order is the reflexive and transitive closure of less.
func FromRelation(n int, less func(x, y int) bool) (*Lattice, error) {
	leq := make([][]bool, n)
	for x := range n {
		leq[x] = make([]bool, n)
		for y := range n {
			leq[x][y] = x == y || less(x, y)
		}
	}
	for k := range n {
		for x := range n {
			for y := range n {
				if leq[x][k] && leq[k][y] {
					leq[x][y] = true
				}
			}
		}
	}
	return New(leq)
}

// Join returns x ∨ y.
func (l *Lattice) Join(x, y int) int { return l.join[x][y] }

// Meet returns x ∧ y.
func (l *Lattice) Meet(x, y int) int { return l.meet[x][y] }

// Bottom returns the least element.
func (l *Lattice) Bottom() int { return l.bot }

// Top returns the greatest element.
func (l *Lattice) Top() int { return l.top }

// Covers reports whether y covers x: x < y and no element lies strictly between them.
func (l *Lattice) Covers(x, y int) bool {
	if x == y || !l.Leq[x][y] {
		return false
	}
	for z := range l.N {
		if z != x && z != y && l.Leq[x][z] && l.Leq[z][y] {
			return false
		}
	}
	return true
}

// Dual returns the lattice with the reverse order. Join and meet change places.
func (l *Lattice) Dual() *Lattice {
	leq := make([][]bool, l.N)
	for x := range l.N {
		leq[x] = make([]bool, l.N)
		for y := range l.N {
			leq[x][y] = l.Leq[y][x]
		}
	}
	d, _ := New(leq)
	return d
}

// IsDistributive reports whether x ∧ (y ∨ z) = (x ∧ y) ∨ (x ∧ z) for all x, y, z.
func (l *Lattice) IsDistributive() bool {
	for x := range l.N {
		for y := range l.N {
			for z := range l.N {
				if l.meet[x][l.join[y][z]] != l.join[l.meet[x][y]][l.meet[x][z]] {
					return false
				}
			}
		}
	}
	return true
}

// IsModular reports whether x ∨ (y ∧ z) = (x ∨ y) ∧ z for all x, y, z with x <= z.
func (l *Lattice) IsModular() bool {
	for x := range l.N {
		for z := range l.N {
			if !l.Leq[x][z] {
				continue
			}
			for y := range l.N {
				if l.join[x][l.meet[y][z]] != l.meet[l.join[x][y]][z] {
					return false
				}
			}
		}
	}
	return true
}

// IsSemimodular reports whether the cover condition holds: if x covers x ∧ y, then x ∨ y covers y.
func (l *Lattice) IsSemimodular() bool {
	for x := range l.N {
		for y := range l.N {
			if l.Covers(l.meet[x][y], x) && !l.Covers(y, l.join[x][y]) {
				return false
			}
		}
	}
	return true
}

// Rank returns the rank function and true if the lattice is graded: every maximal chain of each interval [0, x]
// has the same length rank[x]. Otherwise it returns false.
func (l *Lattice) Rank() ([]int, bool) {
	// longest and shortest chains from the bottom, in an order that lists x after every element below x
	order := l.linear()
	lo, hi := make([]int, l.N), make([]int, l.N)
	for _, x := range order {
		if x == l.bot {
			continue
		}
		lo[x], hi[x] = l.N, -1
		for y := range l.N {
			if l.Covers(y, x) {
				lo[x] = min(lo[x], lo[y]+1)
				hi[x] = max(hi[x], hi[y]+1)
			}
		}
	}
	for x := range l.N {
		if lo[x] != hi[x] {
			return nil, false
		}
	}
	return hi, true
}

// linear returns the elements in an order in which x comes after every element below x.
func (l *Lattice) linear() []int {
	out := make([]int, 0, l.N)
	done := make([]bool, l.N)
	for len(out) < l.N {
		for x := range l.N {
			if done[x] {
				continue
			}
			ready := true
			for y := range l.N {
				if y != x && l.Leq[y][x] && !done[y] {
					ready = false
				}
			}
			if ready {
				done[x] = true
				out = append(out, x)
			}
		}
	}
	return out
}

// FindN5 returns a, b, c with a < c, a ∧ b = c ∧ b and a ∨ b = c ∨ b. Then a ∧ b, a, b, c, a ∨ b are five
// different elements that form a sublattice N_5. The last value is false if there is no such sublattice.
func (l *Lattice) FindN5() (a, b, c int, ok bool) {
	// region n5
	for a = range l.N {
		for c = range l.N {
			if a == c || !l.Leq[a][c] {
				continue
			}
			for b = range l.N {
				if l.meet[a][b] == l.meet[c][b] && l.join[a][b] == l.join[c][b] {
					return a, b, c, true
				}
			}
		}
	}
	// endregion
	return 0, 0, 0, false
}

// FindM3 returns three different elements x, y, z whose pairwise meets are equal and whose pairwise joins are equal.
// With the meet and the join they form a sublattice M_3. The last value is false if there is no such sublattice.
func (l *Lattice) FindM3() (x, y, z int, ok bool) {
	for x = range l.N {
		for y = x + 1; y < l.N; y++ {
			for z = y + 1; z < l.N; z++ {
				m, j := l.meet[x][y], l.join[x][y]
				if l.meet[y][z] == m && l.meet[x][z] == m && l.join[y][z] == j && l.join[x][z] == j {
					return x, y, z, true
				}
			}
		}
	}
	return 0, 0, 0, false
}

// JoinIrreducible returns the elements that cover exactly one element.
func (l *Lattice) JoinIrreducible() []int {
	var out []int
	for x := range l.N {
		c := 0
		for y := range l.N {
			if l.Covers(y, x) {
				c++
			}
		}
		if c == 1 {
			out = append(out, x)
		}
	}
	return out
}

// MeetIrreducible returns the elements that are covered by exactly one element.
func (l *Lattice) MeetIrreducible() []int {
	var out []int
	for x := range l.N {
		c := 0
		for y := range l.N {
			if l.Covers(x, y) {
				c++
			}
		}
		if c == 1 {
			out = append(out, x)
		}
	}
	return out
}

// Atoms returns the elements that cover the bottom.
func (l *Lattice) Atoms() []int {
	var out []int
	for x := range l.N {
		if l.Covers(l.bot, x) {
			out = append(out, x)
		}
	}
	return out
}

// IsAtomistic reports whether each element is the join of the atoms below it.
func (l *Lattice) IsAtomistic() bool {
	atoms := l.Atoms()
	for x := range l.N {
		s := l.bot
		for _, a := range atoms {
			if l.Leq[a][x] {
				s = l.join[s][a]
			}
		}
		if s != x {
			return false
		}
	}
	return true
}

// Complements returns the elements y with x ∧ y = 0 and x ∨ y = 1.
func (l *Lattice) Complements(x int) []int {
	var out []int
	for y := range l.N {
		if l.meet[x][y] == l.bot && l.join[x][y] == l.top {
			out = append(out, y)
		}
	}
	return out
}

// IsComplemented reports whether each element has a complement.
func (l *Lattice) IsComplemented() bool {
	for x := range l.N {
		if len(l.Complements(x)) == 0 {
			return false
		}
	}
	return true
}

// Decompositions returns the irredundant decompositions of x: the sets S of join-irreducible elements with
// join x such that no element of S can be left out. A set is a bit mask over the slice JoinIrreducible().
func (l *Lattice) Decompositions(x int) []uint {
	ji := l.JoinIrreducible()
	joinOf := func(s uint) int {
		v := l.bot
		for i, j := range ji {
			if s>>uint(i)&1 == 1 {
				v = l.join[v][j]
			}
		}
		return v
	}
	var out []uint
	for s := uint(0); s < 1<<uint(len(ji)); s++ {
		if joinOf(s) != x {
			continue
		}
		ok := true
		for i := range ji {
			if s>>uint(i)&1 == 1 && joinOf(s&^(1<<uint(i))) == x {
				ok = false
			}
		}
		if ok {
			out = append(out, s)
		}
	}
	return out
}

// IncidenceRank returns the rank over the rationals of the matrix with rows J ∪ {0} and columns M ∪ {1} and the
// entry 1 when the row element is below the column element. J and M are the join- and meet-irreducible elements.
func (l *Lattice) IncidenceRank() int {
	rows := append([]int{l.bot}, l.JoinIrreducible()...)
	cols := append([]int{l.top}, l.MeetIrreducible()...)
	a := make([][]*big.Rat, len(rows))
	for i, r := range rows {
		a[i] = make([]*big.Rat, len(cols))
		for k, c := range cols {
			v := int64(0)
			if l.Leq[r][c] {
				v = 1
			}
			a[i][k] = big.NewRat(v, 1)
		}
	}
	return rank(a)
}

// rank returns the rank of a by Gauss elimination over the rationals. It changes a.
func rank(a [][]*big.Rat) int {
	r := 0
	for c := 0; r < len(a) && len(a) > 0 && c < len(a[0]); c++ {
		p := -1
		for i := r; i < len(a); i++ {
			if a[i][c].Sign() != 0 {
				p = i
				break
			}
		}
		if p < 0 {
			continue
		}
		a[r], a[p] = a[p], a[r]
		for i := range a {
			if i == r || a[i][c].Sign() == 0 {
				continue
			}
			f := new(big.Rat).Quo(a[i][c], a[r][c])
			for k := c; k < len(a[i]); k++ {
				a[i][k].Sub(a[i][k], new(big.Rat).Mul(f, a[r][k]))
			}
		}
		r++
	}
	return r
}

// All returns the lattices with n elements, one of each isomorphism type. Element 0 is the bottom, element n - 1 is
// the top, and the n - 2 elements between them carry an order in which x < y only if x < y as numbers. Each finite
// order has such a numbering, so the search misses no type. Two orders of one type are found by trying every
// numbering of the middle elements.
func All(n int) []*Lattice {
	if n <= 2 {
		l, _ := FromRelation(n, func(x, y int) bool { return x < y })
		return []*Lattice{l}
	}
	m := n - 2
	var pairs [][2]int
	for x := range m {
		for y := x + 1; y < m; y++ {
			pairs = append(pairs, [2]int{x, y})
		}
	}
	seen := map[string]bool{}
	var out []*Lattice
	perms := permutations(m)
	for mask := 0; mask < 1<<len(pairs); mask++ {
		less := make([][]bool, m)
		for x := range m {
			less[x] = make([]bool, m)
		}
		for i, p := range pairs {
			if mask>>i&1 == 1 {
				less[p[0]][p[1]] = true
			}
		}
		if !transitive(less) {
			continue
		}
		l, err := FromRelation(n, func(x, y int) bool {
			switch {
			case x == 0:
				return y != 0
			case y == n-1:
				return x != n-1
			case x == n-1 || y == 0:
				return false
			}
			return less[x-1][y-1]
		})
		if err != nil {
			continue
		}
		key := canonical(less, perms)
		if !seen[key] {
			seen[key] = true
			out = append(out, l)
		}
	}
	return out
}

func transitive(less [][]bool) bool {
	m := len(less)
	for x := range m {
		for y := range m {
			for z := range m {
				if less[x][y] && less[y][z] && !less[x][z] {
					return false
				}
			}
		}
	}
	return true
}

// canonical returns the least code of the order over all numberings of its elements.
func canonical(less [][]bool, perms [][]int) string {
	m := len(less)
	best := ""
	code := make([]byte, m*m)
	for _, p := range perms {
		for x := range m {
			for y := range m {
				code[x*m+y] = '0'
				if less[p[x]][p[y]] {
					code[x*m+y] = '1'
				}
			}
		}
		if s := string(code); best == "" || s < best {
			best = s
		}
	}
	return best
}

func permutations(m int) [][]int {
	if m == 0 {
		return [][]int{{}}
	}
	var out [][]int
	for _, p := range permutations(m - 1) {
		for i := 0; i <= len(p); i++ {
			q := make([]int, 0, m)
			q = append(q, p[:i]...)
			q = append(q, m-1)
			q = append(q, p[i:]...)
			out = append(out, q)
		}
	}
	return out
}

// Divisors returns the divisors of n ordered by divisibility, and the divisors themselves.
func Divisors(n int) (*Lattice, []int) {
	var d []int
	for k := 1; k <= n; k++ {
		if n%k == 0 {
			d = append(d, k)
		}
	}
	l, _ := FromRelation(len(d), func(x, y int) bool { return d[y]%d[x] == 0 })
	return l, d
}

// Partitions returns the lattice of the set partitions of {0, ..., n-1}, ordered by refinement, and the partitions
// as block labels: p[i][k] is the block of k in partition i, with blocks numbered in the order of first appearance.
func Partitions(n int) (*Lattice, [][]int) {
	var ps [][]int
	var grow func(p []int, k, nb int)
	grow = func(p []int, k, nb int) {
		if k == n {
			ps = append(ps, append([]int(nil), p...))
			return
		}
		for b := 0; b <= nb; b++ {
			p[k] = b
			grow(p, k+1, max(nb, b+1))
		}
	}
	grow(make([]int, n), 0, 0)
	// p <= q when each block of p lies in a block of q
	l, _ := FromRelation(len(ps), func(x, y int) bool {
		if x == y {
			return false
		}
		for i := range n {
			for k := range n {
				if ps[x][i] == ps[x][k] && ps[y][i] != ps[y][k] {
					return false
				}
			}
		}
		return true
	})
	return l, ps
}

// Subspaces returns the lattice of the subspaces of the vector space F_2^d, ordered by inclusion. A subspace is
// stored as the bit mask of its vectors, with the vector v as bit v.
func Subspaces(d int) (*Lattice, []uint64) {
	var subs []uint64
	for mask := uint64(1); mask < 1<<(1<<uint(d)); mask++ {
		if mask&1 == 0 {
			continue
		}
		closed := true
		for u := range 1 << uint(d) {
			for v := range 1 << uint(d) {
				if mask>>uint(u)&1 == 1 && mask>>uint(v)&1 == 1 && mask>>uint(u^v)&1 == 0 {
					closed = false
				}
			}
		}
		if closed {
			subs = append(subs, mask)
		}
	}
	l, _ := FromRelation(len(subs), func(x, y int) bool { return x != y && subs[x]&^subs[y] == 0 })
	return l, subs
}

// Generated returns the sublattice that the elements gens generate: the least set that holds them and is closed
// under join and meet.
func (l *Lattice) Generated(gens ...int) []int {
	in := make([]bool, l.N)
	list := []int{}
	for _, g := range gens {
		if !in[g] {
			in[g] = true
			list = append(list, g)
		}
	}
	// region generate
	for i := 0; i < len(list); i++ {
		for k := 0; k <= i; k++ {
			for _, v := range []int{l.join[list[i]][list[k]], l.meet[list[i]][list[k]]} {
				if !in[v] {
					in[v] = true
					list = append(list, v)
				}
			}
		}
	}
	// endregion
	return list
}

// UpSets returns the distributive lattice of the up-sets of the cube {0, 1}^3, ordered by inclusion, and the three
// up-sets X_i = {v : v_i = 1}. An up-set is stored as a bit mask over the 8 vectors.
func UpSets() (*Lattice, []uint, [3]int) {
	var ups []uint
	for mask := uint(0); mask < 256; mask++ {
		ok := true
		for v := range 8 {
			for w := range 8 {
				if v&w == v && mask>>uint(v)&1 == 1 && mask>>uint(w)&1 == 0 {
					ok = false
				}
			}
		}
		if ok {
			ups = append(ups, mask)
		}
	}
	l, _ := FromRelation(len(ups), func(x, y int) bool { return x != y && ups[x]&^ups[y] == 0 })
	var gens [3]int
	for i := range 3 {
		var want uint
		for v := range 8 {
			if v>>uint(i)&1 == 1 {
				want |= 1 << uint(v)
			}
		}
		for k, u := range ups {
			if u == want {
				gens[i] = k
			}
		}
	}
	return l, ups, gens
}
