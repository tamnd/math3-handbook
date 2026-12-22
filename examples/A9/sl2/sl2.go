// Package sl2 builds the modules of the Lie algebra sl_2 as triples of rational matrices, splits a module
// into irreducible ones from its weights, and computes the central operator c = ef + fe + h^2/2.
//
// This file serves A9, Chapter 2, "The representations of sl_2".
package sl2

import "math/big"

// Mat is a matrix with rational entries, a slice of rows.
type Mat [][]*big.Rat

// Module is a module of sl_2: the matrices of e, h and f on one basis.
type Module struct{ E, H, F Mat }

// Zero returns the n by n matrix of zeros.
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

// Unit returns the n by n identity matrix.
func Unit(n int) Mat {
	m := Zero(n)
	for i := range m {
		m[i][i].SetInt64(1)
	}
	return m
}

// Add returns a + b.
func Add(a, b Mat) Mat {
	c := Zero(len(a))
	for i := range a {
		for j := range a[i] {
			c[i][j].Add(a[i][j], b[i][j])
		}
	}
	return c
}

// Scale returns s a.
func Scale(s *big.Rat, a Mat) Mat {
	c := Zero(len(a))
	for i := range a {
		for j := range a[i] {
			c[i][j].Mul(s, a[i][j])
		}
	}
	return c
}

// Mul returns the matrix product ab.
func Mul(a, b Mat) Mat {
	c := Zero(len(a))
	t := new(big.Rat)
	for i := range a {
		for k := range b {
			if a[i][k].Sign() == 0 {
				continue
			}
			for j := range b[k] {
				if b[k][j].Sign() != 0 {
					c[i][j].Add(c[i][j], t.Mul(a[i][k], b[k][j]))
				}
			}
		}
	}
	return c
}

// Bracket returns [a, b] = ab - ba.
func Bracket(a, b Mat) Mat {
	return Add(Mul(a, b), Scale(big.NewRat(-1, 1), Mul(b, a)))
}

// Equal reports whether a = b.
func Equal(a, b Mat) bool {
	if len(a) != len(b) {
		return false
	}
	for i := range a {
		for j := range a[i] {
			if a[i][j].Cmp(b[i][j]) != 0 {
				return false
			}
		}
	}
	return true
}

// Irreducible returns the module V(m) of dimension m+1 on the basis v_0, ..., v_m of Section 2.3.
func Irreducible(m int) Module {
	n := m + 1
	e, h, f := Zero(n), Zero(n), Zero(n)
	// region matrices
	for i := 0; i <= m; i++ {
		h[i][i].SetInt64(int64(m - 2*i))
		if i > 0 {
			e[i-1][i].SetInt64(int64(m - i + 1)) // e v_i = (m-i+1) v_(i-1)
			f[i][i-1].SetInt64(int64(i))         // f v_(i-1) = i v_i
		}
	}
	// endregion
	return Module{e, h, f}
}

// kron returns the matrix of the map a tensor b.
func kron(a, b Mat) Mat {
	p, q := len(a), len(b)
	c := Zero(p * q)
	for i := range a {
		for j := range a {
			for k := range b {
				for l := range b {
					c[i*q+k][j*q+l].Mul(a[i][j], b[k][l])
				}
			}
		}
	}
	return c
}

// Tensor returns the module V tensor W, where x acts by x(v tensor w) = xv tensor w + v tensor xw.
func Tensor(v, w Module) Module {
	iv, iw := Unit(len(v.H)), Unit(len(w.H))
	act := func(a, b Mat) Mat { return Add(kron(a, iw), kron(iv, b)) }
	return Module{act(v.E, w.E), act(v.H, w.H), act(v.F, w.F)}
}

// IsModule reports whether [h, e] = 2e, [h, f] = -2f and [e, f] = h.
func (v Module) IsModule() bool {
	return Equal(Bracket(v.H, v.E), Scale(big.NewRat(2, 1), v.E)) &&
		Equal(Bracket(v.H, v.F), Scale(big.NewRat(-2, 1), v.F)) &&
		Equal(Bracket(v.E, v.F), v.H)
}

// Central returns the matrix of c = ef + fe + h^2/2.
func (v Module) Central() Mat {
	// region central
	c := Add(Mul(v.E, v.F), Mul(v.F, v.E))
	c = Add(c, Scale(big.NewRat(1, 2), Mul(v.H, v.H)))
	// endregion
	return c
}

// Adjoint returns the adjoint module of sl_n over the triple e, h, f of n by n matrices. The basis is the
// set of units E_ij with i != j, followed by E_ii - E_(i+1)(i+1).
func Adjoint(e, h, f Mat) Module {
	n := len(e)
	type place struct{ i, j int }
	var units []place
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			if i != j {
				units = append(units, place{i, j})
			}
		}
	}
	d := n*n - 1
	ad := func(x Mat) Mat {
		out := Zero(d)
		for col := 0; col < d; col++ {
			b := Zero(n)
			if col < len(units) {
				b[units[col].i][units[col].j].SetInt64(1)
			} else {
				k := col - len(units)
				b[k][k].SetInt64(1)
				b[k+1][k+1].SetInt64(-1)
			}
			y := Bracket(x, b)
			for r, u := range units {
				out[r][col].Set(y[u.i][u.j])
			}
			s := new(big.Rat)
			for k := 0; k < n-1; k++ {
				s.Add(s, y[k][k])
				out[len(units)+k][col].Set(s)
			}
		}
		return out
	}
	return Module{ad(e), ad(h), ad(f)}
}
