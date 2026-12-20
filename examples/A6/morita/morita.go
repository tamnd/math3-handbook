// Package morita computes the two passages of the Morita theorem for matrix
// rings, for Chapter 14 of A6 Modules. All modules are vector spaces over F_p
// of finite dimension.
//
// A module over the free algebra R = F_p<t_1, ..., t_s> is a space F_p^d with
// s matrices, the actions of t_1, ..., t_s. A module over M_n(R) is a space
// F_p^D with the n^2 matrices of the units E_ij and the s matrices of the
// scalars t_k I. Columns sends M to M^n, and Corner sends N to E_11 N. The
// function Glue gives the isomorphism (E_11 N)^n -> N. Basic finds the basic
// algebra e R e of a product of matrix rings over F_p. Each result is checked
// before it is returned.
//
// The text prints the parts of a file between a line
// "// region <name>" and the next line "// endregion".
package morita

import (
	"errors"
	"fmt"
)

// Mat is a matrix over F_p, stored by rows.
type Mat [][]int

// Zero returns the r x c zero matrix.
func Zero(r, c int) Mat {
	m := make(Mat, r)
	for i := range m {
		m[i] = make([]int, c)
	}
	return m
}

// Ident returns the d x d identity matrix.
func Ident(d int) Mat {
	m := Zero(d, d)
	for i := range d {
		m[i][i] = 1
	}
	return m
}

func rows(a Mat) int { return len(a) }

func cols(a Mat) int {
	if len(a) == 0 {
		return 0
	}
	return len(a[0])
}

func mod(x, p int) int {
	if x %= p; x < 0 {
		x += p
	}
	return x
}

// Mul returns the product ab over F_p.
func Mul(p int, a, b Mat) Mat {
	c := Zero(rows(a), cols(b))
	for i := range rows(a) {
		for k := range cols(a) {
			if a[i][k] == 0 {
				continue
			}
			for j := range cols(b) {
				c[i][j] = (c[i][j] + a[i][k]*b[k][j]) % p
			}
		}
	}
	return c
}

// Equal reports whether a = b over F_p.
func Equal(p int, a, b Mat) bool {
	if rows(a) != rows(b) || cols(a) != cols(b) {
		return false
	}
	for i := range a {
		for j := range a[i] {
			if mod(a[i][j]-b[i][j], p) != 0 {
				return false
			}
		}
	}
	return true
}

// rref brings a copy of a to reduced row echelon form, and returns it with
// the list of pivot columns.
func rref(p int, a Mat) (Mat, []int) {
	m := Zero(rows(a), cols(a))
	for i := range a {
		for j := range a[i] {
			m[i][j] = mod(a[i][j], p)
		}
	}
	var piv []int
	r := 0
	for c := 0; c < cols(m) && r < rows(m); c++ {
		k := r
		for k < rows(m) && m[k][c] == 0 {
			k++
		}
		if k == rows(m) {
			continue
		}
		m[r], m[k] = m[k], m[r]
		inv := inverse(p, m[r][c])
		for j := range m[r] {
			m[r][j] = m[r][j] * inv % p
		}
		for i := range m {
			if i != r && m[i][c] != 0 {
				f := m[i][c]
				for j := range m[i] {
					m[i][j] = mod(m[i][j]-f*m[r][j], p)
				}
			}
		}
		piv = append(piv, c)
		r++
	}
	return m, piv
}

func inverse(p, x int) int {
	r, b, e := 1, mod(x, p), p-2
	for ; e > 0; e >>= 1 {
		if e&1 == 1 {
			r = r * b % p
		}
		b = b * b % p
	}
	return r
}

// Rank returns the rank of a over F_p.
func Rank(p int, a Mat) int {
	_, piv := rref(p, a)
	return len(piv)
}

// image returns a matrix whose columns are a basis of the column space of a:
// the pivot columns of a.
func image(p int, a Mat) Mat {
	_, piv := rref(p, a)
	b := Zero(rows(a), len(piv))
	for i := range rows(a) {
		for j, c := range piv {
			b[i][j] = mod(a[i][c], p)
		}
	}
	return b
}

// solve returns x with bx = y, for b with independent columns, or an error
// when y is not in the column space of b.
func solve(p int, b, y Mat) (Mat, error) {
	aug := Zero(rows(b), cols(b)+cols(y))
	for i := range rows(b) {
		copy(aug[i], b[i])
		copy(aug[i][cols(b):], y[i])
	}
	m, piv := rref(p, aug)
	for k, c := range piv {
		if c >= cols(b) || c != k {
			return nil, errors.New("morita: not in the column space")
		}
	}
	x := Zero(cols(b), cols(y))
	for i := range cols(b) {
		copy(x[i], m[i][cols(b):])
	}
	return x, nil
}

// Module is a module over F_p<t_1, ..., t_s>: the space F_p^d with the
// actions Gens[k] of the t_k.
type Module struct {
	P, D int
	Gens []Mat
}

// MatModule is a module over M_n(F_p<t_1, ..., t_s>): the space F_p^D with
// the actions E[i][j] of the units E_ij and Gens[k] of the scalars t_k I.
type MatModule struct {
	P, N, D int
	E       [][]Mat
	Gens    []Mat
}

// Check tests the relations of M_n(R) on N: E_ij E_kl = [j = k] E_il, the
// E_ii add up to 1, and each t_k I commutes with each E_ij.
func (m MatModule) Check() error {
	p, n := m.P, m.N
	sum := Zero(m.D, m.D)
	for i := range n {
		for j := range n {
			for k := range n {
				for l := range n {
					want := Zero(m.D, m.D)
					if j == k {
						want = m.E[i][l]
					}
					if !Equal(p, Mul(p, m.E[i][j], m.E[k][l]), want) {
						return fmt.Errorf("morita: E_%d%d E_%d%d is wrong", i+1, j+1, k+1, l+1)
					}
				}
			}
			for _, t := range m.Gens {
				if !Equal(p, Mul(p, t, m.E[i][j]), Mul(p, m.E[i][j], t)) {
					return fmt.Errorf("morita: a scalar does not commute with E_%d%d", i+1, j+1)
				}
			}
		}
		for r := range m.D {
			for c := range m.D {
				sum[r][c] = (sum[r][c] + m.E[i][i][r][c]) % p
			}
		}
	}
	if !Equal(p, sum, Ident(m.D)) {
		return errors.New("morita: the E_ii do not add up to 1")
	}
	return nil
}

// block returns the n x n block matrix with b in block (i, j) and 0 elsewhere.
func block(n, i, j int, b Mat) Mat {
	d := rows(b)
	m := Zero(n*d, n*d)
	for r := range d {
		copy(m[i*d+r][j*d:j*d+d], b[r])
	}
	return m
}

// Columns returns the module M^n of columns over M_n(R): E_ij moves the
// entry in place j to place i, and t_k acts on each entry.
func Columns(m Module, n int) MatModule {
	c := MatModule{P: m.P, N: n, D: n * m.D}
	c.E = make([][]Mat, n)
	for i := range n {
		c.E[i] = make([]Mat, n)
		for j := range n {
			c.E[i][j] = block(n, i, j, Ident(m.D))
		}
	}
	for _, t := range m.Gens {
		g := Zero(c.D, c.D)
		for i := range n {
			g = addTo(m.P, g, block(n, i, i, t))
		}
		c.Gens = append(c.Gens, g)
	}
	return c
}

func addTo(p int, a, b Mat) Mat {
	for i := range a {
		for j := range a[i] {
			a[i][j] = (a[i][j] + b[i][j]) % p
		}
	}
	return a
}

// region corner

// Corner returns the R-module E_11 N with a basis B of it, the columns of a
// D x d matrix. The action of t_k on E_11 N is the matrix T with BT = t_k B.
func Corner(m MatModule) (Module, Mat, error) {
	if err := m.Check(); err != nil {
		return Module{}, nil, err
	}
	b := image(m.P, m.E[0][0]) // a basis of E_11 N
	c := Module{P: m.P, D: cols(b)}
	for _, t := range m.Gens {
		tb, err := solve(m.P, b, Mul(m.P, t, b))
		if err != nil {
			return Module{}, nil, errors.New("morita: E_11 N is not stable")
		}
		c.Gens = append(c.Gens, tb)
	}
	return c, b, nil
}

// endregion

// region glue

// Glue returns the matrix of (x_1, ..., x_n) -> E_11 x_1 + E_21 x_2 + ... +
// E_n1 x_n from (E_11 N)^n to N, with x_j written in the basis B of Corner.
// It checks that the matrix is invertible and that it carries the action of
// M_n(R) on the columns to the action on N.
func Glue(m MatModule) (Mat, error) {
	c, b, err := Corner(m)
	if err != nil {
		return nil, err
	}
	d := c.D
	if m.N*d != m.D {
		return nil, fmt.Errorf("morita: dim N = %d is not %d dim E_11 N", m.D, m.N)
	}
	phi := Zero(m.D, m.D)
	for j := range m.N {
		col := Mul(m.P, m.E[j][0], b) // the image of block j
		for r := range m.D {
			copy(phi[r][j*d:j*d+d], col[r])
		}
	}
	if err := IsoCheck(Columns(c, m.N), m, phi); err != nil {
		return nil, err
	}
	return phi, nil
}

// endregion

// IsoCheck tests that phi is an isomorphism from a to b: it is invertible,
// phi E_ij = E_ij phi, and phi t_k = t_k phi.
func IsoCheck(a, b MatModule, phi Mat) error {
	p := a.P
	if a.N != b.N || a.D != b.D || len(a.Gens) != len(b.Gens) {
		return errors.New("morita: the modules have different shapes")
	}
	if Rank(p, phi) != a.D {
		return errors.New("morita: the map is not invertible")
	}
	for i := range a.N {
		for j := range a.N {
			if !Equal(p, Mul(p, phi, a.E[i][j]), Mul(p, b.E[i][j], phi)) {
				return fmt.Errorf("morita: the map does not respect E_%d%d", i+1, j+1)
			}
		}
	}
	for k := range a.Gens {
		if !Equal(p, Mul(p, phi, a.Gens[k]), Mul(p, b.Gens[k], phi)) {
			return fmt.Errorf("morita: the map does not respect t_%d", k+1)
		}
	}
	return nil
}

// Basic is the result of BasicAlgebra.
type Basic struct {
	DimR, DimRER, DimERE int
	E                    Mat
}

// spanDim returns the dimension of the span of the matrices, read as vectors.
func spanDim(p int, ms []Mat) int {
	if len(ms) == 0 {
		return 0
	}
	v := Zero(len(ms), rows(ms[0])*cols(ms[0]))
	for k, m := range ms {
		for i := range m {
			copy(v[k][i*cols(m):], m[i])
		}
	}
	return Rank(p, v)
}

// Product returns the basis E_ij of each block of R = M_{n_1}(F_p) x ... x
// M_{n_r}(F_p), written as block diagonal N x N matrices, N = n_1 + ... + n_r.
func Product(ns []int) []Mat {
	size := 0
	for _, n := range ns {
		size += n
	}
	var basis []Mat
	off := 0
	for _, n := range ns {
		for i := range n {
			for j := range n {
				m := Zero(size, size)
				m[off+i][off+j] = 1
				basis = append(basis, m)
			}
		}
		off += n
	}
	return basis
}

// region basic

// BasicAlgebra checks that e is an idempotent of the algebra R with the given
// basis, that ReR = R, and that eRe is commutative, and returns the
// dimensions of R, ReR and eRe.
func BasicAlgebra(p int, basis []Mat, e Mat) (Basic, error) {
	res := Basic{DimR: spanDim(p, basis), E: e}
	if !Equal(p, Mul(p, e, e), e) || spanDim(p, append(basis[:len(basis):len(basis)], e)) != res.DimR {
		return res, errors.New("morita: e is not an idempotent of R")
	}
	var rer, ere []Mat
	for _, a := range basis {
		ae := Mul(p, a, e)
		ere = append(ere, Mul(p, e, ae))
		for _, b := range basis {
			rer = append(rer, Mul(p, ae, b))
		}
	}
	res.DimRER, res.DimERE = spanDim(p, rer), spanDim(p, ere)
	if res.DimRER != res.DimR {
		return res, fmt.Errorf("morita: ReR has dimension %d, not %d", res.DimRER, res.DimR)
	}
	for _, x := range ere {
		for _, y := range ere {
			if !Equal(p, Mul(p, x, y), Mul(p, y, x)) {
				return res, errors.New("morita: eRe is not commutative")
			}
		}
	}
	return res, nil
}

// endregion

// CornerIdempotent returns the idempotent of Product(ns) with one 1 in the
// corner (1, 1) of each block.
func CornerIdempotent(ns []int) Mat {
	size := 0
	for _, n := range ns {
		size += n
	}
	e := Zero(size, size)
	off := 0
	for _, n := range ns {
		e[off][off] = 1
		off += n
	}
	return e
}
