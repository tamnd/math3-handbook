// Package hilbert computes with the Hilbert spaces of N7 Chapter 2: the
// Gram-Schmidt process on the monomials 1, x, x^2, ... in L^2[-1, 1] with
// exact rational inner products, the best approximation from a finite
// system by its Gram matrix, and the Galerkin method with hat functions for
// the boundary value problem: minus the second derivative of u plus u is f,
// with u(0) = u(1) = 0
// (alg:hilb-gram-schmidt, alg:hilb-best and alg:hilb-galerkin).
//
// A polynomial is the slice of its coefficients, from the constant term up.
// The inner product of x^i and x^j in L^2[-1, 1] is 2/(i + j + 1) when i + j
// is even and 0 when it is odd, so all the inner products are rational and
// the Gram-Schmidt process runs in exact arithmetic with big.Rat.
//
// Galerkin uses the hats phi_1, ..., phi_n at the nodes x_i = i h with
// h = 1/(n + 1). The matrix of the form a(u, v) = int u'v' + uv in this basis
// is tridiagonal, with 2/h + 2h/3 on the diagonal and -1/h + h/6 next to it,
// and the load int f phi_i is replaced by h f(x_i), which is exact for linear
// f. The Thomas algorithm solves the system in O(n) steps.
package hilbert

import "math/big"

// Inner returns the inner product int_{-1}^{1} p(x) q(x) dx of two
// polynomials with rational coefficients.
func Inner(p, q []*big.Rat) *big.Rat {
	s := new(big.Rat)
	t := new(big.Rat)
	for i, a := range p {
		for j, b := range q {
			if (i+j)%2 == 1 {
				continue
			}
			t.Mul(a, b)
			t.Mul(t, big.NewRat(2, int64(i+j+1)))
			s.Add(s, t)
		}
	}
	return s
}

// GramSchmidt returns the orthogonal polynomials v_0, ..., v_n that the
// Gram-Schmidt process makes from 1, x, ..., x^n in L^2[-1, 1], without the
// last step of division by the norm: v_k = x^k minus its projection on the
// span of v_0, ..., v_{k-1}, so v_k has the leading coefficient 1.
func GramSchmidt(n int) [][]*big.Rat {
	v := make([][]*big.Rat, 0, n+1)
	// region gram-schmidt
	for k := 0; k <= n; k++ {
		w := make([]*big.Rat, k+1) // w = x^k
		for i := range w {
			w[i] = new(big.Rat)
		}
		w[k].SetInt64(1)
		for _, u := range v {
			c := new(big.Rat).Quo(Inner(u, w), Inner(u, u))
			for i := range u { // w = w - c u
				w[i].Sub(w[i], new(big.Rat).Mul(c, u[i]))
			}
		}
		v = append(v, w)
	}
	// endregion
	return v
}

// Legendre returns the Legendre polynomial P_n, the multiple of v_n with
// the value 1 at x = 1.
func Legendre(n int) []*big.Rat {
	v := GramSchmidt(n)[n]
	one := new(big.Rat)
	for _, a := range v {
		one.Add(one, a)
	}
	p := make([]*big.Rat, len(v))
	for i, a := range v {
		p[i] = new(big.Rat).Quo(a, one)
	}
	return p
}

// Best solves the normal equations G c = b by Gaussian elimination in exact
// arithmetic. G is the Gram matrix <u_i, u_j> of a linearly independent
// system u_1, ..., u_m, and b_i = <u_i, f>. The best approximation of f from
// the span of the system is sum c_i u_i. G and b are not changed.
func Best(G [][]*big.Rat, b []*big.Rat) []*big.Rat {
	m := len(b)
	A := make([][]*big.Rat, m) // the matrix [G | b]
	for i := range A {
		A[i] = make([]*big.Rat, m+1)
		for j := 0; j < m; j++ {
			A[i][j] = new(big.Rat).Set(G[i][j])
		}
		A[i][m] = new(big.Rat).Set(b[i])
	}
	// region best
	for k := 0; k < m; k++ {
		// G is positive definite, so the pivot A[k][k] is positive
		for i := k + 1; i < m; i++ {
			r := new(big.Rat).Quo(A[i][k], A[k][k])
			for j := k; j <= m; j++ {
				A[i][j].Sub(A[i][j], new(big.Rat).Mul(r, A[k][j]))
			}
		}
	}
	c := make([]*big.Rat, m)
	for i := m - 1; i >= 0; i-- {
		s := new(big.Rat).Set(A[i][m])
		for j := i + 1; j < m; j++ {
			s.Sub(s, new(big.Rat).Mul(A[i][j], c[j]))
		}
		c[i] = s.Quo(s, A[i][i])
	}
	return c
	// endregion
}

// MonomialGram returns the Gram matrix <x^i, x^j> of 1, x, ..., x^n in
// L^2[-1, 1].
func MonomialGram(n int) [][]*big.Rat {
	G := make([][]*big.Rat, n+1)
	for i := range G {
		G[i] = make([]*big.Rat, n+1)
		for j := range G[i] {
			G[i][j] = new(big.Rat)
			if (i+j)%2 == 0 {
				G[i][j].SetFrac64(2, int64(i+j+1))
			}
		}
	}
	return G
}

// AbsMoments returns b_i = <x^i, |x|> = int_{-1}^{1} x^i |x| dx for
// i = 0, ..., n: 2/(i + 2) for even i and 0 for odd i.
func AbsMoments(n int) []*big.Rat {
	b := make([]*big.Rat, n+1)
	for i := range b {
		b[i] = new(big.Rat)
		if i%2 == 0 {
			b[i].SetFrac64(2, int64(i+2))
		}
	}
	return b
}

// Galerkin returns the coefficients c_1, ..., c_n of the Galerkin solution
// sum c_i phi_i of the boundary value problem with n hat functions. The
// coefficient c_i is also the value of the Galerkin solution at x_i = i h.
func Galerkin(n int, f func(float64) float64) []float64 {
	h := 1 / float64(n+1)
	// region galerkin
	d, e := 2/h+2*h/3, -1/h+h/6 // the diagonal and the entries next to it
	cp := make([]float64, n)    // the new upper entries
	c := make([]float64, n)     // first the new right side, then the solution
	for i := 0; i < n; i++ {
		b := h * f(float64(i+1)*h)
		if i == 0 {
			cp[i], c[i] = e/d, b/d
			continue
		}
		m := d - e*cp[i-1]
		cp[i], c[i] = e/m, (b-e*c[i-1])/m
	}
	for i := n - 2; i >= 0; i-- {
		c[i] -= cp[i] * c[i+1]
	}
	return c
	// endregion
}
