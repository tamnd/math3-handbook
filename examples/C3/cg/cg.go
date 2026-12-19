// Package cg has the programs of Chapter 12 of C3: the method of conjugate gradients with the record of its
// coefficients, the estimate of the energy norm of the error from that record, CGLS and LSQR for least squares
// problems, the Chebyshev bound with the step counts that it gives, and the 5-point matrix of the model problem
// with a direct solver by the sine transform.
//
// A matrix enters each program only through a function that returns the product with a vector.
package cg

import "math"

// Op is a linear map given by its product with a vector.
type Op func(x []float64) []float64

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

// CG runs the method of conjugate gradients on A x = b from x_0 = 0, for a symmetric positive definite A. It
// stops after maxIter steps or when ||r_k|| <= tol ||b||. It returns the last iterate, the step lengths
// alpha_0, alpha_1, ... and the squared residual norms ||r_0||^2, ||r_1||^2, ...; rr has one more entry than
// alpha. If iterates is not nil, it is called with k and x_k for each k, before step k.
func CG(A Op, b []float64, maxIter int, tol float64, iterates func(k int, x []float64)) (x, alpha, rr []float64) {
	n := len(b)
	x = make([]float64, n)
	r := append([]float64(nil), b...)
	p := append([]float64(nil), b...)
	rr = []float64{dot(r, r)}
	stop := tol * tol * rr[0]
	// region cg
	for k := 0; k < maxIter && rr[k] > stop; k++ {
		if iterates != nil {
			iterates(k, x)
		}
		q := A(p)
		a := rr[k] / dot(p, q)
		axpy(a, p, x)
		axpy(-a, q, r)
		alpha = append(alpha, a)
		rr = append(rr, dot(r, r))
		beta := rr[k+1] / rr[k]
		for i := range p {
			p[i] = r[i] + beta*p[i]
		}
	}
	// endregion cg
	if iterates != nil {
		iterates(len(alpha), x)
	}
	return x, alpha, rr
}

// ErrorEstimate returns the lower estimates of ||e_k||_A with the delay d: the square root of
// alpha_k ||r_k||^2 + ... + alpha_{k+d-1} ||r_{k+d-1}||^2, for k = 0, ..., len(alpha) - d.
func ErrorEstimate(alpha, rr []float64, d int) []float64 {
	var est []float64
	// region estimate
	for k := 0; k+d <= len(alpha); k++ {
		s := 0.0
		for j := k; j < k+d; j++ {
			s += alpha[j] * rr[j]
		}
		est = append(est, math.Sqrt(s))
	}
	// endregion estimate
	return est
}

// CGLS runs conjugate gradients on the normal equations A^T A x = A^T b without forming A^T A, from x_0 = 0. It
// returns the iterates x_1, ..., x_k after k = maxIter steps, or fewer if A^T r_k = 0.
func CGLS(A, At Op, b []float64, maxIter int) [][]float64 {
	r := append([]float64(nil), b...)
	s := At(r)
	x := make([]float64, len(s))
	p := append([]float64(nil), s...)
	gamma := dot(s, s)
	var xs [][]float64
	// region cgls
	for k := 0; k < maxIter && gamma > 0; k++ {
		q := A(p)
		a := gamma / dot(q, q)
		axpy(a, p, x)
		axpy(-a, q, r)
		s = At(r)
		g := dot(s, s)
		for i := range p {
			p[i] = s[i] + g/gamma*p[i]
		}
		gamma = g
		xs = append(xs, append([]float64(nil), x...))
	}
	// endregion cgls
	return xs
}

// LSQR runs the method of Paige and Saunders on min ||b - A x|| from x_0 = 0, with Golub-Kahan
// bidiagonalization and Givens rotations. It returns the iterates x_1, ..., x_k after k = maxIter steps, or
// fewer if the bidiagonalization stops.
func LSQR(A, At Op, b []float64, maxIter int) [][]float64 {
	beta := norm(b)
	u := make([]float64, len(b))
	for i := range b {
		u[i] = b[i] / beta
	}
	v := At(u)
	alpha := norm(v)
	for i := range v {
		v[i] /= alpha
	}
	w := append([]float64(nil), v...)
	x := make([]float64, len(v))
	phiBar, rhoBar := beta, alpha
	var xs [][]float64
	// region lsqr
	for k := 0; k < maxIter; k++ {
		Av := A(v) // the next pair of Golub-Kahan vectors
		for i := range u {
			u[i] = Av[i] - alpha*u[i]
		}
		beta = norm(u)
		if beta > 0 {
			for i := range u {
				u[i] /= beta
			}
		}
		Atu := At(u)
		for i := range v {
			v[i] = Atu[i] - beta*v[i]
		}
		alpha = norm(v)
		if alpha > 0 {
			for i := range v {
				v[i] /= alpha
			}
		}
		rho := math.Hypot(rhoBar, beta) // the rotation that removes beta
		c, s := rhoBar/rho, beta/rho
		theta := s * alpha
		rhoBar = -c * alpha
		phi := c * phiBar
		phiBar = s * phiBar
		axpy(phi/rho, w, x)
		for i := range w {
			w[i] = v[i] - theta/rho*w[i]
		}
		xs = append(xs, append([]float64(nil), x...))
		if alpha == 0 || beta == 0 {
			break
		}
	}
	// endregion lsqr
	return xs
}

// Sigma returns the rate (sqrt(kappa) - 1)/(sqrt(kappa) + 1).
func Sigma(kappa float64) float64 {
	r := math.Sqrt(kappa)
	return (r - 1) / (r + 1)
}

// ChebyshevBound returns 2/(sigma^k + sigma^(-k)) = 1/T_k((kappa + 1)/(kappa - 1)), the bound on
// ||e_k||_A/||e_0||_A for a spectrum in an interval with the ratio kappa of its ends.
func ChebyshevBound(kappa float64, k int) float64 {
	s := math.Pow(Sigma(kappa), float64(k))
	return 2 * s / (1 + s*s)
}

// Steps returns the step count ceil(((sqrt(kappa) + 1)/2) ln(2/eps)) of the simple rule.
func Steps(kappa, eps float64) int {
	return int(math.Ceil((math.Sqrt(kappa) + 1) / 2 * math.Log(2/eps)))
}

// BoundSteps returns the least k with 2 sigma^k <= eps.
func BoundSteps(kappa, eps float64) int {
	return int(math.Ceil(math.Log(2/eps) / math.Log(1/Sigma(kappa))))
}

// Poisson returns the product with the 5-point matrix of the m by m grid: 4 on the diagonal, -1 for each pair
// of neighbours, the points numbered row by row.
func Poisson(m int) Op {
	return func(x []float64) []float64 {
		y := make([]float64, len(x))
		for i := 0; i < m; i++ {
			for j := 0; j < m; j++ {
				k := i*m + j
				y[k] = 4 * x[k]
				if i > 0 {
					y[k] -= x[k-m]
				}
				if i < m-1 {
					y[k] -= x[k+m]
				}
				if j > 0 {
					y[k] -= x[k-1]
				}
				if j < m-1 {
					y[k] -= x[k+1]
				}
			}
		}
		return y
	}
}

// PoissonKappa returns the condition number cot^2(pi h/2), h = 1/(m + 1), of the 5-point matrix.
func PoissonKappa(m int) float64 {
	t := 1 / math.Tan(math.Pi/float64(2*(m+1)))
	return t * t
}

// PoissonSolve solves the 5-point system of the m by m grid by the sine transform S, which is symmetric and
// orthogonal: x = S (S B S ./ L) S, with B the right side as an m by m array and L the eigenvalues.
func PoissonSolve(m int, b []float64) []float64 {
	h := 1 / float64(m+1)
	S := make([][]float64, m)
	c := make([]float64, m)
	for i := range S {
		S[i] = make([]float64, m)
		for j := range S[i] {
			S[i][j] = math.Sqrt(2*h) * math.Sin(float64((i+1)*(j+1))*math.Pi*h)
		}
		c[i] = 2 * math.Cos(float64(i+1)*math.Pi*h)
	}
	B := make([][]float64, m)
	for i := range B {
		B[i] = b[i*m : (i+1)*m]
	}
	Y := mul(S, mul(B, S))
	for i := range Y {
		for j := range Y[i] {
			Y[i][j] /= 4 - c[i] - c[j]
		}
	}
	X := mul(S, mul(Y, S))
	x := make([]float64, 0, m*m)
	for i := range X {
		x = append(x, X[i]...)
	}
	return x
}

func mul(A, B [][]float64) [][]float64 {
	C := make([][]float64, len(A))
	for i := range A {
		C[i] = make([]float64, len(B[0]))
		for k := range B {
			for j := range B[k] {
				C[i][j] += A[i][k] * B[k][j]
			}
		}
	}
	return C
}

// EnergyNorm returns ||e||_A = sqrt(e^T A e).
func EnergyNorm(A Op, e []float64) float64 { return math.Sqrt(dot(e, A(e))) }
