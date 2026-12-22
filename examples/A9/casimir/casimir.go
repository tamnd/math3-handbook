// Package casimir computes dual bases for a trace form, Casimir operators, and complements of submodules, for modules
// of a Lie algebra that are given by matrices. All arithmetic is exact, with big.Rat.
package casimir

import (
	"errors"
	"math/big"

	"github.com/tamnd/math3-handbook/examples/A9/algebras"
)

// This file serves A9, Chapter 5, "Semisimple algebras and Weyl's complete reducibility theorem".

// Matrix is a matrix of rational numbers.
type Matrix = algebras.Matrix

// Module is a module of a Lie algebra with a basis x_1, ..., x_d: entry i is the matrix of the action of x_i.
type Module []Matrix

// ErrNoSolution says that a linear system has no solution.
var ErrNoSolution = errors.New("casimir: the linear system has no solution")

// Solve returns one solution of the linear system with the given rows and right sides.
func Solve(rows [][]*big.Rat, rhs []*big.Rat, n int) ([]*big.Rat, error) {
	ext := make([][]*big.Rat, len(rows))
	for i, r := range rows {
		ext[i] = append(append([]*big.Rat{}, r...), new(big.Rat).Neg(rhs[i]))
	}
	for _, v := range algebras.NullSpace(ext, n+1) {
		if v[n].Sign() != 0 { // a vector (x, t) with t != 0 gives the solution x / t
			x := make([]*big.Rat, n)
			for j := range x {
				x[j] = new(big.Rat).Quo(v[j], v[n])
			}
			return x, nil
		}
	}
	return nil, ErrNoSolution
}

// Gram returns the matrix of the trace form of the module: entry (i, j) is tr(x_i x_j).
func Gram(m Module) Matrix {
	g := algebras.Zero(len(m), len(m))
	for i := range m {
		for j := range m {
			g[i][j] = algebras.TraceOfProduct(m[i], m[j])
		}
	}
	return g
}

// Dual returns the matrix q of the dual basis for a nondegenerate symmetric form with the matrix g: the dual vector
// y_i is the sum of q[i][j] x_j over j.
func Dual(g Matrix) (Matrix, error) {
	d := len(g)
	id, q := algebras.Identity(d), make(Matrix, d)
	// region dual
	for i := range d {
		row, err := Solve(g, id[i], d) // form(x_k, y_i) = 1 for k = i and 0 for k != i
		if err != nil {
			return nil, err // the form is degenerate
		}
		q[i] = row
	}
	return q, nil
	// endregion
}

// scaledAdd adds t times b to a.
func scaledAdd(a, b Matrix, t *big.Rat) {
	for i := range a {
		for j := range a[i] {
			a[i][j].Add(a[i][j], new(big.Rat).Mul(t, b[i][j]))
		}
	}
}

// Casimir returns the matrix of the sum of x_i y_i on the module w, where q is the matrix of the dual basis.
func Casimir(q Matrix, w Module) Matrix {
	n := len(w[0])
	// region casimir
	c := algebras.Zero(n, n)
	for i := range w {
		y := algebras.Zero(n, n) // the matrix of y_i on w
		for j := range w {
			scaledAdd(y, w[j], q[i][j])
		}
		c = algebras.Add(c, algebras.Mul(w[i], y), 1)
	}
	return c
	// endregion
}

// Scalar returns t when the matrix is t times the identity.
func Scalar(c Matrix) (*big.Rat, bool) {
	t := algebras.Zero(len(c), len(c))
	scaledAdd(t, algebras.Identity(len(c)), c[0][0])
	return c[0][0], algebras.Equal(c, t)
}

// Complement returns a basis of a submodule that is a complement of the submodule spanned by the independent vectors
// w_1, ..., w_r. It solves the linear equations for an r x n matrix p of coordinates: p is the identity on the w_k, and
// p x_i = a_i p, where a_i is the matrix of x_i on the span of the w_k.
func Complement(m Module, w [][]*big.Rat) ([][]*big.Rat, error) {
	n, r := len(m[0]), len(w)
	incl := algebras.Transpose(w) // the columns are the w_k
	var rows [][]*big.Rat
	var rhs []*big.Rat
	equation := func() []*big.Rat {
		row := algebras.Zero(1, r*n)[0]
		rows = append(rows, row)
		return row
	}
	for a := range r {
		for k := range r { // entry (a, k) of p W = 1
			row := equation()
			for j := range n {
				row[a*n+j].Set(incl[j][k])
			}
			rhs = append(rhs, algebras.Identity(r)[a][k])
		}
	}
	for _, x := range m {
		act, err := restrict(x, incl) // x W = W act
		if err != nil {
			return nil, err // the span of the w_k is not a submodule
		}
		// region complement
		for a := range r {
			for j := range n { // entry (a, j) of p x - act p = 0
				row := equation()
				for b := range n {
					row[a*n+b].Add(row[a*n+b], x[b][j])
				}
				for b := range r {
					row[b*n+j].Sub(row[b*n+j], act[a][b])
				}
				rhs = append(rhs, new(big.Rat))
			}
		}
		// endregion
	}
	p, err := Solve(rows, rhs, r*n)
	if err != nil {
		return nil, err // no complement exists
	}
	pm := make([][]*big.Rat, r)
	for a := range r {
		pm[a] = p[a*n : (a+1)*n]
	}
	return algebras.NullSpace(pm, n), nil
}

// restrict returns the matrix a with x incl = incl a.
func restrict(x, incl Matrix) (Matrix, error) {
	r := len(incl[0])
	im := algebras.Transpose(algebras.Mul(x, incl))
	cols := make(Matrix, r)
	for k := range r {
		c, err := Solve(incl, im[k], r)
		if err != nil {
			return nil, err
		}
		cols[k] = c
	}
	return algebras.Transpose(cols), nil
}

// Natural returns the module of column vectors of a Lie algebra of matrices.
func Natural(l algebras.Algebra) Module { return Module(l.Basis) }

// Adjoint returns the adjoint module.
func Adjoint(l algebras.Algebra) Module {
	m := make(Module, l.Dim())
	for i, x := range l.Basis {
		m[i] = l.Ad(x)
	}
	return m
}

// V returns the module V(m) of sl_2 with the basis v_0, ..., v_m, as the matrices of e, h and f:
// e v_i = (m - i + 1) v_{i-1}, h v_i = (m - 2i) v_i and f v_i = (i + 1) v_{i+1}.
func V(m int) Module {
	e, h, f := algebras.Zero(m+1, m+1), algebras.Zero(m+1, m+1), algebras.Zero(m+1, m+1)
	for i := 0; i <= m; i++ {
		h[i][i].SetInt64(int64(m - 2*i))
		if i > 0 {
			e[i-1][i].SetInt64(int64(m - i + 1))
			f[i][i-1].SetInt64(int64(i))
		}
	}
	return Module{e, h, f}
}

// Dualize returns the dual module, with the matrices -x^T.
func Dualize(m Module) Module {
	d := make(Module, len(m))
	for i, x := range m {
		t := algebras.Transpose(x)
		d[i] = algebras.Add(algebras.Zero(len(t), len(t)), t, -1)
	}
	return d
}

// Tensor returns the tensor product of two modules, with the basis v_a (x) w_b in lexicographic order.
func Tensor(v, w Module) Module {
	t := make(Module, len(v))
	for i := range v {
		t[i] = algebras.Add(kron(v[i], algebras.Identity(len(w[i]))), kron(algebras.Identity(len(v[i])), w[i]), 1)
	}
	return t
}

func kron(a, b Matrix) Matrix {
	n, m := len(a), len(b)
	k := algebras.Zero(n*m, n*m)
	for i := range k {
		for j := range k {
			k[i][j].Mul(a[i/m][j/m], b[i%m][j%m])
		}
	}
	return k
}

// Multiplicities returns the numbers n_m with V isomorphic to the direct sum of n_m copies of V(m), from the
// dimensions of the eigenspaces of h: n_m = dim V_m - dim V_{m+2}. The matrix h must be diagonal.
func Multiplicities(h Matrix) map[int]int {
	dim, n := map[int]int{}, map[int]int{}
	for i := range h {
		dim[int(h[i][i].Num().Int64())]++
	}
	for m, d := range dim {
		if m >= 0 && d > dim[m+2] {
			n[m] = d - dim[m+2]
		}
	}
	return n
}
