// Package gaussproc holds the programs of P4, Chapter 9: covariance functions, sampling, conditioning on
// noisy values, the marginal likelihood, and the fit to the carbon dioxide record of Mauna Loa.
package gaussproc

import (
	"errors"
	"math"
	"math/rand/v2"

	"github.com/tamnd/math3-handbook/examples/P4/projective"
)

// Cov is a covariance function K(s, t).
type Cov func(s, t float64) float64

// Brownian is min(s, t) on [0, infinity).
func Brownian(s, t float64) float64 { return math.Min(s, t) }

// Bridge is min(s, t) - st on [0, 1].
func Bridge(s, t float64) float64 { return math.Min(s, t) - s*t }

// OU returns v exp(-lambda |s - t|).
func OU(v, lambda float64) Cov {
	return func(s, t float64) float64 { return v * math.Exp(-lambda*math.Abs(s-t)) }
}

// SquaredExp returns v exp(-(s - t)^2 / (2 l^2)).
func SquaredExp(v, l float64) Cov {
	return func(s, t float64) float64 { return v * math.Exp(-(s-t)*(s-t)/(2*l*l)) }
}

// Periodic returns v exp(-2 sin^2(pi (s - t)) / l^2), a covariance with the period 1.
func Periodic(v, l float64) Cov {
	return func(s, t float64) float64 {
		x := math.Sin(math.Pi*(s-t)) / l
		return v * math.Exp(-2*x*x)
	}
}

// Fractional returns the covariance of fractional Brownian motion with the Hurst index h.
func Fractional(h float64) Cov {
	return func(s, t float64) float64 {
		return (math.Pow(math.Abs(s), 2*h) + math.Pow(math.Abs(t), 2*h) - math.Pow(math.Abs(s-t), 2*h)) / 2
	}
}

// region sample

// Factor returns a lower triangular L with L L^T = K for a symmetric positive
// semidefinite K. A pivot of size at most tol counts as 0 and gives a zero column.
func Factor(K [][]float64, tol float64) ([][]float64, error) {
	L := make([][]float64, len(K))
	for i := range L {
		L[i] = make([]float64, i+1)
		for j := 0; j <= i; j++ {
			s := K[i][j]
			for k := 0; k < j; k++ {
				s -= L[i][k] * L[j][k]
			}
			if i > j && L[j][j] > 0 {
				L[i][j] = s / L[j][j]
			} else if i == j && s > tol {
				L[i][i] = math.Sqrt(s)
			} else if i == j && s < -tol {
				return nil, errors.New("gaussproc: matrix not positive semidefinite")
			}
		}
	}
	return L, nil
}

// endregion

// Sample draws the values at the times t of a centered Gaussian process
// with the covariance function k.
func Sample(t []float64, k Cov, rng *rand.Rand) ([]float64, error) {
	L, err := Factor(projective.CovMatrix(t, k), 1e-10)
	if err != nil {
		return nil, err
	}
	x := make([]float64, len(t))
	for j := range t {
		z := rng.NormFloat64()
		for i := j; i < len(t); i++ {
			x[i] += L[i][j] * z
		}
	}
	return x, nil
}

// Posterior is the law of a centered Gaussian process with the covariance
// function k, given its noisy values at the times t.
type Posterior struct {
	t, alpha []float64
	k        Cov
	L        [][]float64
}

// Condition takes the values y at the times t with independent noise of
// variance noise. It fails if K + noise I is not positive definite.
func Condition(t, y []float64, k Cov, noise float64) (*Posterior, error) {
	A := projective.CovMatrix(t, k)
	for i := range t {
		A[i][i] += noise
	}
	L, err := projective.Cholesky(A)
	if err != nil {
		return nil, err
	}
	return &Posterior{t, backward(L, forward(L, y)), k, L}, nil
}

// region posterior

// At returns the mean and the variance of X_s given the values y at the times
// p.t. Here p.L is the Cholesky factor of A, and p.alpha solves A alpha = y.
func (p *Posterior) At(s float64) (mean, variance float64) {
	c := make([]float64, len(p.t))
	for i, u := range p.t {
		c[i] = p.k(s, u)
		mean += c[i] * p.alpha[i]
	}
	variance = p.k(s, s)
	for _, w := range forward(p.L, c) {
		variance -= w * w
	}
	return mean, variance
}

// endregion

// forward solves L x = b and backward solves L^T x = b.
func forward(L [][]float64, b []float64) []float64 {
	x := make([]float64, len(b))
	for i := range b {
		s := b[i]
		for j := 0; j < i; j++ {
			s -= L[i][j] * x[j]
		}
		x[i] = s / L[i][i]
	}
	return x
}

func backward(L [][]float64, b []float64) []float64 {
	x := append([]float64(nil), b...)
	for i := len(b) - 1; i >= 0; i-- {
		x[i] /= L[i][i]
		for j := 0; j < i; j++ {
			x[j] -= L[i][j] * x[i]
		}
	}
	return x
}

// LogLikelihood returns the logarithm of the density at y of the law N(0, K + noise I).
func LogLikelihood(t, y []float64, k Cov, noise float64) (float64, error) {
	p, err := Condition(t, y, k, noise)
	if err != nil {
		return 0, err
	}
	l := -0.5 * float64(len(y)) * math.Log(2*math.Pi)
	for i := range y {
		l -= 0.5*y[i]*p.alpha[i] + math.Log(p.L[i][i])
	}
	return l, nil
}

// OneStep returns the errors and the variances of the one-step predictions of y for a stationary covariance on an
// equally spaced grid. Here r[h] is the covariance at the lag h, and r[0] contains the noise. The recursion of
// Durbin and Levinson takes about n^2 steps.
func OneStep(y, r []float64) (e, v []float64) {
	n := len(y)
	e, v = append([]float64(nil), y...), make([]float64, n)
	phi, old := make([]float64, n), make([]float64, n)
	v[0] = r[0]
	for m := 1; m < n; m++ {
		a := r[m]
		for j := 1; j < m; j++ {
			a -= old[j] * r[m-j]
		}
		a /= v[m-1]
		for j := 1; j < m; j++ {
			phi[j] = old[j] - a*old[m-j]
		}
		phi[m] = a
		v[m] = v[m-1] * (1 - a*a)
		copy(old, phi)
		for j := 1; j <= m; j++ {
			e[m] -= phi[j] * y[m-j]
		}
	}
	return e, v
}

// LogLikelihoodGrid returns the log density at y of the centered Gaussian vector with the covariances r[|i - j|],
// the sum of the log densities of the one-step predictions. It returns NaN or -Inf if the matrix is not positive
// definite in floating point.
func LogLikelihoodGrid(y, r []float64) float64 {
	l := 0.0
	e, v := OneStep(y, r)
	for i := range e {
		if v[i] <= 0 {
			return math.Inf(-1)
		}
		l -= 0.5 * (math.Log(2*math.Pi*v[i]) + e[i]*e[i]/v[i])
	}
	return l
}

// Fit maximizes the log marginal likelihood l over the logarithms of the
// parameters. It searches from start and from restarts-1 random points near
// it, and returns the best local maximum and its value.
func Fit(l func(theta []float64) float64, start []float64, restarts int, rng *rand.Rand) ([]float64, float64) {
	f := func(u []float64) float64 {
		theta := make([]float64, len(u))
		for i := range u {
			theta[i] = math.Exp(u[i])
		}
		return -l(theta)
	}
	best, bestU := math.Inf(1), []float64(nil)
	// region fit
	for r := 0; r < restarts; r++ { // the first start is the given one
		u := make([]float64, len(start))
		for i := range u {
			u[i] = math.Log(start[i])
			if r > 0 {
				u[i] += 2*rng.Float64() - 1
			}
		}
		if u, v := Minimize(f, u); v < best { // f(u) = -l(exp u)
			best, bestU = v, u
		}
	}
	// endregion
	for i := range bestU {
		bestU[i] = math.Exp(bestU[i])
	}
	return bestU, -best
}

// Minimize looks for a local minimum of f near x by the BFGS method: a descent with an approximate inverse
// Hessian matrix, central difference quotients for the gradient, and step halving. It stops when five steps in
// a row gain less than 1e-7 together, or after 2000 steps.
func Minimize(f func([]float64) float64, x []float64) ([]float64, float64) {
	n := len(x)
	x = append([]float64(nil), x...)
	grad := func(x []float64) []float64 {
		g, y := make([]float64, n), append([]float64(nil), x...)
		for i := range g {
			const h = 1e-5
			y[i] = x[i] + h
			up := f(y)
			y[i] = x[i] - h
			g[i] = (up - f(y)) / (2 * h)
			y[i] = x[i]
		}
		return g
	}
	v, g := f(x), grad(x)
	H := identity(n)
	gains := []float64{1, 1, 1, 1, 1}
	for it := 0; it < 2000 && gains[0]+gains[1]+gains[2]+gains[3]+gains[4] > 1e-7; it++ {
		d := make([]float64, n)
		for i := range d {
			d[i] = -dot(H[i], g)
		}
		slope := dot(d, g)
		if !(slope < 0) {
			H = identity(n)
			for i := range d {
				d[i] = -g[i]
			}
			slope = -dot(g, g)
		}
		a := math.Min(1, 1/math.Sqrt(dot(d, d)))
		y, w := make([]float64, n), math.Inf(1)
		for ; a > 1e-14; a /= 2 {
			for i := range y {
				y[i] = x[i] + a*d[i]
			}
			if w = f(y); w <= v+1e-4*a*slope {
				break
			}
		}
		if !(w < v) {
			w, y = v, x
			H = identity(n)
		}
		gy := grad(y)
		s, q := make([]float64, n), make([]float64, n)
		for i := range s {
			s[i], q[i] = y[i]-x[i], gy[i]-g[i]
		}
		if sq := dot(s, q); sq > 1e-12 {
			Hq := make([]float64, n)
			for i := range Hq {
				Hq[i] = dot(H[i], q)
			}
			c := (1 + dot(q, Hq)/sq) / sq
			for i := range H {
				for j := range H {
					H[i][j] += c*s[i]*s[j] - (Hq[i]*s[j]+s[i]*Hq[j])/sq
				}
			}
		}
		gains = append(gains[1:], v-w)
		x, v, g = y, w, gy
	}
	return x, v
}

func identity(n int) [][]float64 {
	I := make([][]float64, n)
	for i := range I {
		I[i] = make([]float64, n)
		I[i][i] = 1
	}
	return I
}

// Eigenvalues returns the m largest eigenvalues of the integral operator with the kernel k on [0, 1]. It
// replaces the integral by the midpoint rule with n points and runs the orthogonal iteration.
func Eigenvalues(k Cov, n, m int, rng *rand.Rand) []float64 {
	t := make([]float64, n)
	for i := range t {
		t[i] = (float64(i) + 0.5) / float64(n)
	}
	K := projective.CovMatrix(t, k)
	p := m + 5
	V := make([][]float64, p)
	for a := range V {
		V[a] = make([]float64, n)
		for i := range V[a] {
			V[a][i] = rng.NormFloat64()
		}
	}
	ev := make([]float64, p)
	for it := 0; it < 100; it++ {
		for a := range V {
			w := make([]float64, n)
			for i := range w {
				for j := range w {
					w[i] += K[i][j] * V[a][j] / float64(n)
				}
			}
			for b := 0; b < a; b++ {
				c := dot(w, V[b])
				for i := range w {
					w[i] -= c * V[b][i]
				}
			}
			ev[a] = math.Sqrt(dot(w, w))
			for i := range w {
				w[i] /= ev[a]
			}
			V[a] = w
		}
	}
	return ev[:m]
}

func dot(a, b []float64) (s float64) {
	for i := range a {
		s += a[i] * b[i]
	}
	return s
}
