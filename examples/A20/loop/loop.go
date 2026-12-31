// Package loop computes in the loop algebra C[t, 1/t] (x) g of a Lie algebra g of matrices, with a central element K
// and the degree derivation d = t d/dt. The bracket is
//
//	[t^m x + aK + bd, t^n y + a'K + b'd] = t^(m+n)[x, y] + m delta_(m,-n) Psi tr(xy) K + b n t^n y - b' m t^m x,
//
// where Psi is a fixed number: Psi tr(xy) is the invariant form used for the cocycle. The package builds the
// Chevalley generators of the untwisted affine algebras over sl_n, sp_4 and g_2, and of the twisted algebra A_2^(2)
// inside the loops of sl_3, and checks the relations of g(A). It also computes the space of 2-cocycles of the loops
// of sl_2 in a window of degrees, counts dominant weights of a given level, and checks the evaluation modules. All
// arithmetic is exact, with rational numbers.
//
// This file serves A20, Chapter 5, "Affine algebras as central extensions of loop algebras".
package loop

import (
	"fmt"
	"math/big"
	"sort"
)

// Mat is a square matrix of rational numbers.
type Mat [][]*big.Rat

// Zero returns the n x n zero matrix.
func Zero(n int) Mat {
	m := make(Mat, n)
	for i := range m {
		m[i] = make([]*big.Rat, n)
		for j := range m[i] {
			m[i][j] = new(big.Rat)
		}
	}
	return m
}

// Unit returns the matrix unit E_ij of size n, with 1-based indices.
func Unit(n, i, j int) Mat {
	m := Zero(n)
	m[i-1][j-1].SetInt64(1)
	return m
}

// Diag returns the diagonal matrix with the given integer entries.
func Diag(d ...int64) Mat {
	m := Zero(len(d))
	for i, x := range d {
		m[i][i].SetInt64(x)
	}
	return m
}

// Lin returns the sum of c_k m_k for integer coefficients.
func Lin(cs []int64, ms []Mat) Mat {
	out := Zero(len(ms[0]))
	for k, m := range ms {
		out = out.Add(m.Scale(big.NewRat(cs[k], 1)))
	}
	return out
}

// Add returns a + b.
func (a Mat) Add(b Mat) Mat {
	m := Zero(len(a))
	for i := range a {
		for j := range a {
			m[i][j].Add(a[i][j], b[i][j])
		}
	}
	return m
}

// Scale returns c a.
func (a Mat) Scale(c *big.Rat) Mat {
	m := Zero(len(a))
	for i := range a {
		for j := range a {
			m[i][j].Mul(c, a[i][j])
		}
	}
	return m
}

// Mul returns the matrix product ab.
func (a Mat) Mul(b Mat) Mat {
	m := Zero(len(a))
	t := new(big.Rat)
	for i := range a {
		for k := range a {
			if a[i][k].Sign() == 0 {
				continue
			}
			for j := range a {
				m[i][j].Add(m[i][j], t.Mul(a[i][k], b[k][j]))
			}
		}
	}
	return m
}

// Br returns the commutator [a, b] = ab - ba.
func (a Mat) Br(b Mat) Mat { return a.Mul(b).Add(b.Mul(a).Scale(big.NewRat(-1, 1))) }

// Trace returns the trace of a.
func (a Mat) Trace() *big.Rat {
	s := new(big.Rat)
	for i := range a {
		s.Add(s, a[i][i])
	}
	return s
}

// Transpose returns the transpose of a.
func (a Mat) Transpose() Mat {
	m := Zero(len(a))
	for i := range a {
		for j := range a {
			m[i][j].Set(a[j][i])
		}
	}
	return m
}

// IsZero reports whether all entries are 0.
func (a Mat) IsZero() bool {
	for i := range a {
		for j := range a {
			if a[i][j].Sign() != 0 {
				return false
			}
		}
	}
	return true
}

// Equal reports whether a = b.
func (a Mat) Equal(b Mat) bool { return a.Add(b.Scale(big.NewRat(-1, 1))).IsZero() }

// Algebra fixes the size n of the matrices and the number Psi of the cocycle.
type Algebra struct {
	N   int
	Psi *big.Rat
}

// Elem is an element sum_n t^n C[n] + K k + D d of the loop algebra with K and d.
type Elem struct {
	C map[int]Mat
	K *big.Rat
	D *big.Rat
}

func (al *Algebra) zero() Elem { return Elem{C: map[int]Mat{}, K: new(big.Rat), D: new(big.Rat)} }

// Loop returns t^n x.
func (al *Algebra) Loop(n int, x Mat) Elem {
	e := al.zero()
	e.C[n] = x
	return e
}

// Central returns cK.
func (al *Algebra) Central(c *big.Rat) Elem {
	e := al.zero()
	e.K.Set(c)
	return e
}

// Degree returns cd.
func (al *Algebra) Degree(c *big.Rat) Elem {
	e := al.zero()
	e.D.Set(c)
	return e
}

// Add returns e + f.
func (al *Algebra) Add(e, f Elem) Elem {
	g := al.zero()
	for n, x := range e.C {
		g.C[n] = x
	}
	for n, y := range f.C {
		if x, ok := g.C[n]; ok {
			g.C[n] = x.Add(y)
		} else {
			g.C[n] = y
		}
	}
	g.K.Add(e.K, f.K)
	g.D.Add(e.D, f.D)
	return g
}

// Scale returns c e.
func (al *Algebra) Scale(c *big.Rat, e Elem) Elem {
	g := al.zero()
	for n, x := range e.C {
		g.C[n] = x.Scale(c)
	}
	g.K.Mul(c, e.K)
	g.D.Mul(c, e.D)
	return g
}

// IsZero reports whether e = 0.
func (e Elem) IsZero() bool {
	for _, x := range e.C {
		if !x.IsZero() {
			return false
		}
	}
	return e.K.Sign() == 0 && e.D.Sign() == 0
}

// Equal reports whether e = f.
func (al *Algebra) Equal(e, f Elem) bool { return al.Add(e, al.Scale(big.NewRat(-1, 1), f)).IsZero() }

// Bracket returns [e, f], by the rule in the package comment.
func (al *Algebra) Bracket(e, f Elem) Elem {
	g := al.zero()
	for m, x := range e.C {
		for n, y := range f.C {
			b := x.Br(y)
			if z, ok := g.C[m+n]; ok {
				g.C[m+n] = z.Add(b)
			} else {
				g.C[m+n] = b
			}
			if m+n == 0 && m != 0 {
				c := new(big.Rat).Mul(big.NewRat(int64(m), 1), al.Psi)
				g.K.Add(g.K, c.Mul(c, x.Mul(y).Trace()))
			}
		}
	}
	// [b d, t^n y] = b n t^n y and [t^m x, b' d] = -b' m t^m x.
	for n, y := range f.C {
		if n != 0 && e.D.Sign() != 0 {
			g = al.Add(g, al.Loop(n, y.Scale(new(big.Rat).Mul(e.D, big.NewRat(int64(n), 1)))))
		}
	}
	for m, x := range e.C {
		if m != 0 && f.D.Sign() != 0 {
			g = al.Add(g, al.Loop(m, x.Scale(new(big.Rat).Mul(f.D, big.NewRat(int64(-m), 1)))))
		}
	}
	return g
}

// Form returns the invariant form (e | f): Psi tr(xy) on t^m x, t^(-m) y, (K | d) = 1, and (K | K) = (d | d) = 0.
func (al *Algebra) Form(e, f Elem) *big.Rat {
	s := new(big.Rat)
	for m, x := range e.C {
		if y, ok := f.C[-m]; ok {
			s.Add(s, new(big.Rat).Mul(al.Psi, x.Mul(y).Trace()))
		}
	}
	s.Add(s, new(big.Rat).Mul(e.K, f.D))
	s.Add(s, new(big.Rat).Mul(e.D, f.K))
	return s
}

// Gens holds Chevalley generators e_i, f_i and coroots h_i of an affine algebra, with the indices 0, ..., l.
type Gens struct {
	E, F, H []Elem
}

// ratio returns c with y = c x, or an error when y is not a multiple of x; x must not be 0.
func (al *Algebra) ratio(y, x Elem) (*big.Rat, error) {
	var c *big.Rat
	for n, m := range x.C {
		for i := range m {
			for j := range m {
				if m[i][j].Sign() != 0 && c == nil {
					yn, ok := y.C[n]
					if !ok {
						c = new(big.Rat)
					} else {
						c = new(big.Rat).Quo(yn[i][j], m[i][j])
					}
				}
			}
		}
	}
	if c == nil {
		return nil, fmt.Errorf("loop: ratio by a zero element")
	}
	if !al.Equal(y, al.Scale(c, x)) {
		return nil, fmt.Errorf("loop: not a multiple")
	}
	return c, nil
}

// CartanMatrix returns the matrix a_ij = <alpha_j, alpha_i^vee>, read off from [h_i, e_j] = a_ij e_j.
func (al *Algebra) CartanMatrix(g Gens) ([][]int, error) {
	n := len(g.E)
	a := make([][]int, n)
	for i := range a {
		a[i] = make([]int, n)
		for j := range a {
			c, err := al.ratio(al.Bracket(g.H[i], g.E[j]), g.E[j])
			if err != nil {
				return nil, err
			}
			if !c.IsInt() {
				return nil, fmt.Errorf("loop: a_%d%d = %v is not an integer", i, j, c)
			}
			a[i][j] = int(c.Num().Int64())
		}
	}
	return a, nil
}

// CheckRelations checks [e_i, f_j] = delta_ij h_i, [h_i, f_j] = -a_ij f_j, [h_i, h_j] = 0, and the relations of
// Serre (ad e_i)^(1 - a_ij) e_j = 0 = (ad f_i)^(1 - a_ij) f_j for i != j.
func (al *Algebra) CheckRelations(g Gens, a [][]int) error {
	n := len(g.E)
	for i := range n {
		for j := range n {
			b := al.Bracket(g.E[i], g.F[j])
			if i == j && !al.Equal(b, g.H[i]) || i != j && !b.IsZero() {
				return fmt.Errorf("loop: [e_%d, f_%d] is wrong", i, j)
			}
			if !al.Equal(al.Bracket(g.H[i], g.F[j]), al.Scale(big.NewRat(int64(-a[i][j]), 1), g.F[j])) {
				return fmt.Errorf("loop: [h_%d, f_%d] is wrong", i, j)
			}
			if !al.Bracket(g.H[i], g.H[j]).IsZero() {
				return fmt.Errorf("loop: [h_%d, h_%d] is not 0", i, j)
			}
			if i == j {
				continue
			}
			x, y := g.E[j], g.F[j]
			for range 1 - a[i][j] {
				x, y = al.Bracket(g.E[i], x), al.Bracket(g.F[i], y)
			}
			if !x.IsZero() || !y.IsZero() {
				return fmt.Errorf("loop: Serre relation for (%d, %d) fails", i, j)
			}
		}
	}
	return nil
}

// Untwisted returns the generators of the affine algebra over the matrix algebra with Chevalley generators es, fs
// (the indices 1, ..., l): e_i = t^0 E_i, f_i = t^0 F_i, h_i = [E_i, F_i], e_0 = t E_0 and f_0 = t^(-1) F_0, where E_0
// lies in the root space of -theta, F_0 in that of theta, and Psi tr(E_0 F_0) = 1. Then h_0 = [e_0, f_0].
func (al *Algebra) Untwisted(es, fs []Mat, e0, f0 Mat) Gens {
	g := Gens{E: []Elem{al.Loop(1, e0)}, F: []Elem{al.Loop(-1, f0)}}
	for i := range es {
		g.E = append(g.E, al.Loop(0, es[i]))
		g.F = append(g.F, al.Loop(0, fs[i]))
	}
	for i := range g.E {
		g.H = append(g.H, al.Bracket(g.E[i], g.F[i]))
	}
	return g
}

// SL returns the Chevalley generators E_i = E_(i,i+1), F_i = E_(i+1,i) of sl_n, and E_0 = E_(n1), F_0 = E_(1n).
func SL(n int) (es, fs []Mat, e0, f0 Mat) {
	for i := 1; i < n; i++ {
		es = append(es, Unit(n, i, i+1))
		fs = append(fs, Unit(n, i+1, i))
	}
	return es, fs, Unit(n, n, 1), Unit(n, 1, n)
}

// SP4 returns Chevalley generators of sp_4 (for the form with the matrix (0, I; -I, 0)), with alpha_1 short and
// alpha_2 long, and E_0 = E_31 for -theta, F_0 = E_13 for theta = 2 alpha_1 + alpha_2.
func SP4() (es, fs []Mat, e0, f0 Mat) {
	u := func(i, j int) Mat { return Unit(4, i, j) }
	m := big.NewRat(-1, 1)
	es = []Mat{u(1, 2).Add(u(4, 3).Scale(m)), u(2, 4)}
	fs = []Mat{u(2, 1).Add(u(3, 4).Scale(m)), u(4, 2)}
	return es, fs, u(3, 1), u(1, 3)
}

// G2 returns Chevalley generators of g_2 in its module of dimension 7, with the basis v_1, ..., v_7 of the weights
// 2a_1 + a_2, a_1 + a_2, a_1, 0, -a_1, -a_1 - a_2, -2a_1 - a_2 (a_1 short), and root vectors E_0 for -theta and F_0
// for theta = 3a_1 + 2a_2, built as nested brackets and scaled so that (1/2) tr(E_0 F_0) = 1.
func G2() (es, fs []Mat, e0, f0 Mat) {
	u := func(i, j int) Mat { return Unit(7, i, j) }
	two := big.NewRat(2, 1)
	es = []Mat{u(1, 2).Add(u(3, 4).Scale(two)).Add(u(4, 5)).Add(u(6, 7)), u(2, 3).Add(u(5, 6))}
	fs = []Mat{u(2, 1).Add(u(4, 3)).Add(u(5, 4).Scale(two)).Add(u(7, 6)), u(3, 2).Add(u(6, 5))}
	nest := func(x []Mat) Mat { // [x_2, [x_1, [x_1, [x_1, x_2]]]]
		y := x[0].Br(x[1])
		y = x[0].Br(y)
		y = x[0].Br(y)
		return x[1].Br(y)
	}
	f0 = nest(es)
	e0 = nest(fs)
	c := new(big.Rat).Mul(big.NewRat(1, 2), e0.Mul(f0).Trace())
	return es, fs, e0.Scale(new(big.Rat).Inv(c)), f0
}

// Sigma is the automorphism x -> -J x^T J of sl_3, where J is the matrix with 1 on the antidiagonal. It maps E_ij to
// -E_(4-j, 4-i).
func Sigma(x Mat) Mat {
	j := Unit(3, 1, 3).Add(Unit(3, 2, 2)).Add(Unit(3, 3, 1))
	return j.Mul(x.Transpose()).Mul(j).Scale(big.NewRat(-1, 1))
}

// A22Parts returns bases of the fixed algebra g_0 (H, X, Y) and of the (-1)-part g_1 of Sigma, the basis of g_1
// ordered by the weights 2, 1, 0, -1, -2 of H.
func A22Parts() (g0, g1 []Mat) {
	u := func(i, j int) Mat { return Unit(3, i, j) }
	m := big.NewRat(-1, 1)
	h := u(1, 1).Add(u(3, 3).Scale(m))
	x := u(1, 2).Add(u(2, 3).Scale(m))
	y := u(2, 1).Add(u(3, 2).Scale(m))
	g0 = []Mat{h, x, y}
	g1 = []Mat{u(1, 3), u(1, 2).Add(u(2, 3)), Diag(1, -2, 1), u(2, 1).Add(u(3, 2)), u(3, 1)}
	return g0, g1
}

// A22 returns the algebra (Psi = 1/2) and the generators of the twisted loop algebra: e_0 = X, f_0 = 2Y,
// e_1 = t E_31 and f_1 = t^(-1) E_13, with h_i = [e_i, f_i].
func A22() (*Algebra, Gens) {
	al := &Algebra{N: 3, Psi: big.NewRat(1, 2)}
	g0, _ := A22Parts()
	g := Gens{
		E: []Elem{al.Loop(0, g0[1]), al.Loop(1, Unit(3, 3, 1))},
		F: []Elem{al.Loop(0, g0[2].Scale(big.NewRat(2, 1))), al.Loop(-1, Unit(3, 1, 3))},
	}
	for i := range g.E {
		g.H = append(g.H, al.Bracket(g.E[i], g.F[i]))
	}
	return al, g
}

// Rank returns the rank of a list of rational vectors of the same length.
func Rank(rows [][]*big.Rat) int {
	if len(rows) == 0 {
		return 0
	}
	m := make([][]*big.Rat, len(rows))
	for i, r := range rows {
		m[i] = make([]*big.Rat, len(r))
		for j, x := range r {
			m[i][j] = new(big.Rat).Set(x)
		}
	}
	rank, cols := 0, len(m[0])
	t := new(big.Rat)
	for c := 0; c < cols && rank < len(m); c++ {
		p := -1
		for r := rank; r < len(m); r++ {
			if m[r][c].Sign() != 0 {
				p = r
				break
			}
		}
		if p < 0 {
			continue
		}
		m[rank], m[p] = m[p], m[rank]
		for r := rank + 1; r < len(m); r++ {
			if m[r][c].Sign() == 0 {
				continue
			}
			f := new(big.Rat).Quo(m[r][c], m[rank][c])
			for k := c; k < cols; k++ {
				m[r][k].Sub(m[r][k], t.Mul(f, m[rank][k]))
			}
		}
		rank++
	}
	return rank
}

// sl2coords returns the coordinates of a 2 x 2 matrix of trace 0 in the basis e, h, f.
func sl2coords(x Mat) [3]*big.Rat {
	return [3]*big.Rat{new(big.Rat).Set(x[0][1]), new(big.Rat).Set(x[0][0]), new(big.Rat).Set(x[1][0])}
}

// SL2Basis returns e, h, f.
func SL2Basis() []Mat { return []Mat{Unit(2, 1, 2), Diag(1, -1), Unit(2, 2, 1)} }

// WindowH2 returns dim Z, dim B and dim Z - dim B for the 2-cocycles of total degree s on the loops of sl_2 with
// all degrees in the window [-w, w]. A cochain is an alternating bilinear map on the pairs (t^p x, t^q y) with p, q in
// the window and p + q = s. The cocycle identity is imposed on all triples with degrees p, q, r, p + q, q + r, r + p
// in the window and p + q + r = s. The coboundaries are the maps (a, b) -> mu([a, b]) for mu on t^s sl_2, when s is in
// the window.
func WindowH2(w, s int) (z, b, h int) {
	basis := SL2Basis()
	in := func(p int) bool { return -w <= p && p <= w }
	// Unknowns: omega(t^p b_i, t^q b_j) for (p, i) < (q, j) in the order of pairs.
	type key struct{ p, i, q, j int }
	index := map[key]int{}
	for p := -w; p <= w; p++ {
		q := s - p
		if !in(q) {
			continue
		}
		for i := range 3 {
			for j := range 3 {
				if p < q || p == q && i < j {
					index[key{p, i, q, j}] = len(index)
				}
			}
		}
	}
	nu := len(index)
	// coef adds c times omega(t^p b_i, t^q b_j) to the row.
	coef := func(row []*big.Rat, c *big.Rat, p, i, q, j int) {
		if p == q && i == j || c.Sign() == 0 {
			return
		}
		if k, ok := index[key{p, i, q, j}]; ok {
			row[k].Add(row[k], c)
			return
		}
		k := index[key{q, j, p, i}]
		row[k].Sub(row[k], c)
	}
	newRow := func() []*big.Rat {
		r := make([]*big.Rat, nu)
		for k := range r {
			r[k] = new(big.Rat)
		}
		return r
	}
	// term adds omega([t^p b_i, t^q b_j], t^r b_k) to the row.
	term := func(row []*big.Rat, p, i, q, j, r, k int) {
		c := sl2coords(basis[i].Br(basis[j]))
		for l := range 3 {
			coef(row, c[l], p+q, l, r, k)
		}
	}
	var eqs [][]*big.Rat
	for p := -w; p <= w; p++ {
		for q := -w; q <= w; q++ {
			r := s - p - q
			if !in(r) || !in(p+q) || !in(q+r) || !in(r+p) {
				continue
			}
			for i := range 3 {
				for j := range 3 {
					for k := range 3 {
						row := newRow()
						term(row, p, i, q, j, r, k)
						term(row, q, j, r, k, p, i)
						term(row, r, k, p, i, q, j)
						eqs = append(eqs, row)
					}
				}
			}
		}
	}
	z = nu - Rank(eqs)
	var cobs [][]*big.Rat
	if in(s) {
		for l := range 3 { // mu = the l-th coordinate on t^s sl_2
			row := newRow()
			for k, idx := range index {
				c := sl2coords(basis[k.i].Br(basis[k.j]))
				row[idx].Set(c[l])
			}
			cobs = append(cobs, row)
		}
	}
	b = Rank(cobs)
	return z, b, z - b
}

// CountLevel returns the number of m in N^(l+1) with sum_i comarks[i] m_i = k: the dominant integral weights of
// level k modulo C delta.
func CountLevel(comarks []int, k int) int {
	if len(comarks) == 0 {
		if k == 0 {
			return 1
		}
		return 0
	}
	c := 0
	for m := 0; m*comarks[0] <= k; m++ {
		c += CountLevel(comarks[1:], k-m*comarks[0])
	}
	return c
}

// LevelPoints returns the m in N^(l+1) with sum_i comarks[i] m_i = k, in lexicographic order.
func LevelPoints(comarks []int, k int) [][]int {
	if len(comarks) == 1 {
		if k%comarks[0] == 0 {
			return [][]int{{k / comarks[0]}}
		}
		return nil
	}
	var out [][]int
	for m := 0; m*comarks[0] <= k; m++ {
		for _, rest := range LevelPoints(comarks[1:], k-m*comarks[0]) {
			out = append(out, append([]int{m}, rest...))
		}
	}
	sort.Slice(out, func(a, b int) bool {
		for i := range out[a] {
			if out[a][i] != out[b][i] {
				return out[a][i] < out[b][i]
			}
		}
		return false
	})
	return out
}

// Witt applies the derivation D_n = t^(n+1) d/dt of the loops, with D_n(K) = 0, to an element with no d part.
func (al *Algebra) Witt(n int, e Elem) Elem {
	g := al.zero()
	for m, x := range e.C {
		if m != 0 {
			g.C[m+n] = x.Scale(big.NewRat(int64(m), 1))
		}
	}
	return g
}

// Kron returns the Kronecker product a (x) b.
func Kron(a, b Mat) Mat {
	n, m := len(a), len(b)
	out := Zero(n * m)
	for i := range n {
		for j := range n {
			for k := range m {
				for l := range m {
					out[i*m+k][j*m+l].Mul(a[i][j], b[k][l])
				}
			}
		}
	}
	return out
}

// Eye returns the identity matrix of size n.
func Eye(n int) Mat {
	m := Zero(n)
	for i := range n {
		m[i][i].SetInt64(1)
	}
	return m
}

// EvalPair returns the matrices by which t^n x acts on V_a (x) V_b, the tensor product of two copies of the natural
// module C^2 of sl_2 at the points a and b: a^n x (x) 1 + b^n 1 (x) x, for n = 0, 1 and x = e, h, f.
func EvalPair(a, b *big.Rat) []Mat {
	var out []Mat
	for n := range 2 {
		pa, pb := big.NewRat(1, 1), big.NewRat(1, 1)
		if n == 1 {
			pa, pb = a, b
		}
		for _, x := range SL2Basis() {
			out = append(out, Kron(x, Eye(2)).Scale(pa).Add(Kron(Eye(2), x).Scale(pb)))
		}
	}
	return out
}

// AlgebraDim returns the dimension of the associative algebra with 1 generated by the given square matrices.
func AlgebraDim(gens []Mat) int {
	n := len(gens[0])
	flat := func(m Mat) []*big.Rat {
		v := make([]*big.Rat, 0, n*n)
		for i := range n {
			v = append(v, m[i]...)
		}
		return v
	}
	span := []Mat{Eye(n)}
	rows := [][]*big.Rat{flat(Eye(n))}
	for {
		grown := false
		for _, s := range span {
			for _, g := range gens {
				p := s.Mul(g)
				try := append(append([][]*big.Rat{}, rows...), flat(p))
				if Rank(try) > len(rows) {
					rows, span, grown = try, append(span, p), true
				}
			}
		}
		if !grown {
			return len(rows)
		}
	}
}
