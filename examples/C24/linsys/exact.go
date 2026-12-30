package linsys

import "math/big"

// Rat is a dense matrix of rational numbers, stored by rows. The functions
// of this file are exact, so a rank does not depend on a tolerance.
type Rat [][]*big.Rat

// NewRat returns the r by c zero matrix.
func NewRat(r, c int) Rat {
	m := make(Rat, r)
	for i := range m {
		m[i] = make([]*big.Rat, c)
		for j := range m[i] {
			m[i][j] = new(big.Rat)
		}
	}
	return m
}

// Ints returns the rational matrix with the given integer entries.
func Ints(rows [][]int64) Rat {
	m := NewRat(len(rows), len(rows[0]))
	for i := range rows {
		for j, v := range rows[i] {
			m[i][j].SetInt64(v)
		}
	}
	return m
}

// IdentityRat returns the n by n identity matrix.
func IdentityRat(n int) Rat {
	m := NewRat(n, n)
	for i := range m {
		m[i][i].SetInt64(1)
	}
	return m
}

// MulRat returns the product a b.
func MulRat(a, b Rat) Rat {
	c := NewRat(len(a), len(b[0]))
	for i := range a {
		for k := range b {
			for j := range b[k] {
				c[i][j].Add(c[i][j], new(big.Rat).Mul(a[i][k], b[k][j]))
			}
		}
	}
	return c
}

// EqualRat reports whether a and b have the same entries.
func EqualRat(a, b Rat) bool {
	if len(a) != len(b) {
		return false
	}
	for i := range a {
		if len(a[i]) != len(b[i]) {
			return false
		}
		for j := range a[i] {
			if a[i][j].Cmp(b[i][j]) != 0 {
				return false
			}
		}
	}
	return true
}

// Block returns the rows r0 to r1-1 and the columns c0 to c1-1 of a.
func Block(a Rat, r0, r1, c0, c1 int) Rat {
	m := NewRat(r1-r0, c1-c0)
	for i := range m {
		for j := range m[i] {
			m[i][j].Set(a[r0+i][c0+j])
		}
	}
	return m
}

// beside returns the matrix [a, b].
func beside(a, b Rat) Rat {
	m := NewRat(len(a), len(a[0])+len(b[0]))
	for i := range a {
		for j := range a[i] {
			m[i][j].Set(a[i][j])
		}
		for j := range b[i] {
			m[i][len(a[i])+j].Set(b[i][j])
		}
	}
	return m
}

// reduce returns the reduced row echelon form of a and its pivot columns.
func reduce(a Rat) (Rat, []int) {
	m := Block(a, 0, len(a), 0, len(a[0]))
	var pivots []int
	for c := 0; c < len(m[0]) && len(pivots) < len(m); c++ {
		r := len(pivots)
		p := r
		for p < len(m) && m[p][c].Sign() == 0 {
			p++
		}
		if p == len(m) {
			continue
		}
		m[r], m[p] = m[p], m[r]
		inv := new(big.Rat).Inv(m[r][c])
		for j := range m[r] {
			m[r][j].Mul(m[r][j], inv)
		}
		for i := range m {
			if i == r || m[i][c].Sign() == 0 {
				continue
			}
			f := new(big.Rat).Set(m[i][c])
			for j := range m[i] {
				m[i][j].Sub(m[i][j], new(big.Rat).Mul(f, m[r][j]))
			}
		}
		pivots = append(pivots, c)
	}
	return m, pivots
}

// RankRat returns the rank of a.
func RankRat(a Rat) int {
	_, p := reduce(a)
	return len(p)
}

// InverseRat returns the inverse of the invertible square matrix a.
func InverseRat(a Rat) Rat {
	n := len(a)
	m, p := reduce(beside(a, IdentityRat(n)))
	for i := range p {
		if p[i] != i {
			panic("linsys: the matrix is not invertible")
		}
	}
	return Block(m, 0, n, n, 2*n)
}

// CtrbRat returns the controllability matrix [B, AB, ..., A^{n-1} B].
func CtrbRat(a, b Rat) Rat {
	c, p := b, b
	for k := 1; k < len(a); k++ {
		p = MulRat(a, p)
		c = beside(c, p)
	}
	return c
}

// Decompose returns the size r of the controllable part and the matrices
// S, S^{-1} A S and S^{-1} B of thm:ctrb-decomposition. The first r columns
// of S are columns of the controllability matrix, the others unit vectors.
func Decompose(a, b Rat) (r int, s, ta, tb Rat) {
	n := len(a)
	c := CtrbRat(a, b)
	r = RankRat(c)
	all := beside(c, IdentityRat(n))
	_, pivots := reduce(all)
	s = NewRat(n, n)
	for j, p := range pivots {
		for i := 0; i < n; i++ {
			s[i][j].Set(all[i][p])
		}
	}
	inv := InverseRat(s)
	return r, s, MulRat(inv, MulRat(a, s)), MulRat(inv, b)
}

// CharPoly returns a_1, ..., a_n for det(sI - A) = s^n + a_1 s^{n-1} + ...
// + a_n, by the recursion M_1 = I, a_k = -tr(A M_k)/k, M_{k+1} = A M_k + a_k I.
func CharPoly(a Rat) []*big.Rat {
	n := len(a)
	m := IdentityRat(n)
	coef := make([]*big.Rat, n)
	for k := 1; k <= n; k++ {
		m = MulRat(a, m)
		t := new(big.Rat)
		for i := range m {
			t.Add(t, m[i][i])
		}
		coef[k-1] = t.Mul(t, big.NewRat(-1, int64(k)))
		for i := range m {
			m[i][i].Add(m[i][i], coef[k-1])
		}
	}
	return coef
}

// ControllerForm returns the matrices S and A_c = S^{-1} A S of
// thm:ctrb-companion for a controllable pair (A, b) with one input. The
// columns of S are v_n = b and v_k = A v_{k+1} + a_{n-k} b. The value ok is
// false when b has more than one column or the pair is not controllable.
func ControllerForm(a, b Rat) (s, ac Rat, ok bool) {
	n := len(a)
	if len(b[0]) != 1 || RankRat(CtrbRat(a, b)) < n {
		return nil, nil, false
	}
	coef := CharPoly(a)
	s, ac = NewRat(n, n), NewRat(n, n)
	v := b
	for k := n; k >= 1; k-- {
		for i := range v {
			s[i][k-1].Set(v[i][0])
		}
		ac[n-1][k-1].Neg(coef[n-k])
		if k == 1 {
			break
		}
		ac[k-2][k-1].SetInt64(1)
		v = MulRat(a, v)
		for i := range v {
			v[i][0].Add(v[i][0], new(big.Rat).Mul(coef[n-k], b[i][0]))
		}
	}
	return s, ac, true
}

// GramianBlock returns W_T without a quadrature. The exponential of
// T [[-A, B B^T], [0, A^T]] has the blocks G (upper right) and F = e^{A^T T}
// (lower right), and W_T = F^T G.
func GramianBlock(a, b Matrix, T float64) Matrix {
	n := len(a)
	q := Mul(b, Transpose(b))
	m := New(2*n, 2*n)
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			m[i][j] = -T * a[i][j]
			m[i][n+j] = T * q[i][j]
			m[n+i][n+j] = T * a[j][i]
		}
	}
	e := Expm(m)
	f, g := New(n, n), New(n, n)
	for i := 0; i < n; i++ {
		copy(g[i], e[i][n:])
		copy(f[i], e[n+i][n:])
	}
	return Mul(Transpose(f), g)
}
