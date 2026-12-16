// Package quad has the programs of Chapter 6 of C1: finite differences and the complex step derivative, the
// Newton-Cotes weights in exact rational arithmetic, the Bernoulli numbers and the trapezoidal rule with end
// corrections, Gauss-Legendre nodes by Newton's method, Clenshaw-Curtis quadrature and adaptive Simpson.
package quad

import (
	"math"
	"math/big"

	"github.com/tamnd/math3-handbook/examples/C1/fourier"
)

// Forward returns the forward difference (f(x + h) - f(x))/h.
func Forward(f func(float64) float64, x, h float64) float64 {
	return (f(x+h) - f(x)) / h
}

// Central returns the central difference (f(x + h) - f(x - h))/(2h).
func Central(f func(float64) float64, x, h float64) float64 {
	// region central
	return (f(x+h) - f(x-h)) / (2 * h)
	// endregion
}

// ComplexStep returns Im f(x + ih)/h, the complex step approximation of f'(x). The function f must be the
// extension to complex arguments of a real analytic function.
func ComplexStep(f func(complex128) complex128, x, h float64) float64 {
	// region complex-step
	return imag(f(complex(x, h))) / h
	// endregion
}

// NewtonCotesWeights returns the weights w_0, ..., w_n of the closed Newton-Cotes rule with the nodes 0, 1, ..., n
// on [0, n], as exact fractions. They solve sum_j w_j j^k = n^(k+1)/(k+1) for k = 0, ..., n.
func NewtonCotesWeights(n int) []*big.Rat {
	// region newton-cotes
	m := n + 1
	A := make([][]*big.Rat, m) // the rows k = 0, ..., n of the system, with the right side in column m
	for k := range A {
		A[k] = make([]*big.Rat, m+1)
		for j := 0; j < m; j++ {
			A[k][j] = new(big.Rat).SetInt(new(big.Int).Exp(big.NewInt(int64(j)), big.NewInt(int64(k)), nil))
		}
		nk := new(big.Int).Exp(big.NewInt(int64(n)), big.NewInt(int64(k+1)), nil)
		A[k][m] = new(big.Rat).SetFrac(nk, big.NewInt(int64(k+1)))
	}
	// endregion
	for c := 0; c < m; c++ { // elimination with exact fractions; a nonzero pivot always exists
		p := c
		for A[p][c].Sign() == 0 {
			p++
		}
		A[c], A[p] = A[p], A[c]
		for r := 0; r < m; r++ {
			if r == c || A[r][c].Sign() == 0 {
				continue
			}
			q := new(big.Rat).Quo(A[r][c], A[c][c])
			for j := c; j <= m; j++ {
				A[r][j].Sub(A[r][j], new(big.Rat).Mul(q, A[c][j]))
			}
		}
	}
	w := make([]*big.Rat, m)
	for j := range w {
		w[j] = new(big.Rat).Quo(A[j][m], A[j][j])
	}
	return w
}

// NewtonCotes applies the closed Newton-Cotes rule with n + 1 equispaced nodes to f on [a, b].
func NewtonCotes(f func(float64) float64, a, b float64, n int) float64 {
	w := NewtonCotesWeights(n)
	h := (b - a) / float64(n)
	s := 0.0
	for j, wj := range w {
		x, _ := wj.Float64()
		s += x * f(a+float64(j)*h)
	}
	return h * s
}

// Bernoulli returns the Bernoulli numbers B_0, ..., B_m as exact fractions, from the recurrence
// sum_{j=0}^{k} C(k+1, j) B_j = 0 for k >= 1, with B_0 = 1.
func Bernoulli(m int) []*big.Rat {
	// region euler-maclaurin
	B := make([]*big.Rat, m+1)
	B[0] = big.NewRat(1, 1)
	for k := 1; k <= m; k++ {
		s := new(big.Rat)
		for j := 0; j < k; j++ {
			c := new(big.Rat).SetInt(new(big.Int).Binomial(int64(k+1), int64(j)))
			s.Add(s, c.Mul(c, B[j]))
		}
		B[k] = s.Quo(s.Neg(s), big.NewRat(int64(k+1), 1)) // C(k+1, k) = k + 1
	}
	return B
	// endregion
}

// Trapezoid returns the composite trapezoidal rule T_n(f) on [a, b] with n panels.
func Trapezoid(f func(float64) float64, a, b float64, n int) float64 {
	h := (b - a) / float64(n)
	s := (f(a) + f(b)) / 2
	for j := 1; j < n; j++ {
		s += f(a + float64(j)*h)
	}
	return h * s
}

// TrapezoidCorrected returns T_n(f) minus the first m terms of the Euler-Maclaurin formula,
// sum_{k=1}^{m} B_{2k}/(2k)! h^(2k) (f^(2k-1)(b) - f^(2k-1)(a)). The slice d holds the odd derivatives:
// d[k-1] is f^(2k-1).
func TrapezoidCorrected(f func(float64) float64, d []func(float64) float64, a, b float64, n, m int) float64 {
	B := Bernoulli(2 * m)
	h := (b - a) / float64(n)
	t := Trapezoid(f, a, b, n)
	fact := 1.0
	for k := 1; k <= m; k++ {
		fact *= float64((2*k - 1) * 2 * k)
		bk, _ := B[2*k].Float64()
		t -= bk / fact * math.Pow(h, float64(2*k)) * (d[k-1](b) - d[k-1](a))
	}
	return t
}

// GaussLegendre returns the nodes and weights of the Gauss-Legendre rule with n nodes on [-1, 1]. Each node is
// found by Newton's method on P_n, started at the approximation cos(pi (i + 3/4)/(n + 1/2)), with P_n and its
// derivative from the three-term recurrence.
func GaussLegendre(n int) (x, w []float64) {
	// region gauss-legendre
	x, w = make([]float64, n), make([]float64, n)
	for i := 0; i < (n+1)/2; i++ {
		z := math.Cos(math.Pi * (float64(i) + 0.75) / (float64(n) + 0.5))
		var dp float64
		for it := 0; it < 100; it++ {
			p0, p1 := 1.0, z // P_0 and P_1 at z
			for k := 1; k < n; k++ {
				p0, p1 = p1, (float64(2*k+1)*z*p1-float64(k)*p0)/float64(k+1)
			}
			dp = float64(n) * (z*p1 - p0) / (z*z - 1) // P_n'(z) from P_n and P_(n-1)
			dz := p1 / dp
			z -= dz
			if math.Abs(dz) < 1e-16 {
				break
			}
		}
		p0, p1 := 1.0, z // evaluate once more at the final z for the weight
		for k := 1; k < n; k++ {
			p0, p1 = p1, (float64(2*k+1)*z*p1-float64(k)*p0)/float64(k+1)
		}
		dp = float64(n) * (z*p1 - p0) / (z*z - 1)
		x[i], x[n-1-i] = z, -z
		w[i] = 2 / ((1 - z*z) * dp * dp)
		w[n-1-i] = w[i]
	}
	return x, w
	// endregion
}

// Gauss applies the Gauss-Legendre rule with n nodes to f on [a, b].
func Gauss(f func(float64) float64, a, b float64, n int) float64 {
	x, w := GaussLegendre(n)
	s := 0.0
	for i := range x {
		s += w[i] * f((a+b)/2+(b-a)/2*x[i])
	}
	return (b - a) / 2 * s
}

// ClenshawCurtisWeights returns the weights of the Clenshaw-Curtis rule with the n + 1 Chebyshev points
// cos(j pi/n) on [-1, 1], n even, from the cosine sum of the moments 2/(1 - k^2) of the even T_k.
func ClenshawCurtisWeights(n int) []float64 {
	// region clenshaw-curtis
	w := make([]float64, n+1)
	for j := 0; j <= n; j++ {
		s := 1.0 // the term k = 0
		for k := 1; k <= n/2; k++ {
			b := 2.0
			if 2*k == n {
				b = 1 // the last term is halved
			}
			s -= b / float64(4*k*k-1) * math.Cos(float64(2*k*j)*math.Pi/float64(n))
		}
		w[j] = 2 * s / float64(n)
	}
	w[0] /= 2
	w[n] /= 2
	return w
	// endregion
}

// ClenshawCurtis integrates the Chebyshev interpolant of f at n + 1 points over [-1, 1]. The coefficients come
// from one FFT (package fourier), so n must be a power of 2.
func ClenshawCurtis(f func(float64) float64, n int) float64 {
	a := fourier.ChebCoeffsFFT(f, n)
	s := 0.0
	for k := 0; k <= n; k += 2 {
		s += a[k] * 2 / float64(1-k*k) // the integral of T_k over [-1, 1]
	}
	return s
}

// AdaptiveSimpson integrates f over [a, b] to the tolerance tol by adaptive Simpson. It returns the result and
// the number of values of f used.
func AdaptiveSimpson(f func(float64) float64, a, b, tol float64) (float64, int) {
	fa, fm, fb := f(a), f((a+b)/2), f(b)
	calls := 3
	s := (b - a) / 6 * (fa + 4*fm + fb)
	r := simpson(f, a, b, fa, fm, fb, s, tol, 50, &calls)
	return r, calls
}

func simpson(f func(float64) float64, a, b, fa, fm, fb, whole, tol float64, depth int, calls *int) float64 {
	// region adaptive-simpson
	m := (a + b) / 2
	lm, rm := f((a+m)/2), f((m+b)/2)
	*calls += 2
	left := (m - a) / 6 * (fa + 4*lm + fm)
	right := (b - m) / 6 * (fm + 4*rm + fb)
	diff := left + right - whole // about 15 times the error of left + right
	if depth <= 0 || math.Abs(diff) <= 15*tol {
		return left + right + diff/15
	}
	return simpson(f, a, m, fa, lm, fm, left, tol/2, depth-1, calls) +
		simpson(f, m, b, fm, rm, fb, right, tol/2, depth-1, calls)
	// endregion
}
