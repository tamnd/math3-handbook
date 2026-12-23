// Package liealgebra finds the Lie algebra of a group of matrices by linear
// algebra over the rational numbers, with its structure constants, its center
// and its Killing form (G12, Chapter 1).
package liealgebra

import "math/big"

// Matrix is a matrix with rational entries.
type Matrix [][]*big.Rat

// New returns the zero matrix with r rows and c columns.
func New(r, c int) Matrix {
	m := make(Matrix, r)
	for i := range m {
		m[i] = make([]*big.Rat, c)
		for j := range m[i] {
			m[i][j] = new(big.Rat)
		}
	}
	return m
}

// Ints returns the matrix with the given integer entries.
func Ints(rows ...[]int64) Matrix {
	m := New(len(rows), len(rows[0]))
	for i, r := range rows {
		for j, x := range r {
			m[i][j].SetInt64(x)
		}
	}
	return m
}

// Unit returns the n by n matrix with the entry x in place (i, j) and 0 elsewhere.
func Unit(n, i, j int, x int64) Matrix {
	m := New(n, n)
	m[i][j].SetInt64(x)
	return m
}

// addMul sets a = a + x y.
func addMul(a, x, y *big.Rat) {
	if x.Sign() != 0 && y.Sign() != 0 {
		a.Add(a, new(big.Rat).Mul(x, y))
	}
}

// Bracket returns XY - YX.
func Bracket(x, y Matrix) Matrix {
	n := len(x)
	b := New(n, n)
	for i := 0; i < n; i++ {
		for k := 0; k < n; k++ {
			minus := new(big.Rat).Neg(y[i][k])
			for j := 0; j < n; j++ {
				addMul(b[i][j], x[i][k], y[k][j])
				addMul(b[i][j], minus, x[k][j])
			}
		}
	}
	return b
}

// reduce brings the rows of m to reduced echelon form and returns the pivot columns.
func reduce(m Matrix) []int {
	var pivots []int
	if len(m) == 0 {
		return nil
	}
	r := 0
	for c := 0; c < len(m[0]) && r < len(m); c++ {
		p := r
		for p < len(m) && m[p][c].Sign() == 0 {
			p++
		}
		if p == len(m) {
			continue
		}
		m[r], m[p] = m[p], m[r]
		inv := new(big.Rat).Inv(m[r][c])
		var columns []int // the places of the nonzero entries of row r
		for j := range m[r] {
			if m[r][j].Sign() != 0 {
				m[r][j].Mul(m[r][j], inv)
				columns = append(columns, j)
			}
		}
		for i := range m {
			if i == r || m[i][c].Sign() == 0 {
				continue
			}
			f := new(big.Rat).Neg(m[i][c])
			for _, j := range columns {
				addMul(m[i][j], f, m[r][j])
			}
		}
		pivots = append(pivots, c)
		r++
	}
	return pivots
}

// NullSpace returns a basis of the solutions v in Q^n of m v = 0.
func NullSpace(m Matrix, n int) Matrix {
	pivots := reduce(m)
	isPivot := make([]bool, n)
	for _, c := range pivots {
		isPivot[c] = true
	}
	basis := Matrix{}
	for free := 0; free < n; free++ {
		if isPivot[free] {
			continue
		}
		v := New(1, n)[0]
		v[free].SetInt64(1)
		for r, c := range pivots {
			v[c].Neg(m[r][free])
		}
		basis = append(basis, v)
	}
	return basis
}

// Preserve returns the linear equations for the entries of X that say X^T S + S X = 0.
// The entry (k, l) of X is the unknown number k*n + l.
func Preserve(s Matrix) Matrix {
	n := len(s)
	eqs := New(n*n, n*n)
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			for k := 0; k < n; k++ {
				// the entry (i, j) of X^T S + S X is the sum over k of
				// X[k][i] S[k][j] + S[i][k] X[k][j]
				eqs[i*n+j][k*n+i].Add(eqs[i*n+j][k*n+i], s[k][j])
				eqs[i*n+j][k*n+j].Add(eqs[i*n+j][k*n+j], s[i][k])
			}
		}
	}
	return eqs
}

// Commute returns the equations that say XJ - JX = 0.
func Commute(jm Matrix) Matrix {
	n := len(jm)
	eqs := New(n*n, n*n)
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			for k := 0; k < n; k++ {
				e := eqs[i*n+j]
				e[i*n+k].Add(e[i*n+k], jm[k][j])
				e[k*n+j].Sub(e[k*n+j], jm[i][k])
			}
		}
	}
	return eqs
}

// Pairing returns the one equation that the sum of T[i][j] X[i][j] is 0.
// For T = I it says that the trace is 0.
func Pairing(t Matrix) Matrix {
	row := []*big.Rat{}
	for _, r := range t {
		for _, x := range r {
			row = append(row, new(big.Rat).Set(x))
		}
	}
	return Matrix{row}
}

// Algebra returns a basis of the n by n matrices that satisfy all the equations.
//
// region algebra
func Algebra(n int, equations ...Matrix) []Matrix {
	all := Matrix{}
	for _, e := range equations {
		all = append(all, e...)
	}
	basis := []Matrix{}
	for _, v := range NullSpace(all, n*n) {
		x := New(n, n)
		for i := range v {
			x[i/n][i%n].Set(v[i])
		}
		basis = append(basis, x)
	}
	return basis
}

// endregion

// Structure returns the numbers c[i][j][k] with [B_i, B_j] = sum over k of c[i][j][k] B_k,
// for linearly independent matrices B_i. It reports false if a bracket leaves the span.
func Structure(basis []Matrix) ([]Matrix, bool) {
	d := len(basis)
	if d == 0 {
		return nil, true
	}
	n := len(basis[0])
	// one row for each entry of a matrix; d columns for the basis, d*d for the brackets
	m := New(n*n, d+d*d)
	put := func(col int, x Matrix) {
		for i := 0; i < n; i++ {
			for j := 0; j < n; j++ {
				m[i*n+j][col].Set(x[i][j])
			}
		}
	}
	for i := range basis {
		put(i, basis[i])
		for j := range basis {
			put(d+i*d+j, Bracket(basis[i], basis[j]))
		}
	}
	pivots := reduce(m)
	if len(pivots) != d {
		return nil, false
	}
	c := make([]Matrix, d)
	for i := range c {
		c[i] = New(d, d)
		for j := range c[i] {
			for k := range c[i][j] {
				c[i][j][k].Set(m[k][d+i*d+j])
			}
		}
	}
	return c, true
}

// Center returns the coordinates of a basis of the center: the x with
// sum over i of x_i c[i][j][k] = 0 for all j and k.
func Center(c []Matrix) Matrix {
	d := len(c)
	eqs := New(d*d, d)
	for i := range c {
		for j := range c {
			for k := range c {
				eqs[j*d+k][i].Set(c[i][j][k])
			}
		}
	}
	return NullSpace(eqs, d)
}

// Killing returns the matrix of the Killing form.
func Killing(c []Matrix) Matrix {
	d := len(c)
	f := New(d, d)
	for i := range c {
		for j := range c {
			for a := range c {
				for b := range c {
					addMul(f[i][j], c[i][a][b], c[j][b][a])
				}
			}
		}
	}
	return f
}

// Signature returns the numbers of positive and of negative squares of a symmetric matrix.
func Signature(f Matrix) (plus, minus int) {
	n := len(f)
	a := New(n, n)
	for i := range f {
		for j := range f {
			a[i][j].Set(f[i][j])
		}
	}
	for len(a) > 0 {
		p, q := pivot(a)
		if p < 0 {
			return plus, minus
		}
		if p != q { // both diagonal entries are 0: replace x_p by x_p + x_q
			for j := range a {
				a[p][j].Add(a[p][j], a[q][j])
			}
			for i := range a {
				a[i][p].Add(a[i][p], a[i][q])
			}
		}
		if a[p][p].Sign() > 0 {
			plus++
		} else {
			minus++
		}
		rest := New(len(a)-1, len(a)-1)
		for i, r := 0, 0; i < len(a); i++ {
			if i == p {
				continue
			}
			g := new(big.Rat).Quo(a[i][p], a[p][p])
			g.Neg(g)
			for j, s := 0, 0; j < len(a); j++ {
				if j == p {
					continue
				}
				rest[r][s].Set(a[i][j])
				addMul(rest[r][s], g, a[p][j])
				s++
			}
			r++
		}
		a = rest
	}
	return plus, minus
}

// pivot returns a place of a nonzero entry of a, on the diagonal if there is one.
func pivot(a Matrix) (int, int) {
	for i := range a {
		if a[i][i].Sign() != 0 {
			return i, i
		}
	}
	for i := range a {
		for j := range a {
			if a[i][j].Sign() != 0 {
				return i, j
			}
		}
	}
	return -1, -1
}
