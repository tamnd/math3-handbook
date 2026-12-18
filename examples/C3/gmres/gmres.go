// Package gmres has the programs of Chapter 11 of C3: GMRES and restarted GMRES with modified Gram-Schmidt and
// Givens rotations, the full orthogonalization method, MINRES, and the three methods built on the Lanczos
// biorthogonalization, BiCG, QMR without look-ahead and BiCGSTAB. It also builds a matrix on which GMRES has a
// prescribed residual curve.
//
// A matrix enters each solver only through a function that returns the product with a vector. Each solver starts
// from x0 = 0 and returns x and the residual norms, entry k after k steps.
package gmres

import (
	"errors"
	"math"
)

// Op is a linear map given by its product with a vector.
type Op func(x []float64) []float64

// ErrBreakdown is returned by BiCG, QMR and BiCGSTAB when a division by zero would occur.
var ErrBreakdown = errors.New("gmres: breakdown")

func dot(x, y []float64) float64 {
	s := 0.0
	for i := range x {
		s += x[i] * y[i]
	}
	return s
}

func norm(x []float64) float64 { return math.Sqrt(dot(x, x)) }

// axpy sets y = y + a x.
func axpy(a float64, x, y []float64) {
	for i := range x {
		y[i] += a * x[i]
	}
}

func scaled(a float64, x []float64) []float64 {
	y := make([]float64, len(x))
	for i := range x {
		y[i] = a * x[i]
	}
	return y
}

func sub(x, y []float64) []float64 {
	z := make([]float64, len(x))
	for i := range x {
		z[i] = x[i] - y[i]
	}
	return z
}

// GMRES runs GMRES(m) on A x = b from x0 = 0 until maxProducts products with A, or until the residual norm is at
// most tol ||b||. Each cycle runs at most m steps of Arnoldi with modified Gram-Schmidt and keeps the least
// squares problem in triangular form by Givens rotations, so the residual norm |gamma_{j+1}| is known after every
// product without forming x. A cycle also ends at a breakdown h_{j+1,j} = 0, where the residual is 0 if A is
// nonsingular. With m >= maxProducts this is full GMRES. The list res has ||b|| and then the residual norm after
// each product.
func GMRES(A Op, b []float64, m, maxProducts int, tol float64) (x, res []float64) {
	n := len(b)
	x = make([]float64, n)
	r := append([]float64(nil), b...)
	nb := norm(b)
	res = []float64{nb}
	used := 0
	for used < maxProducts {
		beta := norm(r)
		if beta == 0 {
			break
		}
		V := [][]float64{scaled(1/beta, r)}
		H := make([][]float64, 0, m) // H[j] is column j, already rotated: the upper triangle of R
		cs := make([]float64, 0, m)
		sn := make([]float64, 0, m)
		g := []float64{beta}
		// region gmres-cycle
		for j := 0; j < m && used < maxProducts; j++ {
			w := A(V[j])
			used++
			h := make([]float64, j+2)
			for i := 0; i <= j; i++ { // modified Gram-Schmidt
				h[i] = dot(V[i], w)
				axpy(-h[i], V[i], w)
			}
			h[j+1] = norm(w)
			for i := 0; i < j; i++ { // the earlier rotations
				h[i], h[i+1] = cs[i]*h[i]+sn[i]*h[i+1], -sn[i]*h[i]+cs[i]*h[i+1]
			}
			rho := math.Hypot(h[j], h[j+1]) // the new rotation zeroes h[j+1]
			c, s := h[j]/rho, h[j+1]/rho
			cs, sn = append(cs, c), append(sn, s)
			hn := h[j+1]
			h[j], h[j+1] = rho, 0
			H = append(H, h)
			g = append(g, -s*g[j])
			g[j] *= c
			res = append(res, math.Abs(g[j+1]))
			if math.Abs(g[j+1]) <= tol*nb || hn == 0 {
				break
			}
			V = append(V, scaled(1/hn, w))
		}
		// endregion
		k := len(H)
		y := make([]float64, k) // back substitution with R y = g
		for i := k - 1; i >= 0; i-- {
			s := g[i]
			for l := i + 1; l < k; l++ {
				s -= H[l][i] * y[l]
			}
			y[i] = s / H[i][i]
		}
		for i := 0; i < k; i++ {
			axpy(y[i], V[i], x)
		}
		r = sub(b, A(x))
		if math.Abs(g[k]) <= tol*nb {
			break
		}
	}
	return x, res
}

// FOM runs k steps of the full orthogonalization method on A x = b from x0 = 0 and returns its residual norms
// h_{j+1,j} |e_j^T y_j|, j = 1, ..., k, where H_j y_j = ||b|| e_1. A zero pivot of H_j makes the entry +Inf.
func FOM(A Op, b []float64, k int) []float64 {
	beta := norm(b)
	V := [][]float64{scaled(1/beta, b)}
	H := make([][]float64, k+1)
	for i := range H {
		H[i] = make([]float64, k)
	}
	out := make([]float64, 0, k)
	for j := 0; j < k; j++ {
		w := A(V[j])
		for i := 0; i <= j; i++ {
			H[i][j] = dot(V[i], w)
			axpy(-H[i][j], V[i], w)
		}
		H[j+1][j] = norm(w)
		last, ok := lastOfSolve(H, j+1, beta)
		if !ok {
			out = append(out, math.Inf(1))
		} else {
			out = append(out, H[j+1][j]*math.Abs(last))
		}
		if H[j+1][j] == 0 {
			break
		}
		V = append(V, scaled(1/H[j+1][j], w))
	}
	return out
}

// lastOfSolve solves H_j y = beta e_1 for the j by j Hessenberg H_j by Gaussian elimination with partial pivoting
// and returns y_j.
func lastOfSolve(H [][]float64, j int, beta float64) (float64, bool) {
	M := make([][]float64, j)
	for i := range M {
		M[i] = append(append([]float64(nil), H[i][:j]...), 0)
	}
	M[0][j] = beta
	for c := 0; c < j; c++ {
		p := c
		for i := c + 1; i < j; i++ {
			if math.Abs(M[i][c]) > math.Abs(M[p][c]) {
				p = i
			}
		}
		M[c], M[p] = M[p], M[c]
		if M[c][c] == 0 {
			return 0, false
		}
		for i := c + 1; i < j; i++ {
			f := M[i][c] / M[c][c]
			for l := c; l <= j; l++ {
				M[i][l] -= f * M[c][l]
			}
		}
	}
	y := make([]float64, j)
	for i := j - 1; i >= 0; i-- {
		s := M[i][j]
		for l := i + 1; l < j; l++ {
			s -= M[i][l] * y[l]
		}
		y[i] = s / M[i][i]
	}
	return y[j-1], true
}

// column is one step of a three-term process: the basis vector v_j and the entries of column j of the
// tridiagonal matrix, above the diagonal (up), on it (alpha) and below it (low).
type column struct {
	v              []float64
	up, alpha, low float64
}

// triLS solves the least squares problem min ||beta e_1 - T~_k y|| for a tridiagonal T~_k one column at a time,
// with Givens rotations, and updates x_k = V_k y_k by short recurrences, the way MINRES and QMR do. It returns x and
// the quasi-residuals |g_k|.
func triLS(next func() (column, error), b []float64, maxIter int, tol float64) ([]float64, []float64, error) {
	beta := norm(b)
	n := len(b)
	x := make([]float64, n)
	d1, d2 := make([]float64, n), make([]float64, n)
	c0, s0, c1, s1 := 1.0, 0.0, 1.0, 0.0
	g := beta
	res := []float64{beta}
	for j := 0; j < maxIter; j++ {
		col, err := next()
		if err != nil {
			return x, res, err
		}
		e2 := s0 * col.up // the two older rotations act on the column
		t := c0 * col.up
		e1 := c1*t + s1*col.alpha
		dd := -s1*t + c1*col.alpha
		rho := math.Hypot(dd, col.low)
		c, s := dd/rho, col.low/rho
		d := make([]float64, n) // d_j = (v_j - e1 d_{j-1} - e2 d_{j-2}) / rho
		for i := range d {
			d[i] = (col.v[i] - e1*d1[i] - e2*d2[i]) / rho
		}
		axpy(c*g, d, x)
		g = -s * g
		res = append(res, math.Abs(g))
		d2, d1 = d1, d
		c0, s0, c1, s1 = c1, s1, c, s
		if math.Abs(g) <= tol*beta || col.low == 0 {
			break
		}
	}
	return x, res, nil
}

// MINRES solves A x = b for symmetric A from x0 = 0 with at most maxIter products. It is GMRES with the Lanczos
// process in place of Arnoldi: the Hessenberg matrix is tridiagonal, so the rotations and the update of x need
// only the last three columns. The list res has the residual norms ||r_k|| (exact in exact arithmetic).
func MINRES(A Op, b []float64, maxIter int, tol float64) (x, res []float64) {
	v := scaled(1/norm(b), b)
	vold := make([]float64, len(b))
	bprev := 0.0
	next := func() (column, error) {
		w := A(v)
		axpy(-bprev, vold, w)
		a := dot(v, w)
		axpy(-a, v, w)
		bn := norm(w)
		col := column{v, bprev, a, bn}
		vold, bprev = v, bn
		if bn > 0 {
			v = scaled(1/bn, w)
		}
		return col, nil
	}
	x, res, _ = triLS(next, b, maxIter, tol)
	return x, res
}

// QMR solves A x = b from x0 = 0 by the quasi-minimal residual method without look-ahead, with at most maxIter
// steps of two products each, one with A and one with A^T. The Lanczos biorthogonalization builds v_j and w_j of
// norm 1 with w_i^T v_j = 0 for i != j, and A V_k = V_{k+1} T~_k with T~_k tridiagonal; x_k = V_k y_k minimizes
// ||beta e_1 - T~_k y||. The list res has these quasi-residuals; the true residual is at most sqrt(k+1) times
// the entry. It returns ErrBreakdown if w_j^T v_j = 0.
func QMR(A, At Op, b []float64, maxIter int, tol float64) (x, res []float64, err error) {
	n := len(b)
	v := scaled(1/norm(b), b)
	w := append([]float64(nil), v...)
	vo, wo := make([]float64, n), make([]float64, n)
	delta, dold, rho, xi := dot(v, w), 1.0, 0.0, 0.0
	next := func() (column, error) {
		if delta == 0 {
			return column{}, ErrBreakdown
		}
		up := xi * delta / dold
		down := rho * delta / dold
		av, atw := A(v), At(w)
		alpha := dot(w, av) / delta
		for i := range av {
			av[i] = av[i] - alpha*v[i] - up*vo[i]
			atw[i] = atw[i] - alpha*w[i] - down*wo[i]
		}
		col := column{v, up, alpha, 0}
		rho, xi = norm(av), norm(atw)
		col.low = rho
		vo, wo = v, w
		if rho > 0 && xi > 0 {
			v, w = scaled(1/rho, av), scaled(1/xi, atw)
			dold, delta = delta, dot(v, w)
		}
		return col, nil
	}
	return triLS(next, b, maxIter, tol)
}

// BiCG solves A x = b from x0 = 0 by the biconjugate gradient method with the shadow residual r~0 = b, with at
// most maxIter steps of two products each. Its residual r_k lies in r0 + A K_k(A, r0) and is orthogonal to
// K_k(A^T, r~0). The list res has ||r_k||, which need not decrease.
func BiCG(A, At Op, b []float64, maxIter int, tol float64) (x, res []float64, err error) {
	x = make([]float64, len(b))
	r := append([]float64(nil), b...)
	rt := append([]float64(nil), b...)
	p := append([]float64(nil), r...)
	pt := append([]float64(nil), rt...)
	rho := dot(rt, r)
	res = []float64{norm(r)}
	// region bicg
	for k := 0; k < maxIter; k++ {
		q, qt := A(p), At(pt)
		den := dot(pt, q)
		if den == 0 || rho == 0 {
			return x, res, ErrBreakdown
		}
		alpha := rho / den
		axpy(alpha, p, x)
		axpy(-alpha, q, r)
		axpy(-alpha, qt, rt)
		res = append(res, norm(r))
		if res[k+1] <= tol*res[0] {
			break
		}
		rn := dot(rt, r)
		beta := rn / rho
		rho = rn
		for i := range p {
			p[i] = r[i] + beta*p[i]
			pt[i] = rt[i] + beta*pt[i]
		}
	}
	// endregion
	return x, res, nil
}

// BiCGSTAB solves A x = b from x0 = 0 by the method of van der Vorst with r^0 = b, with at most maxIter steps of
// two products with A each and none with A^T. Its residual is psi_k(A) phi_k(A) r0, where phi_k is the BiCG
// polynomial and psi_k a product of k linear factors, each chosen to minimize the residual of its step.
func BiCGSTAB(A Op, b []float64, maxIter int, tol float64) (x, res []float64, err error) {
	n := len(b)
	x = make([]float64, n)
	r := append([]float64(nil), b...)
	rh := append([]float64(nil), b...)
	rho, alpha, omega := 1.0, 1.0, 1.0
	v, p := make([]float64, n), make([]float64, n)
	res = []float64{norm(r)}
	for k := 0; k < maxIter; k++ {
		rn := dot(rh, r)
		if rn == 0 || omega == 0 {
			return x, res, ErrBreakdown
		}
		beta := rn / rho * alpha / omega
		rho = rn
		for i := range p {
			p[i] = r[i] + beta*(p[i]-omega*v[i])
		}
		v = A(p)
		alpha = rho / dot(rh, v)
		s := append([]float64(nil), r...)
		axpy(-alpha, v, s)
		t := A(s)
		tt := dot(t, t)
		if tt == 0 {
			axpy(alpha, p, x)
			res = append(res, norm(s))
			return x, res, nil
		}
		omega = dot(t, s) / tt
		axpy(alpha, p, x)
		axpy(omega, s, x)
		r = s
		axpy(-omega, t, r)
		res = append(res, norm(r))
		if res[k+1] <= tol*res[0] {
			break
		}
	}
	return x, res, nil
}

// Shift is the cyclic shift S e_j = e_{j+1}, S e_n = e_1, of order n.
func Shift(n int) Op {
	return func(x []float64) []float64 {
		y := make([]float64, n)
		for i := range x {
			y[(i+1)%n] = x[i]
		}
		return y
	}
}

// AnyCurve returns a matrix A, as a product, and a vector b such that GMRES on A x = b has the residual norms
// f[0], ..., f[n-1] at steps 0, ..., n-1 and 0 at step n, and such that A has the eigenvalues lam. Here f must be
// nonincreasing with f[n-1] > 0, the lam real and nonzero, and W orthogonal, given by its columns. The vector is
// b = W g with g_j^2 = f_{j-1}^2 - f_j^2 and g_n = f_{n-1}; the matrix is A = W R K^{-1} W^T, where
// K = [g, c e_1, c^2 e_2, ..., c^{n-1} e_{n-1}] is the Krylov matrix of A and b in the basis W, and
// R = [c e_1, ..., c^{n-1} e_{n-1}, -a_0 g - sum_i a_i c^i e_i] is upper triangular; a_i are the coefficients of
// the polynomial prod (z - lam_i). The scale c > 0 changes nothing in exact arithmetic and keeps K and R well
// scaled in floating point.
func AnyCurve(f, lam []float64, W [][]float64, c float64) (Op, []float64) {
	n := len(lam)
	g := make([]float64, n)
	for j := 1; j < n; j++ {
		g[j-1] = math.Sqrt(f[j-1]*f[j-1] - f[j]*f[j])
	}
	g[n-1] = f[n-1]
	a := []float64{1} // coefficients of prod (z - lam_i), lowest degree first
	for _, l := range lam {
		b := make([]float64, len(a)+1)
		for i, ai := range a {
			b[i+1] += ai
			b[i] -= l * ai
		}
		a = b
	}
	d := make([]float64, n) // d[i] = c^{i+1}
	d[0] = c
	for i := 1; i < n; i++ {
		d[i] = d[i-1] * c
	}
	last := scaled(-a[0], g) // the last column of R
	for i := 0; i < n-1; i++ {
		last[i] -= a[i+1] * d[i]
	}
	apply := func(x []float64) []float64 {
		y := make([]float64, n) // y = W^T x
		for j := range y {
			y[j] = dot(W[j], x)
		}
		z := make([]float64, n) // z = K^{-1} y: K z = z_1 g + sum_{i<n} z_{i+1} d_i e_i
		z[0] = y[n-1] / g[n-1]
		for i := 0; i < n-1; i++ {
			z[i+1] = (y[i] - z[0]*g[i]) / d[i]
		}
		u := scaled(z[n-1], last) // u = R z
		for i := 0; i < n-1; i++ {
			u[i] += d[i] * z[i]
		}
		out := make([]float64, n) // W u
		for j := range u {
			axpy(u[j], W[j], out)
		}
		return out
	}
	b := make([]float64, n)
	for j := range g {
		axpy(g[j], W[j], b)
	}
	return apply, b
}

// ConvDiff returns the products with A and A^T, where A is h^2 times the centered difference matrix of
// -u_xx - u_yy + w (u_x + u_y) on the N by N interior grid of the unit square, h = 1/(N+1), with the points
// numbered row by row: 4 on the diagonal, -1 - w h/2 to the previous neighbour and -1 + w h/2 to the next one in
// each direction.
func ConvDiff(N int, w float64) (A, At Op) {
	h := 1 / float64(N+1)
	lo, hi := -1-w*h/2, -1+w*h/2
	apply := func(lo, hi float64) Op {
		return func(x []float64) []float64 {
			y := make([]float64, len(x))
			for i := 0; i < N; i++ {
				for j := 0; j < N; j++ {
					k := i*N + j
					s := 4 * x[k]
					if i > 0 {
						s += lo * x[k-N]
					}
					if i < N-1 {
						s += hi * x[k+N]
					}
					if j > 0 {
						s += lo * x[k-1]
					}
					if j < N-1 {
						s += hi * x[k+1]
					}
					y[k] = s
				}
			}
			return y
		}
	}
	return apply(lo, hi), apply(hi, lo)
}
