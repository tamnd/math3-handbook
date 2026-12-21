// Package series computes the derived series and the lower central series of a Lie algebra of matrices
// over Q, and a common eigenvector of a solvable one by the steps of the proof of Lie's theorem.
// All arithmetic is exact, with big.Rat.
package series

import (
	"errors"
	"math/big"
)

// This file serves A9, Chapter 3, "Nilpotent and solvable algebras, Engel's and Lie's theorems".

// Mat is a square matrix over Q.
type Mat [][]*big.Rat

// Vec is a column vector over Q.
type Vec []*big.Rat

// Zero returns the n by n zero matrix.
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

// Unit returns the n by n matrix E_ij with one entry 1 in row i and column j, counted from 1.
func Unit(n, i, j int) Mat {
	m := Zero(n)
	m[i-1][j-1].SetInt64(1)
	return m
}

// FromInts returns the matrix with the given integer rows.
func FromInts(rows [][]int64) Mat {
	m := Zero(len(rows))
	for i, r := range rows {
		for j, a := range r {
			m[i][j].SetInt64(a)
		}
	}
	return m
}

// Add returns a + b.
func (a Mat) Add(b Mat) Mat {
	c := Zero(len(a))
	for i := range a {
		for j := range a {
			c[i][j].Add(a[i][j], b[i][j])
		}
	}
	return c
}

// Scale returns t a.
func (a Mat) Scale(t *big.Rat) Mat {
	c := Zero(len(a))
	for i := range a {
		for j := range a {
			c[i][j].Mul(t, a[i][j])
		}
	}
	return c
}

// Mul returns the product ab.
func (a Mat) Mul(b Mat) Mat {
	n := len(a)
	c := Zero(n)
	t := new(big.Rat)
	for i := 0; i < n; i++ {
		for k := 0; k < n; k++ {
			if a[i][k].Sign() == 0 {
				continue
			}
			for j := 0; j < n; j++ {
				c[i][j].Add(c[i][j], t.Mul(a[i][k], b[k][j]))
			}
		}
	}
	return c
}

// Apply returns the vector av.
func (a Mat) Apply(v Vec) Vec {
	w := make(Vec, len(a))
	t := new(big.Rat)
	for i := range a {
		w[i] = new(big.Rat)
		for j := range a {
			w[i].Add(w[i], t.Mul(a[i][j], v[j]))
		}
	}
	return w
}

// IsZero reports whether every entry of a is 0.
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

// Bracket returns the commutator [a, b] = ab - ba.
func Bracket(a, b Mat) Mat {
	return a.Mul(b).Add(b.Mul(a).Scale(big.NewRat(-1, 1)))
}

// flat lists the entries of a row by row.
func flat(a Mat) Vec {
	v := make(Vec, 0, len(a)*len(a))
	for i := range a {
		v = append(v, a[i]...)
	}
	return v
}

// echelon keeps a list of vectors in row echelon form, with the column of the leading entry of each row.
type echelon struct {
	rows  []Vec
	pivot []int
}

// reduce returns v minus its combination of the rows, which is 0 exactly when v lies in their span.
func (e *echelon) reduce(v Vec) Vec {
	w := make(Vec, len(v))
	for i := range v {
		w[i] = new(big.Rat).Set(v[i])
	}
	t := new(big.Rat)
	for r, row := range e.rows {
		c := e.pivot[r]
		if w[c].Sign() == 0 {
			continue
		}
		f := new(big.Rat).Quo(w[c], row[c])
		for j := range w {
			w[j].Sub(w[j], t.Mul(f, row[j]))
		}
	}
	return w
}

// add puts v into the echelon form and reports whether it was new, that is, not in the span of the rows.
func (e *echelon) add(v Vec) bool {
	w := e.reduce(v)
	for c := range w {
		if w[c].Sign() != 0 {
			e.rows = append(e.rows, w)
			e.pivot = append(e.pivot, c)
			return true
		}
	}
	return false
}

// Basis returns a basis of the span of ms, chosen among the ms in their order.
func Basis(ms []Mat) []Mat {
	var e echelon
	var b []Mat
	for _, m := range ms {
		if e.add(flat(m)) {
			b = append(b, m)
		}
	}
	return b
}

// BracketSpace returns a basis of [A, B], the span of the brackets [a, b] with a in A and b in B.
func BracketSpace(as, bs []Mat) []Mat {
	var all []Mat
	for _, a := range as {
		for _, b := range bs {
			all = append(all, Bracket(a, b))
		}
	}
	return Basis(all)
}

// DerivedSeries returns the dimensions of L^(0) = L, L^(1) = [L, L], L^(2), and so on, where L is the span
// of ls. It stops at the first term that is 0 or that equals the term before it; in the second case the
// series is constant from there on and L is not solvable.
func DerivedSeries(ls []Mat) []int {
	// region derived-series
	cur := Basis(ls)
	dims := []int{len(cur)}
	for len(cur) > 0 {
		next := BracketSpace(cur, cur) // L^(i+1) = [L^(i), L^(i)]
		dims = append(dims, len(next))
		if len(next) == len(cur) {
			break // L^(i+1) lies in L^(i) and has the same dimension, so the two are equal
		}
		cur = next
	}
	// endregion
	return dims
}

// LowerCentralSeries returns the dimensions of L^0 = L, L^1 = [L, L], L^2 = [L, L^1], and so on, where L is
// the span of ls. It stops at the first term that is 0 or that equals the term before it; in the second case
// L is not nilpotent.
func LowerCentralSeries(ls []Mat) []int {
	// region lower-central
	l := Basis(ls)
	cur := l
	dims := []int{len(cur)}
	for len(cur) > 0 {
		next := BracketSpace(l, cur) // L^(i+1) = [L, L^i]
		dims = append(dims, len(next))
		if len(next) == len(cur) {
			break
		}
		cur = next
	}
	// endregion
	return dims
}

// Center returns a basis of the center of the span L of ls: the x in L with [x, y] = 0 for all y in L.
func Center(ls []Mat) []Mat {
	l := Basis(ls)
	// x = sum c_k l_k is central when sum c_k [l_k, l_j] = 0 for every j: a linear system in the c_k.
	var rows []Vec // one column per k, one row per entry of every [., l_j]
	for j := range l {
		cols := make([]Vec, len(l))
		for k := range l {
			cols[k] = flat(Bracket(l[k], l[j]))
		}
		for r := range cols[0] {
			row := make(Vec, len(l))
			for k := range l {
				row[k] = cols[k][r]
			}
			rows = append(rows, row)
		}
	}
	var z []Mat
	for _, c := range nullSpace(rows, len(l)) {
		x := Zero(len(l[0]))
		for k := range l {
			x = x.Add(l[k].Scale(c[k]))
		}
		z = append(z, x)
	}
	return z
}

// nullSpace returns a basis of the vectors c of length n with row . c = 0 for all rows.
func nullSpace(rows []Vec, n int) []Vec {
	// Gauss-Jordan elimination to reduced row echelon form.
	m := make([]Vec, len(rows))
	for i, r := range rows {
		m[i] = make(Vec, n)
		for j := range r {
			m[i][j] = new(big.Rat).Set(r[j])
		}
	}
	var pivots []int
	t := new(big.Rat)
	r := 0
	for c := 0; c < n && r < len(m); c++ {
		p := -1
		for i := r; i < len(m); i++ {
			if m[i][c].Sign() != 0 {
				p = i
				break
			}
		}
		if p < 0 {
			continue
		}
		m[r], m[p] = m[p], m[r]
		inv := new(big.Rat).Inv(m[r][c])
		for j := range m[r] {
			m[r][j].Mul(m[r][j], inv)
		}
		for i := range m {
			if i != r && m[i][c].Sign() != 0 {
				f := new(big.Rat).Set(m[i][c])
				for j := range m[i] {
					m[i][j].Sub(m[i][j], t.Mul(f, m[r][j]))
				}
			}
		}
		pivots = append(pivots, c)
		r++
	}
	isPivot := make(map[int]int)
	for i, c := range pivots {
		isPivot[c] = i
	}
	var basis []Vec
	for free := 0; free < n; free++ {
		if _, ok := isPivot[free]; ok {
			continue
		}
		v := make(Vec, n)
		for j := range v {
			v[j] = new(big.Rat)
		}
		v[free].SetInt64(1)
		for c, i := range isPivot {
			v[c].Neg(m[i][free])
		}
		basis = append(basis, v)
	}
	return basis
}

// Coordinates returns the coordinates of x in the basis bs, which must span a space that contains x.
func Coordinates(bs []Mat, x Mat) Vec {
	// Solve sum c_k b_k = x: the columns are the b_k, the last column is x.
	n := len(bs)
	fx := flat(x)
	rows := make([]Vec, len(fx))
	fb := make([]Vec, n)
	for k := range bs {
		fb[k] = flat(bs[k])
	}
	for r := range fx {
		row := make(Vec, n+1)
		for k := 0; k < n; k++ {
			row[k] = fb[k][r]
		}
		row[n] = new(big.Rat).Neg(fx[r])
		rows[r] = row
	}
	ns := nullSpace(rows, n+1)
	for _, v := range ns {
		if v[n].Sign() != 0 {
			c := make(Vec, n)
			for k := range c {
				c[k] = new(big.Rat).Quo(v[k], v[n])
			}
			return c
		}
	}
	return nil
}

// Ad returns the matrices of ad x for the x in the basis ls, written in that basis: column j of the k-th
// matrix holds the coordinates of [l_k, l_j].
func Ad(ls []Mat) []Mat {
	n := len(ls)
	out := make([]Mat, n)
	for k := range ls {
		a := Zero(n)
		for j := range ls {
			c := Coordinates(ls, Bracket(ls[k], ls[j]))
			for i := range c {
				a[i][j].Set(c[i])
			}
		}
		out[k] = a
	}
	return out
}

// Borel returns the basis E_ij, i <= j, of b_n, the upper triangular n by n matrices.
func Borel(n int) []Mat {
	var b []Mat
	for i := 1; i <= n; i++ {
		for j := i; j <= n; j++ {
			b = append(b, Unit(n, i, j))
		}
	}
	return b
}

// StrictUpper returns the basis E_ij, i < j, of n_n, the strictly upper triangular n by n matrices.
func StrictUpper(n int) []Mat {
	var b []Mat
	for i := 1; i <= n; i++ {
		for j := i + 1; j <= n; j++ {
			b = append(b, Unit(n, i, j))
		}
	}
	return b
}

// SL2 returns the basis e, h, f of sl_2.
func SL2() []Mat {
	return []Mat{FromInts([][]int64{{0, 1}, {0, 0}}), FromInts([][]int64{{1, 0}, {0, -1}}), FromInts([][]int64{{0, 0}, {1, 0}})}
}

// ErrNotSolvable says that [L, L] = L, so that the proof of Lie's theorem has no ideal of codimension 1.
var ErrNotSolvable = errors.New("series: [L, L] = L, so L is not solvable")

// ErrNoRationalEigenvalue says that an operator met in the proof has no eigenvalue in Q.
var ErrNoRationalEigenvalue = errors.New("series: no rational eigenvalue")

// ErrNotInvariant says that a weight space was not invariant, which the invariance lemma forbids over Q.
var ErrNotInvariant = errors.New("series: weight space not invariant")

// CommonEigenvector returns a nonzero v with xv in Qv for every x in the span L of ls, and the numbers
// lambda(x) with xv = lambda(x) v for the x in ls. L must be solvable, and the eigenvalues met in the
// proof must be rational.
func CommonEigenvector(ls []Mat) (Vec, []*big.Rat, error) {
	n := len(ls[0])
	w := make([]Vec, n) // the whole space Q^n, which every x in L preserves
	for i := range w {
		w[i] = make(Vec, n)
		for j := range w[i] {
			w[i][j] = new(big.Rat)
		}
		w[i][i].SetInt64(1)
	}
	v, err := lieStep(Basis(ls), w)
	if err != nil {
		return nil, nil, err
	}
	lam := make([]*big.Rat, len(ls))
	for k, x := range ls {
		lam[k] = ratio(x.Apply(v), v)
	}
	return v, lam, nil
}

// lieStep finds a common eigenvector of the solvable algebra with basis l inside the subspace with basis w,
// which l preserves.
func lieStep(l []Mat, w []Vec) (Vec, error) {
	// region common-eigenvector
	if len(l) == 0 {
		return w[0], nil // L = 0: every nonzero vector will do
	}
	d := BracketSpace(l, l)
	if len(d) == len(l) {
		return nil, ErrNotSolvable
	}
	// K: [L, L] together with all but one of the basis vectors that complete it to a basis of L.
	// K contains [L, L], so it is an ideal of codimension 1, and z spans L modulo K.
	all := Basis(append(append([]Mat{}, d...), l...))
	k, z := all[:len(all)-1], all[len(all)-1]
	u, err := lieStep(k, w) // by induction, a common eigenvector u of K in w
	if err != nil {
		return nil, err
	}
	// The weight space of K for the weight of u: the vectors of w on which each a in K acts as lambda(a).
	ws := weightSpace(k, u, w)
	for _, x := range ws { // the invariance lemma: z maps the weight space into itself
		if !inSpan(ws, z.Apply(x)) {
			return nil, ErrNotInvariant
		}
	}
	return eigenvectorIn(z, ws) // an eigenvector of z in the weight space is one for all of L
	// endregion
}

// ratio returns the number t with a = t b, for a vector a that is a multiple of the nonzero vector b.
func ratio(a, b Vec) *big.Rat {
	for i := range b {
		if b[i].Sign() != 0 {
			return new(big.Rat).Quo(a[i], b[i])
		}
	}
	return nil
}

// combine returns sum c_j w_j.
func combine(c []*big.Rat, w []Vec) Vec {
	v := make(Vec, len(w[0]))
	t := new(big.Rat)
	for i := range v {
		v[i] = new(big.Rat)
		for j := range w {
			v[i].Add(v[i], t.Mul(c[j], w[j][i]))
		}
	}
	return v
}

// weightSpace returns a basis of the vectors x in the span of w with ax = lambda(a) x for every a in k,
// where lambda(a) is the eigenvalue of a on the common eigenvector u.
func weightSpace(k []Mat, u Vec, w []Vec) []Vec {
	var rows []Vec
	for _, a := range k {
		lam := ratio(a.Apply(u), u)
		cols := make([]Vec, len(w)) // (a - lambda(a)) w_j
		for j := range w {
			aw := a.Apply(w[j])
			for i := range aw {
				aw[i].Sub(aw[i], new(big.Rat).Mul(lam, w[j][i]))
			}
			cols[j] = aw
		}
		for i := range cols[0] {
			row := make(Vec, len(w))
			for j := range w {
				row[j] = cols[j][i]
			}
			rows = append(rows, row)
		}
	}
	if len(rows) == 0 {
		return w
	}
	var ws []Vec
	for _, c := range nullSpace(rows, len(w)) {
		ws = append(ws, combine(c, w))
	}
	return ws
}

// inSpan reports whether v lies in the span of the vectors w.
func inSpan(w []Vec, v Vec) bool {
	var e echelon
	for _, x := range w {
		e.add(x)
	}
	return !e.add(v)
}

// eigenvectorIn returns an eigenvector of z in the span of w, which z preserves, with a rational
// eigenvalue. It takes the Krylov vectors x, zx, z^2 x, ... of x = w[0] up to the first linear relation
// m(z)x = 0, finds a rational root mu of m, and returns q(z)x with q = m/(t - mu).
func eigenvectorIn(z Mat, w []Vec) (Vec, error) {
	x := w[0]
	kry := []Vec{x}
	var e echelon
	e.add(x)
	for {
		next := z.Apply(kry[len(kry)-1])
		if !e.add(next) {
			break
		}
		kry = append(kry, next)
	}
	// m(t) = t^r - sum c_i t^i with z^r x = sum c_i z^i x.
	r := len(kry)
	c := coordsVec(kry, z.Apply(kry[r-1]))
	m := make([]*big.Rat, r+1) // m[i] is the coefficient of t^i
	for i := 0; i < r; i++ {
		m[i] = new(big.Rat).Neg(c[i])
	}
	m[r] = big.NewRat(1, 1)
	mu, ok := rationalRoot(m)
	if !ok {
		return nil, ErrNoRationalEigenvalue
	}
	// q = m/(t - mu) by synthetic division, then v = q(z)x = sum q_i z^i x.
	q := make([]*big.Rat, r)
	acc := new(big.Rat)
	for i := r; i >= 1; i-- {
		acc = new(big.Rat).Add(m[i], new(big.Rat).Mul(acc, mu))
		q[i-1] = acc
	}
	return combine(q, kry), nil
}

// coordsVec returns the coordinates of v in the independent vectors kry, whose span contains v.
func coordsVec(kry []Vec, v Vec) []*big.Rat {
	n := len(kry)
	rows := make([]Vec, len(v))
	for i := range v {
		row := make(Vec, n+1)
		for j := range kry {
			row[j] = kry[j][i]
		}
		row[n] = new(big.Rat).Neg(v[i])
		rows[i] = row
	}
	for _, s := range nullSpace(rows, n+1) {
		if s[n].Sign() != 0 {
			c := make([]*big.Rat, n)
			for j := range c {
				c[j] = new(big.Rat).Quo(s[j], s[n])
			}
			return c
		}
	}
	return nil
}

// rationalRoot returns a rational root of the polynomial with coefficients m (m[i] for t^i), if it has one,
// by the rational root test on the polynomial with integer coefficients that clears the denominators.
func rationalRoot(m []*big.Rat) (*big.Rat, bool) {
	if m[0].Sign() == 0 {
		return new(big.Rat), true
	}
	den := big.NewInt(1)
	for _, a := range m {
		den.Mul(den, a.Denom())
	}
	a := make([]*big.Int, len(m))
	for i := range m {
		t := new(big.Rat).Mul(m[i], new(big.Rat).SetInt(den))
		a[i] = new(big.Int).Set(t.Num())
	}
	for _, p := range divisors(new(big.Int).Abs(a[0])) {
		for _, q := range divisors(new(big.Int).Abs(a[len(a)-1])) {
			for _, s := range []int64{1, -1} {
				cand := new(big.Rat).SetFrac(new(big.Int).Mul(p, big.NewInt(s)), q)
				if eval(m, cand).Sign() == 0 {
					return cand, true
				}
			}
		}
	}
	return nil, false
}

// divisors returns the positive divisors of n > 0, found by trial division.
func divisors(n *big.Int) []*big.Int {
	var ds []*big.Int
	for d := big.NewInt(1); d.Cmp(n) <= 0; d = new(big.Int).Add(d, big.NewInt(1)) {
		if new(big.Int).Mod(n, d).Sign() == 0 {
			ds = append(ds, d)
		}
	}
	return ds
}

// eval returns the value of the polynomial m at t.
func eval(m []*big.Rat, t *big.Rat) *big.Rat {
	v := new(big.Rat)
	for i := len(m) - 1; i >= 0; i-- {
		v.Mul(v, t)
		v.Add(v, m[i])
	}
	return v
}
