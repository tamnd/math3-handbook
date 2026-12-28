// Package control computes the numbers of Chapter 10 of volume P6,
// Stochastic Calculus: the Merton fraction, the Riccati equation of the
// linear quadratic regulator by the Runge-Kutta method, an explicit
// finite-difference solver of the Hamilton-Jacobi-Bellman equation of the
// regulator, and the perpetual put with a simulation of its stopping rules.
//
// The generator is SplitMix64 with the Box-Muller transform, the same as in
// examples/P6/sde.
package control

import (
	"math"
)

// Source is a SplitMix64 generator.
type Source struct {
	state uint64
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

// Normals returns two independent standard normal numbers by Box-Muller.
func (s *Source) Normals() (float64, float64) {
	u, v := s.Uniform(), s.Uniform()
	r := math.Sqrt(-2 * math.Log(u))
	return r * math.Cos(2*math.Pi*v), r * math.Sin(2*math.Pi*v)
}

// MertonFraction returns the optimal fraction (mu - r)/(gamma sigma^2) of
// wealth in the stock, for the utility x^(1-gamma)/(1-gamma).
func MertonFraction(mu, r, sigma, gamma float64) float64 {
	return (mu - r) / (gamma * sigma * sigma)
}

// MertonRate returns lambda = (1-gamma)(r + (mu-r)^2/(2 gamma sigma^2)), so
// that the value is exp(lambda (T-t)) x^(1-gamma)/(1-gamma).
func MertonRate(mu, r, sigma, gamma float64) float64 {
	return (1 - gamma) * (r + (mu-r)*(mu-r)/(2*gamma*sigma*sigma))
}

// Growth returns r + pi (mu - r) - gamma pi^2 sigma^2 / 2. For the constant
// fraction pi, the expected utility at the time T is
// x^(1-gamma)/(1-gamma) exp((1-gamma) T Growth).
func Growth(pi, mu, r, sigma, gamma float64) float64 {
	return r + pi*(mu-r) - gamma*pi*pi*sigma*sigma/2
}

// ExpectedUtility returns E[X_T^(1-gamma)/(1-gamma)] for the constant
// fraction pi and the start x.
func ExpectedUtility(pi, x, t, mu, r, sigma, gamma float64) float64 {
	return math.Pow(x, 1-gamma) / (1 - gamma) * math.Exp((1-gamma)*t*Growth(pi, mu, r, sigma, gamma))
}

// riccatiRHS is dp/dt = -2 a p + b^2 p^2 / r - q.
func riccatiRHS(p, a, b, q, r float64) float64 {
	return -2*a*p + b*b*p*p/r - q
}

// Riccati solves p' = -2 a p + b^2 p^2 / r - q backward from p(T) = gT by
// the classical Runge-Kutta method with n steps. It returns p and
// c(t) = sigma^2 int_t^T p(s) ds at the times kT/n, k = 0, ..., n.
func Riccati(a, b, q, r, gT, sigma, T float64, n int) (p, c []float64) {
	p = make([]float64, n+1)
	c = make([]float64, n+1)
	h := T / float64(n)
	p[n] = gT
	for k := n; k > 0; k-- {
		y := p[k]
		k1 := riccatiRHS(y, a, b, q, r)
		k2 := riccatiRHS(y-h/2*k1, a, b, q, r)
		k3 := riccatiRHS(y-h/2*k2, a, b, q, r)
		k4 := riccatiRHS(y-h*k3, a, b, q, r)
		p[k-1] = y - h/6*(k1+2*k2+2*k3+k4)
		c[k-1] = c[k] + sigma*sigma*h/2*(p[k]+p[k-1])
	}
	return p, c
}

// RiccatiLimit returns the positive root of b^2 p^2 / r - 2 a p - q = 0, the
// limit of p(0) as the horizon grows.
func RiccatiLimit(a, b, q, r float64) float64 {
	return (a + math.Sqrt(a*a+b*b*q/r)) * r / (b * b)
}

// RegulatorFD solves the equation of Hamilton, Jacobi and Bellman of the
// regulator, v_t + a x v_x + sigma^2/2 v_xx + q x^2 - b^2 v_x^2/(4r) = 0
// with v(T, x) = gT x^2, by the explicit scheme with central differences on
// nx points of [-L, L] and nt steps in time. The values at x = -L and x = L
// come from the Riccati equation. It returns the grid and v(0, .).
func RegulatorFD(a, b, q, r, sigma, gT, T, L float64, nx, nt int) (x, v []float64) {
	x = make([]float64, nx)
	v = make([]float64, nx)
	dx := 2 * L / float64(nx-1)
	for i := range x {
		x[i] = -L + float64(i)*dx
		v[i] = gT * x[i] * x[i]
	}
	p, c := Riccati(a, b, q, r, gT, sigma, T, nt)
	dt := T / float64(nt)
	w := make([]float64, nx)
	for k := nt; k > 0; k-- {
		for i := 1; i < nx-1; i++ {
			vx := (v[i+1] - v[i-1]) / (2 * dx)
			vxx := (v[i+1] - 2*v[i] + v[i-1]) / (dx * dx)
			w[i] = v[i] + dt*(a*x[i]*vx+sigma*sigma/2*vxx+q*x[i]*x[i]-b*b*vx*vx/(4*r))
		}
		w[0] = p[k-1]*L*L + c[k-1]
		w[nx-1] = w[0]
		v, w = w, v
	}
	return x, v
}

// PutBoundary returns the exercise level b = gamma K/(1+gamma) of the
// perpetual American put, with gamma = 2r/sigma^2.
func PutBoundary(r, sigma, K float64) float64 {
	g := 2 * r / (sigma * sigma)
	return g * K / (1 + g)
}

// PutStop returns (K - b)(x/b)^(-gamma), the mean discounted payoff of
// stopping at the first time the price falls to b <= x.
func PutStop(x, b, r, sigma, K float64) float64 {
	g := 2 * r / (sigma * sigma)
	return (K - b) * math.Pow(x/b, -g)
}

// PutValue returns the value of the perpetual put at the price x.
func PutValue(x, r, sigma, K float64) float64 {
	b := PutBoundary(r, sigma, K)
	if x <= b {
		return K - x
	}
	return PutStop(x, b, r, sigma, K)
}

// PutStopTruncated returns E[exp(-r tau) (K - b); tau <= H] for the first
// time tau that the price from x falls to b < x. The log price has the drift
// nu = r - sigma^2/2, and the density of tau is that of the first passage of
// a Brownian motion with drift to the distance ln(x/b). Simpson's rule with
// n intervals computes the integral.
func PutStopTruncated(x, b, r, sigma, K, H float64, n int) float64 {
	a := math.Log(x / b)
	nu := r - sigma*sigma/2
	f := func(t float64) float64 {
		if t <= 0 {
			return 0
		}
		d := a / (sigma * math.Sqrt(2*math.Pi*t*t*t)) * math.Exp(-(a+nu*t)*(a+nu*t)/(2*sigma*sigma*t))
		return math.Exp(-r*t) * d
	}
	h := H / float64(n)
	s := f(0) + f(H)
	for i := 1; i < n; i++ {
		if i%2 == 1 {
			s += 4 * f(float64(i)*h)
		} else {
			s += 2 * f(float64(i)*h)
		}
	}
	return (K - b) * s * h / 3
}

// PutStopSim estimates, for each level b in levels, the mean discounted
// payoff E[exp(-r tau_b) (K - b); tau_b <= H] by simulating paths of the
// price from x with steps of length H/steps. A crossing between two grid
// points is detected with the law of the Brownian bridge: the log price
// crosses the level l on a step from y0 to y1, both above l, with the
// probability exp(-2 (y0 - l)(y1 - l)/(sigma^2 h)). It returns the means and
// their standard errors. The payoff is discounted at the end of the step in
// which the crossing happens. When steps is odd, the second normal of the
// last pair is not used.
func PutStopSim(levels []float64, x, r, sigma, K, H float64, steps, paths int, seed uint64) (mean, se []float64) {
	s := NewSource(seed)
	m := len(levels)
	mean = make([]float64, m)
	se = make([]float64, m)
	sq := make([]float64, m)
	l := make([]float64, m)
	for j, b := range levels {
		l[j] = math.Log(b / x)
	}
	h := H / float64(steps)
	drift := (r - sigma*sigma/2) * h
	sd := sigma * math.Sqrt(h)
	hit := make([]bool, m)
	pay := make([]float64, m)
	for p := 0; p < paths; p++ {
		for j := range hit {
			hit[j], pay[j] = false, 0
		}
		left := m
		y := 0.0
		for k := 0; k < steps && left > 0; k += 2 {
			z1, z2 := s.Normals()
			for i, z := range []float64{z1, z2} {
				if k+i >= steps {
					break
				}
				y1 := y + drift + sd*z
				u := s.Uniform()
				t := float64(k+1+i) * h
				for j := range l {
					if hit[j] {
						continue
					}
					if y1 <= l[j] || u < math.Exp(-2*(y-l[j])*(y1-l[j])/(sd*sd)) {
						hit[j] = true
						pay[j] = math.Exp(-r*t) * (K - levels[j])
						left--
					}
				}
				y = y1
			}
		}
		for j := range pay {
			mean[j] += pay[j]
			sq[j] += pay[j] * pay[j]
		}
	}
	n := float64(paths)
	for j := range mean {
		mean[j] /= n
		se[j] = math.Sqrt((sq[j]/n - mean[j]*mean[j]) / n)
	}
	return mean, se
}
