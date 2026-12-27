package wienerhopf

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/N24/fredholm"
	"github.com/tamnd/math3-handbook/examples/N24/layers"
)

// E returns the exponential integral E_n(x), the integral of exp(-xs)/s^n over
// s > 1, for n = 1, 2, 3 and x >= 0.
func E(n int, x float64) float64 {
	if n > 1 {
		if x == 0 {
			return 1 / float64(n-1)
		}
		return (math.Exp(-x) - x*E(n-1, x)) / float64(n-1)
	}
	if x == 0 {
		return math.Inf(1)
	}
	if x < 2 { // the power series
		const euler = 0.57721566490153286
		sum, term := -euler-math.Log(x), 1.0
		for m := 1; m < 40; m++ {
			term *= -x / float64(m)
			sum -= term / float64(m)
		}
		return sum
	}
	f := 0.0 // the continued fraction 1/(x + 1/(1 + 1/(x + 2/(1 + 2/(x + ...
	for m := 120; m >= 1; m-- {
		f = float64(m) / (1 + float64(m)/(x+f))
	}
	return math.Exp(-x) / (x + f)
}

// smooth returns sigma_1(tan s) = (1 - s cot s)/sin^2 s.
func smooth(s float64) float64 {
	if s < 0.05 {
		q := s * s
		return (1.0/3 + q/45 + 2*q*q/945 + q*q*q/4725) * q / (math.Sin(s) * math.Sin(s))
	}
	return (1 - s/math.Tan(s)) / (math.Sin(s) * math.Sin(s))
}

func integrate(f func(float64) float64, a, b float64, pieces int) float64 {
	r := fredholm.Gauss(0, 1, 40)
	h, sum := (b-a)/float64(pieces), 0.0
	for p := 0; p < pieces; p++ {
		for i, x := range r.X {
			sum += h * r.W[i] * f(a+(float64(p)+x)*h)
		}
	}
	return sum
}

// Hopf returns Hopf's constant.
func Hopf() float64 {
	// region hopf
	f := func(x float64) float64 {
		if x < 0.05 { // 3/x^2 - 1/(1 - x cot x) by its power series
			q := x * x
			v := 1.0/15 + 2*q/315 + q*q/1575
			return 3 * v / (1 + q*v)
		}
		return 3/(x*x) - 1/(1-x/math.Tan(x))
	}
	return 6/(math.Pi*math.Pi) + integrate(f, 0, math.Pi/2, 4)/math.Pi
	// endregion
}

// H returns H(mu) = (1 + mu)/tau_+(i/mu) for 0 < mu <= 1. The logarithm of
// tau_+(ia) is (a/pi) times the integral of log sigma_1(s)/(s^2 + a^2) over
// s > 0.
func H(mu float64) float64 {
	log := integrate(func(s float64) float64 {
		c := mu * math.Sin(s)
		return mu * math.Log(smooth(s)) / (c*c + math.Cos(s)*math.Cos(s))
	}, 0, math.Pi/2, 20) / math.Pi
	return (1 + mu) * math.Exp(-log)
}

// J returns the solution of Milne's equation at x by Hopf's integral formula.
func J(x float64) float64 {
	sum := integrate(func(t float64) float64 {
		m := 1 - t*t*t*t
		a, b := 1-m/2*math.Log((1+m)/(1-m)), math.Pi*m/2
		return 4 * t * t * t * math.Exp(-x/m) / (H(m) * (a*a + b*b))
	}, 0, 1, 2)
	return x + Hopf() - sum/(2*math.Sqrt(3))
}

// Bounded solves v(x) = f(x) + (1/2) integral of E_1(|x - y|) v(y) over y > 0
// for a bounded v. It takes v linear between the nodes L (i/n)^2, and constant
// after L. It returns the nodes and the values.
func Bounded(f func(x float64) float64, L float64, n int) (x, v []float64) {
	// region bounded
	x = make([]float64, n+1)
	for i := range x {
		x[i] = L * float64(i*i) / float64(n*n)
	}
	a, b := make([][]float64, n+1), make([]float64, n+1)
	for i := range a {
		a[i] = make([]float64, n+1)
		for j := 0; j < n; j++ {
			m0, m1 := moments(x[j]-x[i], x[j+1]-x[i])
			w := (m1 - (x[j]-x[i])*m0) / (x[j+1] - x[j])
			a[i][j] -= m0 - w
			a[i][j+1] -= w
		}
		a[i][n] -= E(2, L-x[i]) / 2
		a[i][i]++
		b[i] = f(x[i])
	}
	return x, layers.Solve(a, b)
	// endregion
}

// moments returns the integrals of E_1(|s|)/2 and of s E_1(|s|)/2 over (a, b),
// where 0 is not inside.
func moments(a, b float64) (m0, m1 float64) {
	if a < 0 {
		m0, m1 = moments(-b, -a)
		return m0, -m1
	}
	p := func(s float64) (float64, float64) { return -E(2, s), -s*E(2, s) - E(3, s) }
	a0, a1 := p(a)
	b0, b1 := p(b)
	return (b0 - a0) / 2, (b1 - a1) / 2
}

// Atmosphere returns the values of J at the nodes from J(x) = x + v(x).
func Atmosphere(L float64, n int) (x, v []float64) {
	return Bounded(func(x float64) float64 { return E(3, x) / 2 }, L, n)
}
