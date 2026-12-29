package downsets

import (
	"errors"
	"math/big"
)

// Lattice is a finite lattice on the elements 0, 1, ..., N - 1, with at least one element. Leq[x][y] reports
// whether x <= y.
type Lattice struct {
	N          int
	Leq        [][]bool
	Join, Meet [][]int
	Bot, Top   int
}

// NewLattice builds the lattice with the order leq. It returns an error if leq is not a partial order with at
// least one element in which each two elements have a join and a meet.
func NewLattice(leq [][]bool) (*Lattice, error) {
	n := len(leq)
	if n == 0 {
		return nil, errors.New("downsets: a lattice has at least one element")
	}
	for x := range n {
		if !leq[x][x] {
			return nil, errors.New("downsets: the order is not reflexive")
		}
		for y := range n {
			if x != y && leq[x][y] && leq[y][x] {
				return nil, errors.New("downsets: the order is not antisymmetric")
			}
			for z := range n {
				if leq[x][y] && leq[y][z] && !leq[x][z] {
					return nil, errors.New("downsets: the order is not transitive")
				}
			}
		}
	}
	l := &Lattice{N: n, Leq: leq, Join: make([][]int, n), Meet: make([][]int, n)}
	bound := func(x, y int, up bool) (int, bool) {
		best := -1
		for z := range n {
			ok := leq[x][z] && leq[y][z]
			if !up {
				ok = leq[z][x] && leq[z][y]
			}
			if !ok {
				continue
			}
			if best < 0 || (up && leq[z][best]) || (!up && leq[best][z]) {
				best = z
			}
		}
		if best < 0 {
			return 0, false
		}
		for z := range n {
			ok := leq[x][z] && leq[y][z]
			if !up {
				ok = leq[z][x] && leq[z][y]
			}
			if ok && ((up && !leq[best][z]) || (!up && !leq[z][best])) {
				return 0, false
			}
		}
		return best, true
	}
	for x := range n {
		l.Join[x], l.Meet[x] = make([]int, n), make([]int, n)
		for y := range n {
			j, ok1 := bound(x, y, true)
			m, ok2 := bound(x, y, false)
			if !ok1 || !ok2 {
				return nil, errors.New("downsets: two elements have no join or no meet")
			}
			l.Join[x][y], l.Meet[x][y] = j, m
		}
	}
	for x := range n {
		if leq[x][l.Bot] {
			l.Bot = x
		}
		if leq[l.Top][x] {
			l.Top = x
		}
	}
	return l, nil
}

// Lattice returns the lattice J(P) of the down-sets of p, ordered by inclusion, and the down-set of each element.
func (p *Poset) Lattice() (*Lattice, []uint64) {
	downs := p.DownSets()
	leq := make([][]bool, len(downs))
	for i, d := range downs {
		leq[i] = make([]bool, len(downs))
		for j, e := range downs {
			leq[i][j] = d&e == d
		}
	}
	l, err := NewLattice(leq)
	if err != nil {
		panic(err)
	}
	return l, downs
}

// FromPoset returns the lattice with the order of a poset q, or an error if q is not a lattice.
func FromPoset(q *Poset) (*Lattice, error) {
	leq := make([][]bool, q.N)
	for x := range q.N {
		leq[x] = make([]bool, q.N)
		for y := range q.N {
			leq[x][y] = q.Leq(x, y)
		}
	}
	return NewLattice(leq)
}

// IsDistributive reports whether x ∧ (y ∨ z) = (x ∧ y) ∨ (x ∧ z) for all x, y, z.
func (l *Lattice) IsDistributive() bool {
	for x := range l.N {
		for y := range l.N {
			for z := range l.N {
				if l.Meet[x][l.Join[y][z]] != l.Join[l.Meet[x][y]][l.Meet[x][z]] {
					return false
				}
			}
		}
	}
	return true
}

// lowerCovers returns the elements that x covers.
func (l *Lattice) lowerCovers(x int) []int {
	var out []int
	for y := range l.N {
		if y == x || !l.Leq[y][x] {
			continue
		}
		cover := true
		for z := range l.N {
			if z != x && z != y && l.Leq[y][z] && l.Leq[z][x] {
				cover = false
				break
			}
		}
		if cover {
			out = append(out, y)
		}
	}
	return out
}

// JoinIrreducibles returns the join-irreducible elements of l in increasing order of their numbers: the elements
// that cover exactly one element, as in Chapter 4.
func (l *Lattice) JoinIrreducibles() []int {
	var out []int
	for x := range l.N {
		if len(l.lowerCovers(x)) == 1 {
			out = append(out, x)
		}
	}
	return out
}

// MeetIrreducibles returns the elements of l that are covered by exactly one element.
func (l *Lattice) MeetIrreducibles() []int {
	var out []int
	for x := range l.N {
		up := 0
		for y := range l.N {
			for _, c := range l.lowerCovers(y) {
				if c == x {
					up++
				}
			}
		}
		if up == 1 {
			out = append(out, x)
		}
	}
	return out
}

// Sub returns the poset on the listed elements of l, with the order of l. Element i of the result is elems[i].
func (l *Lattice) Sub(elems []int) *Poset {
	q, _ := New(len(elems), func(x, y int) bool { return x != y && l.Leq[elems[x]][elems[y]] })
	return q
}

// Irr returns the poset Irr(L) of the join-irreducible elements of l and the list of these elements.
func (l *Lattice) Irr() (*Poset, []int) {
	j := l.JoinIrreducibles()
	return l.Sub(j), j
}

// Birkhoff returns, for each x in l, the set of the join-irreducible elements below x, as bits over the list that
// Irr returns.
func (l *Lattice) Birkhoff() []uint64 {
	// region birkhoff
	_, irr := l.Irr()
	phi := make([]uint64, l.N)
	for x := range l.N {
		for i, j := range irr {
			if l.Leq[j][x] {
				phi[x] |= 1 << uint(i)
			}
		}
	}
	// endregion
	return phi
}

// IsBoundedHom reports whether h, a map from the elements of l to those of m, keeps joins, meets, the least
// element and the greatest element.
func IsBoundedHom(l, m *Lattice, h []int) bool {
	if h[l.Bot] != m.Bot || h[l.Top] != m.Top {
		return false
	}
	for x := range l.N {
		for y := range l.N {
			if h[l.Join[x][y]] != m.Join[h[x]][h[y]] || h[l.Meet[x][y]] != m.Meet[h[x]][h[y]] {
				return false
			}
		}
	}
	return true
}

// BoundedHoms returns all maps from l to m that keep joins, meets, the least element and the greatest element, by
// a search that checks each pair as soon as both images are fixed.
func BoundedHoms(l, m *Lattice) [][]int {
	var out [][]int
	h := make([]int, l.N)
	var walk func(x int)
	walk = func(x int) {
		if x == l.N {
			if IsBoundedHom(l, m, h) {
				out = append(out, append([]int(nil), h...))
			}
			return
		}
		for v := range m.N {
			if (x == l.Bot && v != m.Bot) || (x == l.Top && v != m.Top) {
				continue
			}
			h[x] = v
			ok := true
			for y := 0; y <= x && ok; y++ {
				if j := l.Join[x][y]; j <= x && h[j] != m.Join[h[x]][h[y]] {
					ok = false
				}
				if k := l.Meet[x][y]; k <= x && h[k] != m.Meet[h[x]][h[y]] {
					ok = false
				}
			}
			if ok {
				walk(x + 1)
			}
		}
	}
	walk(0)
	return out
}

// ChainCounts returns b_0, b_1, ..., where b_i is the number of chains Bot = y_0 < y_1 < ... < y_i = Top.
func (l *Lattice) ChainCounts() []*big.Int {
	// c[x] holds, for each i, the number of chains Bot = y_0 < ... < y_i = x.
	c := make([][]*big.Int, l.N)
	order := l.Sub(seq(l.N)).Extension()
	for _, x := range order {
		c[x] = make([]*big.Int, l.N)
		for i := range c[x] {
			c[x][i] = new(big.Int)
		}
		if x == l.Bot {
			c[x][0].SetInt64(1)
		}
		for y := range l.N {
			if y != x && l.Leq[y][x] {
				for i := 1; i < l.N; i++ {
					c[x][i].Add(c[x][i], c[y][i-1])
				}
			}
		}
	}
	b := c[l.Top]
	k := len(b)
	for k > 1 && b[k-1].Sign() == 0 {
		k--
	}
	return b[:k]
}

func seq(n int) []int {
	s := make([]int, n)
	for i := range s {
		s[i] = i
	}
	return s
}

// Zeta returns Z(L, m) for m >= 1: the number of chains x_1 <= x_2 <= ... <= x_{m-1} with repetition. For m = 1
// the only such chain is the empty one, and Z(L, 1) = 1.
func (l *Lattice) Zeta(m int) *big.Int {
	// c[x] is the number of chains x_1 <= ... <= x_k = x; for k = 1 it is 1.
	if m == 1 {
		return big.NewInt(1)
	}
	c := make([]*big.Int, l.N)
	for x := range c {
		c[x] = big.NewInt(1)
	}
	for range m - 2 {
		next := make([]*big.Int, l.N)
		for x := range l.N {
			s := new(big.Int)
			for y := range l.N {
				if l.Leq[y][x] {
					s.Add(s, c[y])
				}
			}
			next[x] = s
		}
		c = next
	}
	s := new(big.Int)
	for x := range l.N {
		s.Add(s, c[x])
	}
	return s
}

// ZetaPoly returns the value at the integer m of the polynomial sum over i of b_i * binomial(m, i), where
// binomial(m, i) = m (m - 1) ... (m - i + 1) / i!.
func (l *Lattice) ZetaPoly(m int64) *big.Int {
	s := new(big.Int)
	for i, b := range l.ChainCounts() {
		s.Add(s, new(big.Int).Mul(b, binom(m, i)))
	}
	return s
}

func binom(m int64, i int) *big.Int {
	num := big.NewInt(1)
	for k := range i {
		num.Mul(num, big.NewInt(m-int64(k)))
	}
	den := new(big.Int).MulRange(1, int64(i))
	if i == 0 {
		den.SetInt64(1)
	}
	return num.Quo(num, den)
}

// Mobius returns μ(Bot, Top) by the recursion μ(Bot, Bot) = 1 and the sum of μ(Bot, z) over Bot <= z <= x equal
// to 0 for x != Bot.
func (l *Lattice) Mobius() int64 {
	mu := make([]int64, l.N)
	order := l.Sub(seq(l.N)).Extension()
	for _, x := range order {
		if x == l.Bot {
			mu[x] = 1
			continue
		}
		var s int64
		for z := range l.N {
			if z != x && l.Leq[z][x] {
				s += mu[z]
			}
		}
		mu[x] = -s
	}
	return mu[l.Top]
}

// MaxAntichains returns the antichains of p of the largest size.
func (p *Poset) MaxAntichains() []uint64 {
	w := p.Width()
	var out []uint64
	var walk func(x int, a uint64, k int)
	walk = func(x int, a uint64, k int) {
		if k == w {
			out = append(out, a)
			return
		}
		for y := x; y < p.N; y++ {
			ok := true
			for z := range p.N {
				if a>>uint(z)&1 == 1 && (p.Less(y, z) || p.Less(z, y)) {
					ok = false
					break
				}
			}
			if ok {
				walk(y+1, a|1<<uint(y), k+1)
			}
		}
	}
	walk(0, 0, 0)
	return out
}

// AntichainLattice returns the lattice of the maximum antichains of p, with A <= B when each element of A is below
// or equal to some element of B, as in Chapter 1, and the antichain of each element.
func (p *Poset) AntichainLattice() (*Lattice, []uint64) {
	as := p.MaxAntichains()
	leq := make([][]bool, len(as))
	for i, a := range as {
		leq[i] = make([]bool, len(as))
		for j, b := range as {
			ok := true
			for x := range p.N {
				if a>>uint(x)&1 == 0 {
					continue
				}
				found := false
				for y := range p.N {
					if b>>uint(y)&1 == 1 && p.Leq(x, y) {
						found = true
						break
					}
				}
				if !found {
					ok = false
					break
				}
			}
			leq[i][j] = ok
		}
	}
	l, err := NewLattice(leq)
	if err != nil {
		panic(err)
	}
	return l, as
}

// Doubled returns the poset Q of Exercise brk-antichains: the element 2x is x⁻ and 2x + 1 is x⁺, and u⁻ < v⁺
// exactly when u <= v in p. There are no other relations.
func (p *Poset) Doubled() *Poset {
	q, _ := New(2*p.N, func(a, b int) bool { return a%2 == 0 && b%2 == 1 && p.Leq(a/2, b/2) })
	return q
}

// LatticeIso reports whether two lattices are isomorphic, by comparing the posets of their join-irreducible
// elements. By Birkhoff's theorem this is exact for distributive lattices.
func LatticeIso(l, m *Lattice) bool {
	p, _ := l.Irr()
	q, _ := m.Irr()
	return l.N == m.N && Isomorphic(p, q)
}
