// Package mcmc holds the programs of C13, Chapter 7: random walk Metropolis on the banana target and on the
// standard normal law in d dimensions, the independence sampler for a gamma target, the systematic and random
// scan Gibbs samplers for a bivariate normal law, the slice sampler for the exponential law and the stepping-out
// and shrinkage procedures of Neal, a Langevin (MALA) step for Chapter 9, and finite Metropolis and Barker
// matrices in exact rational arithmetic with their asymptotic variances. Every random function takes its own
// *rand.Rand, so a fixed seed gives a fixed result.
package mcmc

import (
	"math"
	"math/big"
	"math/rand/v2"
)

// NormCDF is the standard normal distribution function Φ.
func NormCDF(x float64) float64 { return 0.5 * math.Erfc(-x/math.Sqrt2) }

// LogDensity is the logarithm of a density, known up to an additive constant.
type LogDensity func(x []float64) float64

// BananaLog is log π(x, y) = -x²/2 - (y - x²)²/2 up to a constant. Under π, x is standard normal and, given x,
// y is normal with the mean x² and the variance 1, so E y = 1 and Var y = 3.
func BananaLog(z []float64) float64 {
	x, y := z[0], z[1]
	return -x*x/2 - (y-x*x)*(y-x*x)/2
}

// GaussLog is log π(x) = -|x|²/2 for the standard normal law on R^d.
func GaussLog(z []float64) float64 {
	s := 0.0
	for _, v := range z {
		s += v * v
	}
	return -s / 2
}

// RWMStep makes one step of random walk Metropolis with the proposal y = x + h Z, Z standard normal. It takes
// the current point x with lx = logpi(x), writes the new point into x and returns its log density and whether
// the proposal was accepted. The buffer y must have the length of x.
func RWMStep(logpi LogDensity, x []float64, lx, h float64, y []float64, r *rand.Rand) (float64, bool) {
	for i := range x {
		y[i] = x[i] + h*r.NormFloat64()
	}
	ly := logpi(y)
	// Accept with the probability min(1, π(y)/π(x)); the comparison of logarithms avoids overflow.
	if ly >= lx || r.Float64() < math.Exp(ly-lx) {
		copy(x, y)
		return ly, true
	}
	return lx, false
}

// RWMRun runs n steps of random walk Metropolis from x0 with the step h. It calls keep(k, x) after each step k =
// 1, ..., n and returns the fraction of accepted proposals.
func RWMRun(logpi LogDensity, x0 []float64, h float64, n int, r *rand.Rand, keep func(k int, x []float64)) float64 {
	x := append([]float64(nil), x0...)
	y := make([]float64, len(x))
	lx := logpi(x)
	acc := 0
	for k := 1; k <= n; k++ {
		var ok bool
		lx, ok = RWMStep(logpi, x, lx, h, y, r)
		if ok {
			acc++
		}
		if keep != nil {
			keep(k, x)
		}
	}
	return float64(acc) / float64(n)
}

// GammaW is the weight w = π/q for the target π(x) = x e^{-x} on (0, ∞) and the proposal density β e^{-βx}.
func GammaW(x, beta float64) float64 { return x * math.Exp(-(1-beta)*x) / beta }

// IndepStep makes one step of the independence sampler for the gamma target with the exponential proposal of
// rate beta. It returns the new point and whether the proposal was accepted.
func IndepStep(x, beta float64, r *rand.Rand) (float64, bool) {
	y := r.ExpFloat64() / beta
	// α(x, y) = min(1, w(y)/w(x)), computed with logarithms.
	la := math.Log(y) - (1-beta)*y - math.Log(x) + (1-beta)*x
	if la >= 0 || r.Float64() < math.Exp(la) {
		return y, true
	}
	return x, false
}

// IndepReject is the rejection mass r(x) = 1 - ∫ min(1, w(y)/w(x)) β e^{-βy} dy of the independence sampler for
// the gamma target, by the composite Simpson rule on [0, ymax] with 2m intervals.
func IndepReject(x, beta, ymax float64, m int) float64 {
	wx := GammaW(x, beta)
	g := func(y float64) float64 {
		if y == 0 {
			return 0
		}
		return math.Min(1, GammaW(y, beta)/wx) * beta * math.Exp(-beta*y)
	}
	return 1 - simpson(g, 0, ymax, m)
}

// simpson integrates g over [a, b] by the composite Simpson rule with 2m intervals.
func simpson(g func(float64) float64, a, b float64, m int) float64 {
	n := 2 * m
	h := (b - a) / float64(n)
	s := g(a) + g(b)
	for i := 1; i < n; i++ {
		w := 2.0
		if i%2 == 1 {
			w = 4
		}
		s += w * g(a+float64(i)*h)
	}
	return s * h / 3
}

// GibbsSystematic makes one sweep of the systematic scan Gibbs sampler for the bivariate normal law with the
// means 0, the variances 1 and the correlation rho: first x from N(ρy, 1 - ρ²), then y from N(ρx, 1 - ρ²).
func GibbsSystematic(rho, x, y float64, r *rand.Rand) (float64, float64) {
	s := math.Sqrt(1 - rho*rho)
	x = rho*y + s*r.NormFloat64()
	y = rho*x + s*r.NormFloat64()
	return x, y
}

// GibbsRandom makes one step of the random scan Gibbs sampler for the same law: it updates x or y, each with the
// probability 1/2.
func GibbsRandom(rho, x, y float64, r *rand.Rand) (float64, float64) {
	s := math.Sqrt(1 - rho*rho)
	if r.Float64() < 0.5 {
		x = rho*y + s*r.NormFloat64()
	} else {
		y = rho*x + s*r.NormFloat64()
	}
	return x, y
}

// SliceExp makes one step of the slice sampler for the density e^{-x} on [0, ∞). The level is u = U e^{-x}, the
// slice is [0, -log u) = [0, x + E) with E exponential, and the new point is uniform on it.
func SliceExp(x float64, r *rand.Rand) float64 {
	top := x + r.ExpFloat64()
	return r.Float64() * top
}

// SliceStep makes one step of the slice sampler for a density f on R with logf = log f, with the stepping-out
// procedure (width w, at most m steps) and the shrinkage procedure of Neal (2003, Figures 3 and 5).
func SliceStep(logf func(float64) float64, x, w float64, m int, r *rand.Rand) float64 {
	// The level, on the log scale: log u = log f(x) - E with E exponential.
	lu := logf(x) - r.ExpFloat64()
	// Stepping out: place an interval of width w at random around x and grow it.
	left := x - w*r.Float64()
	right := left + w
	j := int(math.Floor(float64(m) * r.Float64()))
	k := m - 1 - j
	for j > 0 && lu < logf(left) {
		left -= w
		j--
	}
	for k > 0 && lu < logf(right) {
		right += w
		k--
	}
	// Shrinkage: draw from the interval and cut it at each rejected point.
	for {
		x1 := left + r.Float64()*(right-left)
		if lu < logf(x1) {
			return x1
		}
		if x1 < x {
			left = x1
		} else {
			right = x1
		}
	}
}

// MALAStep makes one step of the Metropolis-adjusted Langevin algorithm with the step size h: the proposal is
// y = x + (h/2) ∇log π(x) + sqrt(h) Z, and the acceptance probability is that of Metropolis-Hastings for this
// proposal density. Chapter 9 studies it; here it only shows that a proposal which is not symmetric fits the
// same scheme.
func MALAStep(logpi LogDensity, grad func(x, g []float64), x []float64, h float64, r *rand.Rand) bool {
	d := len(x)
	gx := make([]float64, d)
	grad(x, gx)
	y := make([]float64, d)
	for i := range x {
		y[i] = x[i] + h/2*gx[i] + math.Sqrt(h)*r.NormFloat64()
	}
	gy := make([]float64, d)
	grad(y, gy)
	// log q(x, y) = -|y - x - (h/2)∇log π(x)|²/(2h) up to a constant.
	lq := func(from, to, g []float64) float64 {
		s := 0.0
		for i := range from {
			t := to[i] - from[i] - h/2*g[i]
			s += t * t
		}
		return -s / (2 * h)
	}
	la := logpi(y) + lq(y, x, gy) - logpi(x) - lq(x, y, gx)
	if la >= 0 || r.Float64() < math.Exp(la) {
		copy(x, y)
		return true
	}
	return false
}

// Rule is an acceptance rule on a finite space: the probability to accept a move from i to j, as a function of
// a = π(i)q(i, j) and b = π(j)q(j, i) with a > 0.
type Rule func(a, b *big.Rat) *big.Rat

// MetropolisRule is min(1, b/a).
func MetropolisRule(a, b *big.Rat) *big.Rat {
	t := new(big.Rat).Quo(b, a)
	if t.Cmp(big.NewRat(1, 1)) > 0 {
		return big.NewRat(1, 1)
	}
	return t
}

// BarkerRule is b/(a + b).
func BarkerRule(a, b *big.Rat) *big.Rat {
	s := new(big.Rat).Add(a, b)
	return new(big.Rat).Quo(b, s)
}

// FiniteMH builds the Metropolis-Hastings matrix P(i, j) = q(i, j) α(i, j) for i ≠ j, with the rejection mass
// on the diagonal, for a law pi > 0 and a proposal matrix q, in exact rational arithmetic.
func FiniteMH(pi []*big.Rat, q [][]*big.Rat, rule Rule) [][]*big.Rat {
	n := len(pi)
	P := make([][]*big.Rat, n)
	for i := 0; i < n; i++ {
		P[i] = make([]*big.Rat, n)
		rest := big.NewRat(1, 1)
		for j := 0; j < n; j++ {
			P[i][j] = new(big.Rat)
			if j == i || q[i][j].Sign() == 0 {
				continue
			}
			a := new(big.Rat).Mul(pi[i], q[i][j])
			b := new(big.Rat).Mul(pi[j], q[j][i])
			P[i][j].Mul(q[i][j], rule(a, b))
			rest.Sub(rest, P[i][j])
		}
		P[i][i] = rest
	}
	return P
}

// RatRow returns the rationals n_0/d, n_1/d, ....
func RatRow(d int64, num ...int64) []*big.Rat {
	v := make([]*big.Rat, len(num))
	for i, x := range num {
		v[i] = big.NewRat(x, d)
	}
	return v
}

// ToFloat converts a rational matrix to float64.
func ToFloat(P [][]*big.Rat) [][]float64 {
	F := make([][]float64, len(P))
	for i := range P {
		F[i] = make([]float64, len(P[i]))
		for j := range P[i] {
			F[i][j], _ = P[i][j].Float64()
		}
	}
	return F
}

// AsymVar is the asymptotic variance σ²(f, P) = 2⟨f̄, g⟩_π - ⟨f̄, f̄⟩_π of an irreducible chain on a finite set
// with the stationary law pi, where f̄ = f - π(f) and g solves the Poisson equation g - Pg = f̄ with π(g) = 0.
// It solves (I - P + 1π) g = f̄ by Gaussian elimination with partial pivoting.
func AsymVar(P [][]float64, pi, f []float64) float64 {
	n := len(pi)
	m := 0.0
	for i := range f {
		m += pi[i] * f[i]
	}
	fb := make([]float64, n)
	for i := range f {
		fb[i] = f[i] - m
	}
	A := make([][]float64, n)
	for i := range A {
		A[i] = make([]float64, n+1)
		for j := 0; j < n; j++ {
			A[i][j] = -P[i][j] + pi[j]
			if i == j {
				A[i][j]++
			}
		}
		A[i][n] = fb[i]
	}
	for c := 0; c < n; c++ {
		p := c
		for i := c + 1; i < n; i++ {
			if math.Abs(A[i][c]) > math.Abs(A[p][c]) {
				p = i
			}
		}
		A[c], A[p] = A[p], A[c]
		for i := c + 1; i < n; i++ {
			t := A[i][c] / A[c][c]
			for j := c; j <= n; j++ {
				A[i][j] -= t * A[c][j]
			}
		}
	}
	g := make([]float64, n)
	for i := n - 1; i >= 0; i-- {
		s := A[i][n]
		for j := i + 1; j < n; j++ {
			s -= A[i][j] * g[j]
		}
		g[i] = s / A[i][i]
	}
	v := 0.0
	for i := range fb {
		v += pi[i] * (2*fb[i]*g[i] - fb[i]*fb[i])
	}
	return v
}

// AccLimit is the limit 2Φ(-ℓ/2) of the acceptance rate of random walk Metropolis on N(0, I_d) with the step
// ℓ/√d, as d → ∞.
func AccLimit(l float64) float64 { return 2 * NormCDF(-l/2) }

// AccD is the exact stationary acceptance rate a_d(ℓ) = E[2Φ(-(ℓ/2) sqrt(R/d))] with R chi-squared with d
// degrees of freedom. It integrates over S = sqrt(R), whose density 2 s^(d-1) e^(-s²/2) / (2^(d/2) Γ(d/2)) is
// smooth on [0, ∞) for every d ≥ 1, by the composite Simpson rule.
func AccD(l float64, d int) float64 {
	k := float64(d) / 2
	lg, _ := math.Lgamma(k)
	dens := func(s float64) float64 {
		if s <= 0 {
			if d == 1 {
				return math.Exp(math.Log(2) - k*math.Log(2) - lg)
			}
			return 0
		}
		return math.Exp(math.Log(2) + (float64(d)-1)*math.Log(s) - s*s/2 - k*math.Log(2) - lg)
	}
	c := math.Sqrt(float64(d))
	a := math.Max(0, c-12)
	b := c + 12
	g := func(s float64) float64 { return dens(s) * 2 * NormCDF(-l/2*s/c) }
	return simpson(g, a, b, 20000)
}

// Speed is h(ℓ) = ℓ² 2Φ(-ℓ/2), the speed of the limit diffusion of random walk Metropolis on a product of
// standard normal laws.
func Speed(l float64) float64 { return l * l * AccLimit(l) }

// ArgmaxSpeed finds the maximum of Speed on [a, b] by golden section search.
func ArgmaxSpeed(a, b float64) float64 {
	g := (math.Sqrt(5) - 1) / 2
	c, d := b-g*(b-a), a+g*(b-a)
	for b-a > 1e-10 {
		if Speed(c) > Speed(d) {
			b, d = d, c
			c = b - g*(b-a)
		} else {
			a, c = c, d
			d = a + g*(b-a)
		}
	}
	return (a + b) / 2
}

// BatchMeans returns the mean of x and its standard error by nb batches of equal length.
func BatchMeans(x []float64, nb int) (mean, se float64) {
	L := len(x) / nb
	ms := make([]float64, nb)
	for b := 0; b < nb; b++ {
		s := 0.0
		for _, v := range x[b*L : (b+1)*L] {
			s += v
		}
		ms[b] = s / float64(L)
		mean += ms[b]
	}
	mean /= float64(nb)
	q := 0.0
	for _, m := range ms {
		q += (m - mean) * (m - mean)
	}
	return mean, math.Sqrt(q / float64(nb-1) / float64(nb))
}

// ACF returns the empirical autocorrelations of x at the lags 0, ..., maxLag.
func ACF(x []float64, maxLag int) []float64 {
	n := len(x)
	m := 0.0
	for _, v := range x {
		m += v
	}
	m /= float64(n)
	c := make([]float64, maxLag+1)
	for k := 0; k <= maxLag; k++ {
		s := 0.0
		for i := 0; i+k < n; i++ {
			s += (x[i] - m) * (x[i+k] - m)
		}
		c[k] = s / float64(n)
	}
	for k := maxLag; k >= 0; k-- {
		c[k] /= c[0]
	}
	return c
}

// ACFSE returns batch-means standard errors, with nb batches, of the sample autocorrelations r_k = c_k/c_0 that
// ACF returns for the lags 1, ..., maxLag. By the delta method, r_k - ρ_k is close to the mean of
// d_i = ((x_i - m)(x_{i+k} - m) - r_k (x_i - m)²)/c_0 over i < n - maxLag, and BatchMeans gives the standard error
// of that mean.
func ACFSE(x []float64, maxLag, nb int) []float64 {
	n := len(x)
	m := 0.0
	for _, v := range x {
		m += v
	}
	m /= float64(n)
	c0 := 0.0
	for _, v := range x {
		c0 += (v - m) * (v - m)
	}
	c0 /= float64(n)
	r := ACF(x, maxLag)
	se := make([]float64, maxLag+1)
	d := make([]float64, n-maxLag)
	for k := 1; k <= maxLag; k++ {
		for i := range d {
			d[i] = ((x[i]-m)*(x[i+k]-m) - r[k]*(x[i]-m)*(x[i]-m)) / c0
		}
		_, se[k] = BatchMeans(d, nb)
	}
	return se
}

// RandomScanVar is the asymptotic variance of f(x, y) = x per single update of the random scan Gibbs sampler
// for the standard bivariate normal law with the correlation rho, with p_1 = p_2 = 1/2, in exact arithmetic.
// One update has E[Z' | Z] = A Z with A = (1/2)[[1, rho], [rho, 1]], so Cov(X_0, X_k) = e_1' A^k S e_1 under
// the stationary law, with S = [[1, rho], [rho, 1]], and the sum over all k in Z is e_1' (2(I - A)^{-1} - I) S e_1.
func RandomScanVar(rho *big.Rat) *big.Rat {
	half := big.NewRat(1, 2)
	one := big.NewRat(1, 1)
	// I - A = [[1/2, -rho/2], [-rho/2, 1/2]], with the determinant (1 - rho^2)/4.
	hr := new(big.Rat).Mul(half, rho)
	det := new(big.Rat).Sub(new(big.Rat).Mul(half, half), new(big.Rat).Mul(hr, hr))
	// (I - A)^{-1} = [[1/2, rho/2], [rho/2, 1/2]] / det; B = 2 (I - A)^{-1} - I.
	b11 := new(big.Rat).Sub(new(big.Rat).Quo(one, det), one)
	b12 := new(big.Rat).Quo(rho, det)
	// e_1' B S e_1 = b11 * 1 + b12 * rho.
	return new(big.Rat).Add(b11, new(big.Rat).Mul(b12, rho))
}

// GaussRWReject is the rejection probability r(x) of the Metropolis chain for π = N(0, 1) with the proposal
// N(x, 1), by the midpoint rule with 200000 cells on [x - 16, x + 16].
func GaussRWReject(x float64) float64 {
	g := func(y float64) float64 {
		q := math.Exp(-(y-x)*(y-x)/2) / math.Sqrt(2*math.Pi)
		return q * math.Min(1, math.Exp(-(y*y-x*x)/2))
	}
	s, m := 0.0, 200000
	a, b := x-16, x+16
	h := (b - a) / float64(m)
	for i := 0; i < m; i++ {
		s += g(a + (float64(i)+0.5)*h)
	}
	return 1 - s*h
}
