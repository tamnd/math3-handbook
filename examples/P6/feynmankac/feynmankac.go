// Package feynmankac computes the numbers of Chapter 12 of volume P6,
// Stochastic Calculus: the time that a Brownian path spends above 0, the
// formula of Feynman and Kac by simulation and by an implicit finite
// difference scheme, exit times from the unit disk, the Ornstein-Uhlenbeck
// process, a Langevin sampler for a double well, and a sampler by the
// reversed equation.
//
// The generator is SplitMix64 with the Box-Muller transform, the same as in
// examples/P6/localtime, so that the figure programs of the chapter can draw
// the same paths.
package feynmankac

import (
	"math"
)

// Source is a SplitMix64 generator.
type Source struct {
	state uint64
	spare float64
	has   bool
}

// NewSource returns a generator with the given seed.
func NewSource(seed uint64) *Source {
	return &Source{state: seed}
}

// Uint64 returns the next 64 random bits.
func (s *Source) Uint64() uint64 {
	s.state += 0x9e3779b97f4a7c15
	z := s.state
	z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9
	z = (z ^ (z >> 27)) * 0x94d049bb133111eb
	return z ^ (z >> 31)
}

// Uniform returns a number in the open interval (0, 1).
func (s *Source) Uniform() float64 {
	return (float64(s.Uint64()>>11) + 0.5) / (1 << 53)
}

// Normal returns a standard normal number. Box-Muller makes two numbers
// from two uniforms; the second one is kept for the next call.
func (s *Source) Normal() float64 {
	if s.has {
		s.has = false
		return s.spare
	}
	u, v := s.Uniform(), s.Uniform()
	r := math.Sqrt(-2 * math.Log(u))
	s.spare, s.has = r*math.Sin(2*math.Pi*v), true
	return r * math.Cos(2*math.Pi*v)
}

// Phi is the standard normal distribution function.
func Phi(x float64) float64 {
	return 0.5 * math.Erfc(-x/math.Sqrt2)
}

// ArcsineCDF is the arcsine law (2/pi) arcsin sqrt(a) on [0, 1].
func ArcsineCDF(a float64) float64 {
	return 2 / math.Pi * math.Asin(math.Sqrt(a))
}

// TimeAbove follows a Brownian path on [0, 1] in n steps and returns the
// fraction of the points k/n, k = 1, ..., n, at which the path is above 0.
func TimeAbove(src *Source, n int) float64 {
	sd := math.Sqrt(1 / float64(n))
	// region above
	x, count := 0.0, 0
	for k := 0; k < n; k++ {
		x += sd * src.Normal()
		if x > 0 {
			count++
		}
	}
	// endregion
	return float64(count) / float64(n)
}

// ArcsineFraction returns the fraction of paths with TimeAbove at most a,
// and its standard error.
func ArcsineFraction(seed uint64, n, paths int, a float64) (p, se float64) {
	src := NewSource(seed)
	hits := 0
	for i := 0; i < paths; i++ {
		if TimeAbove(src, n) <= a {
			hits++
		}
	}
	p = float64(hits) / float64(paths)
	return p, math.Sqrt(p * (1 - p) / float64(paths))
}

// KacTransform is 1/sqrt(alpha (alpha + lambda)), the integral over t of
// e^{-alpha t} E_0 e^{-lambda A_t}.
func KacTransform(alpha, lambda float64) float64 {
	return 1 / math.Sqrt(alpha*(alpha+lambda))
}

// KacSimulated estimates the same integral as (1/alpha) E e^{-lambda T A_1},
// where T has the exponential law with the rate alpha and is independent of
// the path, since A_T has the law of T A_1. It returns the estimates for
// each lambda and their standard errors.
func KacSimulated(seed uint64, n, paths int, alpha float64, lambdas []float64) (mean, se []float64) {
	src, times := NewSource(seed), NewSource(seed+1)
	a, t := make([]float64, paths), make([]float64, paths)
	for i := range a {
		a[i] = TimeAbove(src, n)
		t[i] = -math.Log(times.Uniform()) / alpha
	}
	for _, l := range lambdas {
		var s, s2 float64
		for i := range a {
			w := math.Exp(-l*t[i]*a[i]) / alpha
			s += w
			s2 += w * w
		}
		m := s / float64(paths)
		mean = append(mean, m)
		se = append(se, math.Sqrt((s2/float64(paths)-m*m)/float64(paths)))
	}
	return mean, se
}

// FeynmanKacMC estimates E_x[exp(-int_0^t V(X_s) ds) f(X_t)] for
// dX = b(X) dt + sigma(X) dB by the scheme of Euler and Maruyama with n
// steps, with the trapezoid rule for the integral. It returns the mean over
// the paths and its standard error.
func FeynmanKacMC(seed uint64, b, sigma, V, f func(float64) float64, x0, t float64, n, paths int) (mean, se float64) {
	src := NewSource(seed)
	h := t / float64(n)
	sq := math.Sqrt(h)
	var s, s2 float64
	for i := 0; i < paths; i++ {
		// region fkmc
		x, integral := x0, 0.0
		for k := 0; k < n; k++ {
			y := x + b(x)*h + sigma(x)*sq*src.Normal()
			integral += 0.5 * h * (V(x) + V(y))
			x = y
		}
		w := math.Exp(-integral) * f(x)
		// endregion
		s += w
		s2 += w * w
	}
	mean = s / float64(paths)
	return mean, math.Sqrt((s2/float64(paths) - mean*mean) / float64(paths))
}

// Implicit solves u_t = (1/2) u_xx - V u, u(0) = f, on [-L, L] with u = 0 at
// the ends, by central differences on nx intervals in x and nt implicit
// steps in t up to the time t. It returns the grid and the values at t.
func Implicit(V, f func(float64) float64, L float64, nx, nt int, t float64) (xs, u []float64) {
	dx, dt := 2*L/float64(nx), t/float64(nt)
	xs, u = make([]float64, nx+1), make([]float64, nx+1)
	for j := range xs {
		xs[j] = -L + float64(j)*dx
		u[j] = f(xs[j])
	}
	u[0], u[nx] = 0, 0
	r := dt / (2 * dx * dx)
	m := nx - 1
	c, d := make([]float64, m), make([]float64, m)
	for step := 0; step < nt; step++ {
		// (1 + 2r + dt V_j) u_j - r u_{j-1} - r u_{j+1} = old u_j, solved by the
		// Thomas algorithm for the tridiagonal system.
		// region implicit
		for j := 1; j <= m; j++ {
			diag := 1 + 2*r + dt*V(xs[j])
			if j == 1 {
				c[0], d[0] = -r/diag, u[1]/diag
				continue
			}
			den := diag + r*c[j-2]
			c[j-1] = -r / den
			d[j-1] = (u[j] + r*d[j-2]) / den
		}
		u[m] = d[m-1]
		for j := m - 1; j >= 1; j-- {
			u[j] = d[j-1] - c[j-1]*u[j+1]
		}
		// endregion
	}
	return xs, u
}

// QuadraticExact is E exp(-lambda int_0^1 B_s^2 ds) = (cosh sqrt(2 lambda))^{-1/2}.
func QuadraticExact(lambda float64) float64 {
	return 1 / math.Sqrt(math.Cosh(math.Sqrt(2*lambda)))
}

// ExitLaplace is E_0 e^{-lambda tau} = 1/cosh sqrt(2 lambda) for the exit
// time tau of (-1, 1).
func ExitLaplace(lambda float64) float64 {
	return 1 / math.Cosh(math.Sqrt(2*lambda))
}

// BallExit is E_x tau = (R^2 - |x|^2)/d for the ball of radius R in R^d.
func BallExit(r, R float64, d int) float64 {
	return (R*R - r*r) / float64(d)
}

// DiskExit follows a planar Brownian path from (x, y) in steps of length h,
// each step with two normals, until it is outside the unit disk. It returns
// the time and the first point outside.
func DiskExit(src *Source, x, y, h float64) (tau, ex, ey float64) {
	sq := math.Sqrt(h)
	// region exit
	n := 0
	for x*x+y*y < 1 {
		x += sq * src.Normal()
		y += sq * src.Normal()
		n++
	}
	// endregion
	return float64(n) * h, x, y
}

// MeanExit returns the mean of the exit times of paths paths from (x, 0),
// one after the other from one Source, and its standard error.
func MeanExit(seed uint64, x, h float64, paths int) (mean, se float64) {
	src := NewSource(seed)
	var s, s2 float64
	for i := 0; i < paths; i++ {
		t, _, _ := DiskExit(src, x, 0, h)
		s += t
		s2 += t * t
	}
	mean = s / float64(paths)
	return mean, math.Sqrt((s2/float64(paths) - mean*mean) / float64(paths))
}

// OUExact returns the mean x0 e^{-t} and the variance (1 - e^{-2t})/2 of
// dX = -X dt + dB at the time t from x0.
func OUExact(x0, t float64) (mean, variance float64) {
	return x0 * math.Exp(-t), (1 - math.Exp(-2*t)) / 2
}

// OUDensity is the density at y of dX = -X dt + dB at the time t from x0.
func OUDensity(x0, t, y float64) float64 {
	m, v := OUExact(x0, t)
	return math.Exp(-(y-m)*(y-m)/(2*v)) / math.Sqrt(2*math.Pi*v)
}

// OUSimulate runs dX = -X dt + dB from x0 to the time t by the scheme of
// Euler and Maruyama with n steps, and returns the sample mean and variance
// at t and the standard error of the mean.
func OUSimulate(seed uint64, x0, t float64, n, paths int) (mean, variance, se float64) {
	src := NewSource(seed)
	h := t / float64(n)
	sq := math.Sqrt(h)
	var s, s2 float64
	for i := 0; i < paths; i++ {
		x := x0
		for k := 0; k < n; k++ {
			x += -x*h + sq*src.Normal()
		}
		s += x
		s2 += x * x
	}
	mean = s / float64(paths)
	variance = s2/float64(paths) - mean*mean
	return mean, variance, math.Sqrt(variance / float64(paths))
}

// DoubleWell is U(x) = (x^2 - 1)^2, and DoubleWellGrad is U'(x).
func DoubleWell(x float64) float64     { return (x*x - 1) * (x*x - 1) }
func DoubleWellGrad(x float64) float64 { return 4 * x * (x*x - 1) }

// Langevin runs dX = -U'(X) dt + sqrt(2) dB from x0 in n steps of length h
// by the scheme of Euler and Maruyama, and returns the n + 1 points.
func Langevin(seed uint64, grad func(float64) float64, x0, h float64, n int) []float64 {
	src := NewSource(seed)
	out := make([]float64, n+1)
	out[0] = x0
	sq := math.Sqrt(2 * h)
	x := x0
	for k := 1; k <= n; k++ {
		// region langevin
		x += -grad(x)*h + sq*src.Normal()
		// endregion
		out[k] = x
	}
	return out
}

// GibbsMean returns Z = int e^{-U} and int g e^{-U} / Z over [a, b], by
// Simpson's rule on m (even) intervals.
func GibbsMean(U, g func(float64) float64, a, b float64, m int) (Z, mean float64) {
	h := (b - a) / float64(m)
	var z, s float64
	for j := 0; j <= m; j++ {
		w := 2.0
		if j == 0 || j == m {
			w = 1
		} else if j%2 == 1 {
			w = 4
		}
		x := a + float64(j)*h
		e := math.Exp(-U(x))
		z += w * e
		s += w * g(x) * e
	}
	return z * h / 3, s / z
}

// Score is the gradient in x of log p_t for the law of
// dX = -X dt + sqrt(2) dB at the time t, from mass 1/2 at -1 and at 1:
// p_t is the mixture of N(m, v) and N(-m, v) with m = e^{-t} and
// v = 1 - e^{-2t}.
func Score(t, x float64) float64 {
	m, v := math.Exp(-t), 1-math.Exp(-2*t)
	return (-x + m*math.Tanh(m*x/v)) / v
}

// Reverse starts particles from the law p_T and runs the reversed equation
// dY = (Y + 2 Score(T - s, Y)) ds + sqrt(2) dW for s from 0 to T - delta in
// n steps. The first half of the particles starts from N(m, v) and the
// second half from N(-m, v), with m = e^{-T} and v = 1 - e^{-2T}. The starts
// use one normal for each particle, and so does each step, in order. It
// returns the starts and the ends.
func Reverse(seed uint64, T, delta float64, n, particles int) (start, end []float64) {
	src := NewSource(seed)
	m, v := math.Exp(-T), 1-math.Exp(-2*T)
	start = make([]float64, particles)
	for i := range start {
		sign := 1.0
		if 2*i >= particles {
			sign = -1
		}
		start[i] = sign*m + math.Sqrt(v)*src.Normal()
	}
	end = append([]float64(nil), start...)
	h := (T - delta) / float64(n)
	sq := math.Sqrt(2 * h)
	for k := 0; k < n; k++ {
		s := float64(k) * h
		for i := range end {
			// region reverse
			y := end[i]
			end[i] = y + (y+2*Score(T-s, y))*h + sq*src.Normal()
			// endregion
		}
	}
	return start, end
}
