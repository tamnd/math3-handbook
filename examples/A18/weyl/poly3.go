package weyl

import (
	"math/big"
)

// P3 is a polynomial in three variables x, y, z with rational coefficients; the key is the exponent triple.
type P3 map[[3]int]*big.Rat

// V3 returns the variable with index i (0 for x, 1 for y, 2 for z).
func V3(i int) P3 {
	var e [3]int
	e[i] = 1
	return P3{e: big.NewRat(1, 1)}
}

// C3 returns the constant a/b.
func C3(a, b int64) P3 { return P3{{0, 0, 0}: big.NewRat(a, b)} }

func (f P3) put(e [3]int, r *big.Rat) {
	s := new(big.Rat).Set(r)
	if old, ok := f[e]; ok {
		s.Add(s, old)
	}
	if s.Sign() == 0 {
		delete(f, e)
	} else {
		f[e] = s
	}
}

// Plus returns the sum of the polynomials.
func Plus(fs ...P3) P3 {
	r := P3{}
	for _, f := range fs {
		for e, v := range f {
			r.put(e, v)
		}
	}
	return r
}

// Times returns the product of the polynomials.
func Times(fs ...P3) P3 {
	r := C3(1, 1)
	for _, f := range fs {
		s := P3{}
		for e1, v1 := range r {
			for e2, v2 := range f {
				s.put([3]int{e1[0] + e2[0], e1[1] + e2[1], e1[2] + e2[2]}, new(big.Rat).Mul(v1, v2))
			}
		}
		r = s
	}
	return r
}

// Neg returns -f.
func Neg(f P3) P3 { return Times(C3(-1, 1), f) }

// PowP3 returns f^k.
func PowP3(f P3, k int) P3 {
	r := C3(1, 1)
	for i := 0; i < k; i++ {
		r = Times(r, f)
	}
	return r
}

// Deriv returns the partial derivative of f in the variable i.
func Deriv(f P3, i int) P3 {
	r := P3{}
	for e, v := range f {
		if e[i] == 0 {
			continue
		}
		d := e
		d[i]--
		r.put(d, new(big.Rat).Mul(v, big.NewRat(int64(e[i]), 1)))
	}
	return r
}

// Degree returns the total degree of f, and -1 for f = 0.
func Degree(f P3) int {
	d := -1
	for e := range f {
		if s := e[0] + e[1] + e[2]; s > d {
			d = s
		}
	}
	return d
}

// Eval returns f at the rational point q.
func Eval(f P3, q [3]*big.Rat) *big.Rat {
	r := new(big.Rat)
	for e, v := range f {
		t := new(big.Rat).Set(v)
		for i := 0; i < 3; i++ {
			for k := 0; k < e[i]; k++ {
				t.Mul(t, q[i])
			}
		}
		r.Add(r, t)
	}
	return r
}

// IsZeroP3 reports whether f = 0.
func IsZeroP3(f P3) bool { return len(f) == 0 }

// Alpoege returns the three components of the map of Section 1.8.
// F1 = (1 + xy)^3 z + y^2 (1 + xy)(4 + 3xy), F2 = y + 3x(1 + xy)^2 z + 3x y^2 (4 + 3xy), F3 = 2x - 3x^2 y - x^3 z.
func Alpoege() [3]P3 {
	x, y, z := V3(0), V3(1), V3(2)
	u := Plus(C3(1, 1), Times(x, y))           // 1 + xy
	v := Plus(C3(4, 1), Times(C3(3, 1), x, y)) // 4 + 3xy
	f1 := Plus(Times(PowP3(u, 3), z), Times(y, y, u, v))
	f2 := Plus(y, Times(C3(3, 1), x, PowP3(u, 2), z), Times(C3(3, 1), x, y, y, v))
	f3 := Plus(Times(C3(2, 1), x), Times(C3(-3, 1), x, x, y), Neg(Times(x, x, x, z)))
	return [3]P3{f1, f2, f3}
}

// Jacobian returns the matrix J with J[j][l] the derivative of F_j in the variable l.
func Jacobian(f [3]P3) [3][3]P3 {
	var j [3][3]P3
	for a := 0; a < 3; a++ {
		for b := 0; b < 3; b++ {
			j[a][b] = Deriv(f[a], b)
		}
	}
	return j
}

// Det3 returns the determinant of a 3 by 3 matrix of polynomials.
func Det3(m [3][3]P3) P3 {
	t1 := Times(m[0][0], Plus(Times(m[1][1], m[2][2]), Neg(Times(m[1][2], m[2][1]))))
	t2 := Times(m[0][1], Plus(Times(m[1][0], m[2][2]), Neg(Times(m[1][2], m[2][0]))))
	t3 := Times(m[0][2], Plus(Times(m[1][0], m[2][1]), Neg(Times(m[1][1], m[2][0]))))
	return Plus(t1, Neg(t2), t3)
}

// Adjugate returns the adjugate of m, so that m times Adjugate(m) is det(m) times the identity.
func Adjugate(m [3][3]P3) [3][3]P3 {
	var a [3][3]P3
	for i := 0; i < 3; i++ {
		for j := 0; j < 3; j++ {
			// cofactor of entry (j, i)
			r := []int{}
			c := []int{}
			for k := 0; k < 3; k++ {
				if k != j {
					r = append(r, k)
				}
				if k != i {
					c = append(c, k)
				}
			}
			minor := Plus(Times(m[r[0]][c[0]], m[r[1]][c[1]]), Neg(Times(m[r[0]][c[1]], m[r[1]][c[0]])))
			if (i+j)%2 == 1 {
				minor = Neg(minor)
			}
			a[i][j] = minor
		}
	}
	return a
}

// Dual returns the coefficients of the derivations D_1, D_2, D_3 of Section 1.8: D_i is the sum
// over l of K[l][i] times the derivative in x_l, where K is the inverse of the Jacobian matrix, the adjugate divided
// by the constant determinant c.
func Dual(f [3]P3, c *big.Rat) [3][3]P3 {
	a := Adjugate(Jacobian(f))
	inv := P3{{0, 0, 0}: new(big.Rat).Inv(c)}
	var k [3][3]P3
	for l := 0; l < 3; l++ {
		for i := 0; i < 3; i++ {
			k[l][i] = Times(inv, a[l][i])
		}
	}
	return k
}

// ApplyDer returns the derivation with the coefficient vector co (the derivation sum of co[l] d/dx_l) applied to g.
func ApplyDer(co [3]P3, g P3) P3 {
	r := P3{}
	for l := 0; l < 3; l++ {
		r = Plus(r, Times(co[l], Deriv(g, l)))
	}
	return r
}
