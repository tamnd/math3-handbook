// Package stabilize computes the examples of C24 Chapter 4, "Stabilization
// and pole placement".
//
// It uses the matrices of package linsys and does not copy its functions. The
// exact part places the roots of a closed loop by Ackermann's formula, forms
// the closed loop A + BK and the loop of a plant with an observer, and
// multiplies polynomials. The floating part computes the gain of Kleinman and
// Bass from the Gramian of -A, and runs the integral law of the room example.
package stabilize

import (
	"math/big"

	"github.com/tamnd/math3-handbook/examples/C24/linsys"
	"github.com/tamnd/math3-handbook/examples/C24/simulate"
)

// PolyAt returns p(A) = A^n + p_1 A^{n-1} + ... + p_n I by Horner's rule,
// where p holds p_1, ..., p_n.
func PolyAt(p []*big.Rat, a linsys.Rat) linsys.Rat {
	r := linsys.IdentityRat(len(a))
	for _, c := range p {
		r = linsys.MulRat(r, a)
		for i := range r {
			r[i][i].Add(r[i][i], c)
		}
	}
	return r
}

// region ackermann
// Ackermann returns K = -e_n^T C(A, b)^{-1} p(A) of eq:stbz-ackermann,
// where p holds p_1, ..., p_n. The value ok is false when b has more than
// one column, p has the wrong length, or the pair is not controllable.
func Ackermann(a, b linsys.Rat, p []*big.Rat) (k linsys.Rat, ok bool) {
	n := len(a)
	c := linsys.CtrbRat(a, b)
	if len(b[0]) != 1 || len(p) != n || linsys.RankRat(c) < n {
		return nil, false
	}
	last := linsys.Block(linsys.InverseRat(c), n-1, n, 0, n)
	k = linsys.MulRat(last, PolyAt(p, a))
	for _, x := range k[0] {
		x.Neg(x)
	}
	return k, true
}

// endregion ackermann

// Add returns a + b.
func Add(a, b linsys.Rat) linsys.Rat {
	c := linsys.NewRat(len(a), len(a[0]))
	for i := range c {
		for j := range c[i] {
			c[i][j].Add(a[i][j], b[i][j])
		}
	}
	return c
}

// Neg returns -a.
func Neg(a linsys.Rat) linsys.Rat {
	c := linsys.NewRat(len(a), len(a[0]))
	for i := range c {
		for j := range c[i] {
			c[i][j].Neg(a[i][j])
		}
	}
	return c
}

// ClosedLoop returns A + BK.
func ClosedLoop(a, b, k linsys.Rat) linsys.Rat {
	return Add(a, linsys.MulRat(b, k))
}

// region observer
// ObserverLoop returns the matrix of the plant x' = Ax + Bu, y = Cx with the
// observer x^' = A x^ + Bu + L(y - C x^) and the law u = K x^, in the
// state (x, x^): [[A, BK], [LC, A + BK - LC]].
func ObserverLoop(a, b, c, k, l linsys.Rat) linsys.Rat {
	n := len(a)
	bk, lc := linsys.MulRat(b, k), linsys.MulRat(l, c)
	low := Add(Add(a, bk), Neg(lc))
	m := linsys.NewRat(2*n, 2*n)
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			m[i][j].Set(a[i][j])
			m[i][n+j].Set(bk[i][j])
			m[n+i][j].Set(lc[i][j])
			m[n+i][n+j].Set(low[i][j])
		}
	}
	return m
}

// endregion observer

// Monic returns the coefficients 1, c_1, ..., c_n of the monic polynomial
// with the lower coefficients c, as CharPoly gives them.
func Monic(c []*big.Rat) []*big.Rat {
	return append([]*big.Rat{big.NewRat(1, 1)}, c...)
}

// PolyMul returns the coefficients of the product of two polynomials, each
// given from the highest power down.
func PolyMul(p, q []*big.Rat) []*big.Rat {
	r := make([]*big.Rat, len(p)+len(q)-1)
	for i := range r {
		r[i] = new(big.Rat)
	}
	for i := range p {
		for j := range q {
			r[i+j].Add(r[i+j], new(big.Rat).Mul(p[i], q[j]))
		}
	}
	return r
}

// region kleinman
// KleinmanBass returns K = -B^T V_T^{-1} of prop:stbz-kleinman-bass, where
// V_T is the Gramian of the pair (-A, B) on [0, T].
func KleinmanBass(a, b linsys.Matrix, T float64) linsys.Matrix {
	v := linsys.GramianBlock(linsys.Scale(-1, a), b, T)
	n, m := len(a), len(b[0])
	k := linsys.New(m, n)
	for j := 0; j < m; j++ {
		col := make([]float64, n)
		for i := range col {
			col[i] = b[i][j]
		}
		w := linsys.Solve(v, col) // V_T is symmetric, so row j of K is -w^T
		for i := range w {
			k[j][i] = -w[i]
		}
	}
	return k
}

// endregion kleinman

// region room
// Room runs the room example of Section 4.7: x' = -x + u + d with the law
// u = -x - z and z' = x - r, from x = z = 0, with steps of length dt up to
// the time T. It returns x(T) and z(T).
func Room(d, r, T, dt float64) (x, z float64) {
	f := func(s, _ []float64) []float64 {
		u := -s[0] - s[1]
		return []float64{-s[0] + u + d, s[0] - r}
	}
	s := []float64{0, 0}
	for t := 0.0; t < T; t += dt {
		s = simulate.RK4Step(f, s, nil, dt)
	}
	return s[0], s[1]
}

// endregion room
