// Package lqr computes the examples of C24 Chapter 6, "The linear quadratic
// regulator and the Riccati equation".
//
// It imports packages linsys and lyapunov and copies none of their
// functions. It integrates the matrix Riccati equation backward with the
// Runge-Kutta method, finds the solution of the algebraic Riccati equation
// from the stable subspace of the Hamiltonian matrix, runs Kleinman's
// iteration, iterates the discrete Riccati map, and runs gradient descent on
// the cost of a discrete feedback gain. The sign convention is u = K x, so
// the optimal gain is K = -R^{-1} B^T P.
package lqr

import (
	"math"
	"math/cmplx"

	"github.com/tamnd/math3-handbook/examples/C24/linsys"
	"github.com/tamnd/math3-handbook/examples/C24/lyapunov"
)

// lin returns s a + t b for matrices of the same size.
func lin(s float64, a linsys.Matrix, t float64, b linsys.Matrix) linsys.Matrix {
	c := linsys.New(len(a), len(a[0]))
	for i := range a {
		for j := range a[i] {
			c[i][j] = s*a[i][j] + t*b[i][j]
		}
	}
	return c
}

// Inverse returns the inverse of an invertible square matrix, column by
// column with linsys.Solve.
func Inverse(a linsys.Matrix) linsys.Matrix {
	n := len(a)
	inv := linsys.New(n, n)
	for j := 0; j < n; j++ {
		e := make([]float64, n)
		e[j] = 1
		x := linsys.Solve(a, e)
		for i := 0; i < n; i++ {
			inv[i][j] = x[i]
		}
	}
	return inv
}

// Norm returns the Frobenius norm of a.
func Norm(a linsys.Matrix) float64 {
	s := 0.0
	for i := range a {
		for j := range a[i] {
			s += a[i][j] * a[i][j]
		}
	}
	return math.Sqrt(s)
}

// Trace returns the sum of the diagonal entries of a square matrix.
func Trace(a linsys.Matrix) float64 {
	s := 0.0
	for i := range a {
		s += a[i][i]
	}
	return s
}

// gmat returns G = B R^{-1} B^T.
func gmat(b, r linsys.Matrix) linsys.Matrix {
	return linsys.Mul(linsys.Mul(b, Inverse(r)), linsys.Transpose(b))
}

// Ric returns A^T X + X A - X G X + Q, the left side of eq:lqrg-are.
func Ric(a, b, q, r, x linsys.Matrix) linsys.Matrix {
	at := linsys.Transpose(a)
	g := gmat(b, r)
	s := lin(1, linsys.Mul(at, x), 1, linsys.Mul(x, a))
	s = lin(1, s, -1, linsys.Mul(linsys.Mul(x, g), x))
	return lin(1, s, 1, q)
}

// Gain returns K = -R^{-1} B^T X.
func Gain(b, r, x linsys.Matrix) linsys.Matrix {
	return linsys.Scale(-1, linsys.Mul(linsys.Mul(Inverse(r), linsys.Transpose(b)), x))
}

// region riccati
// RiccatiPath integrates -P' = Ric(P) with P(T) = S backward from t = T to
// t = 0 with N steps of the classical Runge-Kutta method. It returns
// P(T - k T / N) for k = 0, ..., N, so the last entry is P(0).
func RiccatiPath(a, b, q, r, s linsys.Matrix, T float64, N int) []linsys.Matrix {
	h := T / float64(N)
	f := func(p linsys.Matrix) linsys.Matrix { return Ric(a, b, q, r, p) } // dP/dtau
	p := lin(1, s, 0, s)
	path := []linsys.Matrix{p}
	for k := 0; k < N; k++ {
		k1 := f(p)
		k2 := f(lin(1, p, h/2, k1))
		k3 := f(lin(1, p, h/2, k2))
		k4 := f(lin(1, p, h, k3))
		p = lin(1, p, h/6, lin(1, lin(1, k1, 2, k2), 1, lin(2, k3, 1, k4)))
		path = append(path, p)
	}
	return path
}

// endregion riccati

// region subspace
// StableSolution returns the stabilizing solution X of eq:lqrg-are. It forms
// the Hamiltonian matrix H of eq:lqrg-hamiltonian and runs Newton's
// iteration W <- (W + W^{-1}) / 2 for the equation W^2 = I from W = H. The
// limit W is -I on the stable subspace of H and I on the other one, so the
// stable subspace is the kernel of W + I. The columns of [I; X] lie in it
// exactly when M X = -N, with M = [W12; W22 + I] and N = [W11 + I; W21];
// the 2n by n system is solved through M^T M X = -M^T N.
func StableSolution(a, b, q, r linsys.Matrix, iters int) linsys.Matrix {
	n := len(a)
	g := gmat(b, r)
	w := linsys.New(2*n, 2*n)
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			w[i][j] = a[i][j]
			w[i][n+j] = -g[i][j]
			w[n+i][j] = -q[i][j]
			w[n+i][n+j] = -a[j][i]
		}
	}
	for k := 0; k < iters; k++ {
		w = lin(0.5, w, 0.5, Inverse(w))
	}
	m := linsys.New(2*n, n)
	rhs := linsys.New(2*n, n)
	for i := 0; i < 2*n; i++ {
		for j := 0; j < n; j++ {
			m[i][j] = w[i][n+j]
			rhs[i][j] = -w[i][j]
		}
		if i < n {
			rhs[i][i]--
		} else {
			m[i][i-n]++
		}
	}
	mt := linsys.Transpose(m)
	x := linsys.Mul(Inverse(linsys.Mul(mt, m)), linsys.Mul(mt, rhs))
	return lin(0.5, x, 0.5, linsys.Transpose(x))
}

// endregion subspace

// region kleinman
// Kleinman runs the iteration of thm:lqrg-kleinman from a gain K0 for which
// A + B K0 is Hurwitz. Step i solves the Lyapunov equation
// (A + B K_i)^T P_i + P_i (A + B K_i) = -(Q + K_i^T R K_i) and puts
// K_{i+1} = -R^{-1} B^T P_i. It returns P_0, ..., P_{steps-1}.
func Kleinman(a, b, q, r, k0 linsys.Matrix, steps int) []linsys.Matrix {
	k := k0
	var ps []linsys.Matrix
	for i := 0; i < steps; i++ {
		f := lin(1, a, 1, linsys.Mul(b, k))
		m := lin(1, q, 1, linsys.Mul(linsys.Mul(linsys.Transpose(k), r), k))
		p := lyapunov.LyapunovSolve(f, m)
		ps = append(ps, p)
		k = Gain(b, r, p)
	}
	return ps
}

// endregion kleinman

// CharPoly returns the coefficients c_1, ..., c_n of
// det(sI - A) = s^n + c_1 s^{n-1} + ... + c_n by the Faddeev-LeVerrier
// recursion.
func CharPoly(a linsys.Matrix) []float64 {
	n := len(a)
	c := make([]float64, n)
	m := linsys.Identity(n)
	for k := 1; k <= n; k++ {
		am := linsys.Mul(a, m)
		c[k-1] = -Trace(am) / float64(k)
		m = lin(1, am, c[k-1], linsys.Identity(n))
	}
	return c
}

// Roots returns the roots of s^n + c_1 s^{n-1} + ... + c_n by the
// Durand-Kerner iteration.
func Roots(c []float64) []complex128 {
	n := len(c)
	z := make([]complex128, n)
	for i := range z {
		z[i] = cmplx.Pow(complex(0.4, 0.9), complex(float64(i), 0))
	}
	p := func(s complex128) complex128 {
		v := complex(1, 0)
		for _, ck := range c {
			v = v*s + complex(ck, 0)
		}
		return v
	}
	for it := 0; it < 500; it++ {
		for i := range z {
			d := complex(1, 0)
			for j := range z {
				if j != i {
					d *= z[i] - z[j]
				}
			}
			z[i] -= p(z[i]) / d
		}
	}
	return z
}

// region discrete
// RiccatiMap returns F(P) = Q + A^T P A - A^T P B (R + B^T P B)^{-1} B^T P A.
func RiccatiMap(a, b, q, r, p linsys.Matrix) linsys.Matrix {
	at, bt := linsys.Transpose(a), linsys.Transpose(b)
	m := lin(1, r, 1, linsys.Mul(linsys.Mul(bt, p), b))
	pb := linsys.Mul(linsys.Mul(at, p), b)
	s := lin(1, q, 1, linsys.Mul(linsys.Mul(at, p), a))
	return lin(1, s, -1, linsys.Mul(linsys.Mul(pb, Inverse(m)), linsys.Transpose(pb)))
}

// DiscreteGain returns K_P = -(R + B^T P B)^{-1} B^T P A.
func DiscreteGain(a, b, r, p linsys.Matrix) linsys.Matrix {
	bt := linsys.Transpose(b)
	m := lin(1, r, 1, linsys.Mul(linsys.Mul(bt, p), b))
	return linsys.Scale(-1, linsys.Mul(Inverse(m), linsys.Mul(linsys.Mul(bt, p), a)))
}

// Stein returns the solution X of X = F^T X F + M through the Kronecker
// system. It is unique when no product of two eigenvalues of F equals 1.
func Stein(f, m linsys.Matrix) linsys.Matrix {
	n := len(f)
	k := linsys.New(n*n, n*n)
	y := make([]float64, n*n)
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			row := i*n + j
			y[row] = m[i][j]
			k[row][row]++
			for s := 0; s < n; s++ {
				for t := 0; t < n; t++ {
					k[row][s*n+t] -= f[s][i] * f[t][j] // (F^T X F)_ij
				}
			}
		}
	}
	x := linsys.Solve(k, y)
	out := linsys.New(n, n)
	for i := 0; i < n; i++ {
		copy(out[i], x[i*n:(i+1)*n])
	}
	return out
}

// endregion discrete

// region gradient
// Policy holds the cost C(K) of Section 6.9 and the matrices behind it.
type Policy struct {
	Cost  float64       // C(K) = tr(P_K Sigma0)
	P     linsys.Matrix // P_K = sum_k (A_K^T)^k (Q + K^T R K) A_K^k
	Sigma linsys.Matrix // Sigma_K = sum_k A_K^k Sigma0 (A_K^T)^k
	Grad  linsys.Matrix // 2 E_K Sigma_K
}

// Evaluate returns the cost, the two Stein solutions and the gradient for a
// gain K with A + B K stable in discrete time.
func Evaluate(a, b, q, r, sigma0, k linsys.Matrix) Policy {
	ak := lin(1, a, 1, linsys.Mul(b, k))
	kt, bt := linsys.Transpose(k), linsys.Transpose(b)
	p := Stein(ak, lin(1, q, 1, linsys.Mul(linsys.Mul(kt, r), k)))
	sig := Stein(linsys.Transpose(ak), sigma0)
	mk := lin(1, r, 1, linsys.Mul(linsys.Mul(bt, p), b))
	e := lin(1, linsys.Mul(mk, k), 1, linsys.Mul(linsys.Mul(bt, p), a))
	return Policy{
		Cost:  Trace(linsys.Mul(p, sigma0)),
		P:     p,
		Sigma: sig,
		Grad:  linsys.Scale(2, linsys.Mul(e, sig)),
	}
}

// Descent runs K <- K - eta grad C(K) from K0 and returns the costs
// C(K_0), ..., C(K_steps).
func Descent(a, b, q, r, sigma0, k0 linsys.Matrix, eta float64, steps int) []float64 {
	k := k0
	var costs []float64
	for j := 0; j <= steps; j++ {
		pol := Evaluate(a, b, q, r, sigma0, k)
		costs = append(costs, pol.Cost)
		k = lin(1, k, -eta, pol.Grad)
	}
	return costs
}

// endregion gradient
