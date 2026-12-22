// Package brackets computes with small Lie algebras of matrices over Q: the structure constants of a
// basis, the Jacobi identity on all triples of basis vectors, and the derivation algebra as the kernel
// of a linear system. All arithmetic is exact, with math/big.Rat.
package brackets

import (
	"errors"
	"math/big"
)

// This file serves A9, Chapter 1, "Lie algebras and examples".

// Mat is a square matrix over Q, stored by rows.
type Mat [][]*big.Rat

// Table holds structure constants: C[i][j][k] is the coefficient of the basis vector k in [x_i, x_j].
type Table [][][]*big.Rat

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

// Unit returns the matrix unit E_ij of size n, with 1 in row i and column j, counting from 0.
func Unit(n, i, j int) Mat {
	m := Zero(n)
	m[i][j].SetInt64(1)
	return m
}

// Lin returns the combination a*x + b*y of two matrices of the same size.
func Lin(a int64, x Mat, b int64, y Mat) Mat {
	n := len(x)
	m := Zero(n)
	ra, rb := big.NewRat(a, 1), big.NewRat(b, 1)
	for i := range n {
		for j := range n {
			s := new(big.Rat).Mul(ra, x[i][j])
			m[i][j].Add(s, new(big.Rat).Mul(rb, y[i][j]))
		}
	}
	return m
}

// Mul returns the product xy.
func Mul(x, y Mat) Mat {
	n := len(x)
	m := Zero(n)
	t := new(big.Rat)
	for i := range n {
		for j := range n {
			for k := range n {
				m[i][j].Add(m[i][j], t.Mul(x[i][k], y[k][j]))
			}
		}
	}
	return m
}

// Bracket returns the commutator xy - yx.
func Bracket(x, y Mat) Mat {
	return Lin(1, Mul(x, y), -1, Mul(y, x))
}

// flatten lists the entries of a matrix row by row.
func flatten(x Mat) []*big.Rat {
	var v []*big.Rat
	for _, row := range x {
		v = append(v, row...)
	}
	return v
}

// ErrNotInSpan reports that a bracket of two basis matrices left their span, so the span is not closed.
var ErrNotInSpan = errors.New("brackets: a bracket is not in the span of the basis")

// rref brings the rows of a (copied) matrix to reduced row echelon form and returns it with the pivot columns.
func rref(a [][]*big.Rat) ([][]*big.Rat, []int) {
	m := make([][]*big.Rat, len(a))
	for i, row := range a {
		m[i] = make([]*big.Rat, len(row))
		for j, x := range row {
			m[i][j] = new(big.Rat).Set(x)
		}
	}
	var piv []int
	r := 0
	cols := 0
	if len(m) > 0 {
		cols = len(m[0])
	}
	for c := 0; c < cols && r < len(m); c++ {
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
			if i == r || m[i][c].Sign() == 0 {
				continue
			}
			f := new(big.Rat).Set(m[i][c])
			for j := range m[i] {
				m[i][j].Sub(m[i][j], new(big.Rat).Mul(f, m[r][j]))
			}
		}
		piv = append(piv, c)
		r++
	}
	return m, piv
}

// Coords returns the coordinates of x in the basis, or ErrNotInSpan.
func Coords(basis []Mat, x Mat) ([]*big.Rat, error) {
	n := len(basis)
	cols := make([][]*big.Rat, n)
	for i, b := range basis {
		cols[i] = flatten(b)
	}
	t := flatten(x)
	a := make([][]*big.Rat, len(t))
	for r := range t {
		a[r] = make([]*big.Rat, n+1)
		for c := range n {
			a[r][c] = cols[c][r]
		}
		a[r][n] = t[r]
	}
	m, piv := rref(a)
	c := make([]*big.Rat, n)
	for i := range c {
		c[i] = new(big.Rat)
	}
	for i, p := range piv {
		if p == n {
			return nil, ErrNotInSpan
		}
		c[p].Set(m[i][n])
	}
	return c, nil
}

// StructureConstants returns the table of a basis of linearly independent matrices whose span is closed
// under the bracket.
func StructureConstants(basis []Mat) (Table, error) {
	// region structure-constants
	n := len(basis)
	t := make(Table, n)
	for i := range n {
		t[i] = make([][]*big.Rat, n)
		for j := range n {
			c, err := Coords(basis, Bracket(basis[i], basis[j])) // solve sum_k c_k x_k = [x_i, x_j] over Q
			if err != nil {
				return nil, err
			}
			t[i][j] = c
		}
	}
	return t, nil
	// endregion
}

// bracketVec returns the bracket of two coordinate vectors under the table.
func bracketVec(t Table, u, v []*big.Rat) []*big.Rat {
	n := len(t)
	w := make([]*big.Rat, n)
	for k := range w {
		w[k] = new(big.Rat)
	}
	s := new(big.Rat)
	for i := range n {
		if u[i].Sign() == 0 {
			continue
		}
		for j := range n {
			if v[j].Sign() == 0 {
				continue
			}
			for k := range n {
				s.Mul(u[i], v[j])
				w[k].Add(w[k], s.Mul(s, t[i][j][k]))
			}
		}
	}
	return w
}

// unitVec returns the coordinate vector of the basis vector i.
func unitVec(n, i int) []*big.Rat {
	v := make([]*big.Rat, n)
	for k := range v {
		v[k] = new(big.Rat)
	}
	v[i].SetInt64(1)
	return v
}

// Jacobi tests the Jacobi identity on all n^3 triples of basis vectors. It returns the number of triples
// checked and the number of triples where the cyclic sum is not zero.
func Jacobi(t Table) (checked, failed int) {
	// region jacobi
	n := len(t)
	for i := range n {
		for j := range n {
			for k := range n {
				x, y, z := unitVec(n, i), unitVec(n, j), unitVec(n, k)
				a := bracketVec(t, x, bracketVec(t, y, z)) // [x, [y, z]]
				b := bracketVec(t, y, bracketVec(t, z, x)) // [y, [z, x]]
				c := bracketVec(t, z, bracketVec(t, x, y)) // [z, [x, y]]
				checked++
				for l := range n {
					s := new(big.Rat).Add(a[l], b[l])
					if s.Add(s, c[l]).Sign() != 0 {
						failed++
						break
					}
				}
			}
		}
	}
	return checked, failed
	// endregion
}

// Derivations returns a basis of Der L. A derivation D is stored as its n by n matrix of unknowns d,
// with D x_a = sum_b d[a][b] x_b, and each basis element is returned as such a matrix.
func Derivations(t Table) []Mat {
	// region derivations
	n := len(t)
	var rows [][]*big.Rat // one equation for each i, j and each coordinate l
	for i := range n {
		for j := range n {
			for l := range n {
				r := make([]*big.Rat, n*n)
				for k := range r {
					r[k] = new(big.Rat)
				}
				for k := range n { // D[x_i, x_j] = sum_k C[i][j][k] D x_k
					r[k*n+l].Add(r[k*n+l], t[i][j][k])
				}
				for a := range n { // minus [D x_i, x_j] and minus [x_i, D x_j]
					r[i*n+a].Sub(r[i*n+a], t[a][j][l])
					r[j*n+a].Sub(r[j*n+a], t[i][a][l])
				}
				rows = append(rows, r)
			}
		}
	}
	return kernel(rows, n)
	// endregion
}

// kernel returns a basis of the solutions in Q^(n*n) of the homogeneous system, each as an n by n matrix.
func kernel(rows [][]*big.Rat, n int) []Mat {
	m, piv := rref(rows)
	isPiv := make([]bool, n*n)
	for _, p := range piv {
		isPiv[p] = true
	}
	var out []Mat
	for f := range n * n {
		if isPiv[f] {
			continue
		}
		v := make([]*big.Rat, n*n)
		for k := range v {
			v[k] = new(big.Rat)
		}
		v[f].SetInt64(1)
		for i, p := range piv {
			v[p].Neg(m[i][f])
		}
		d := Zero(n)
		for a := range n {
			for b := range n {
				d[a][b] = v[a*n+b]
			}
		}
		out = append(out, d)
	}
	return out
}

// CenterDim returns the dimension of the center: the x with [x, x_j] = 0 for every j.
func CenterDim(t Table) int {
	n := len(t)
	var rows [][]*big.Rat
	for j := range n {
		for k := range n {
			r := make([]*big.Rat, n)
			for i := range n {
				r[i] = new(big.Rat).Set(t[i][j][k])
			}
			rows = append(rows, r)
		}
	}
	_, piv := rref(rows)
	return n - len(piv)
}

// DerivedDim returns the dimension of the derived algebra, the span of all [x_i, x_j].
func DerivedDim(t Table) int {
	var rows [][]*big.Rat
	for i := range t {
		for j := range t {
			rows = append(rows, t[i][j])
		}
	}
	_, piv := rref(rows)
	return len(piv)
}

// Ad returns the matrix of ad x_i in the basis: column j holds the coordinates of [x_i, x_j].
func Ad(t Table, i int) Mat {
	n := len(t)
	m := Zero(n)
	for j := range n {
		for k := range n {
			m[k][j].Set(t[i][j][k])
		}
	}
	return m
}

// SL2 returns the basis e, h, f of sl_2.
func SL2() []Mat {
	return []Mat{Unit(2, 0, 1), Lin(1, Unit(2, 0, 0), -1, Unit(2, 1, 1)), Unit(2, 1, 0)}
}

// SL3 returns the basis of sl_3 by the six matrix units E_ij with i != j, then E_11 - E_22 and E_22 - E_33.
func SL3() []Mat {
	var b []Mat
	for i := range 3 {
		for j := range 3 {
			if i != j {
				b = append(b, Unit(3, i, j))
			}
		}
	}
	return append(b, Lin(1, Unit(3, 0, 0), -1, Unit(3, 1, 1)), Lin(1, Unit(3, 1, 1), -1, Unit(3, 2, 2)))
}

// GL returns the basis of gl_n by the matrix units, row by row.
func GL(n int) []Mat {
	var b []Mat
	for i := range n {
		for j := range n {
			b = append(b, Unit(n, i, j))
		}
	}
	return b
}

// Heisenberg returns the basis x = E_12, y = E_23, z = E_13 of the strictly upper triangular 3 by 3 matrices.
func Heisenberg() []Mat {
	return []Mat{Unit(3, 0, 1), Unit(3, 1, 2), Unit(3, 0, 2)}
}

// B2 returns the basis E_11, E_12, E_22 of the upper triangular 2 by 2 matrices.
func B2() []Mat {
	return []Mat{Unit(2, 0, 0), Unit(2, 0, 1), Unit(2, 1, 1)}
}

// TwoDim returns the basis x = E_11, y = E_12 of the two-dimensional algebra with [x, y] = y.
func TwoDim() []Mat {
	return []Mat{Unit(2, 0, 0), Unit(2, 0, 1)}
}
