package singular

import "math"

// gauss returns the nodes and weights of Gauss's rule on (a, b).
func gauss(a, b float64, n int) (x, w []float64) {
	x, w = make([]float64, n), make([]float64, n)
	for i := range x {
		z := math.Cos(math.Pi * (float64(i) + 0.75) / (float64(n) + 0.5))
		dp := 0.0
		for it := 0; it < 100; it++ {
			p, q := 1.0, 0.0
			for j := 1; j <= n; j++ {
				p, q = (float64(2*j-1)*z*p-float64(j-1)*q)/float64(j), p
			}
			dp = float64(n) * (z*p - q) / (z*z - 1)
			step := p / dp
			z -= step
			if math.Abs(step) < 1e-15 {
				break
			}
		}
		x[i] = (a+b)/2 - (b-a)/2*z
		w[i] = (b - a) / ((1 - z*z) * dp * dp)
	}
	return x, w
}

func integrate(f func(u float64) float64, a, b float64, n int) float64 {
	x, w := gauss(a, b, n)
	sum := 0.0
	for i := range x {
		sum += w[i] * f(x[i])
	}
	return sum
}

// The three functions below compute the integrals directly, without the
// formulas for Chebyshev polynomials. They take phi(t) sqrt(1-t^2) as g and
// put t = cos v. The part around the singular point x = cos u is folded, so
// that the singular terms cancel.

func fold(h func(v float64) float64, x float64, n int) float64 {
	u := math.Acos(x)
	r := math.Min(u, math.Pi-u)
	sum := integrate(func(s float64) float64 { return h(u+s) + h(u-s) }, 0, r, n)
	if u < math.Pi-u {
		return sum + integrate(h, 2*u, math.Pi, n)
	}
	return sum + integrate(h, 0, 2*u-math.Pi, n)
}

// PV returns 1/pi times the principal value of the integral of phi(t)/(t-x).
func PV(g func(t float64) float64, x float64, n int) float64 {
	return fold(func(v float64) float64 { return g(math.Cos(v)) / (math.Cos(v) - x) }, x, n) / math.Pi
}

// LogIntegral returns -1/pi times the integral of log|x-t| phi(t). The
// substitution s = r q^3 near x makes the logarithm harmless.
func LogIntegral(g func(t float64) float64, x float64, n int) float64 {
	h := func(v float64) float64 { return g(math.Cos(v)) * math.Log(math.Abs(math.Cos(v)-x)) }
	if x >= 1 || x <= -1 {
		return -integrate(h, 0, math.Pi, n) / math.Pi
	}
	u := math.Acos(x)
	side := func(sign, r float64) float64 {
		return integrate(func(q float64) float64 { return h(u+sign*r*q*q*q) * 3 * r * q * q }, 0, 1, n)
	}
	return -(side(1, math.Pi-u) + side(-1, u)) / math.Pi
}

// FinitePart returns 1/pi times the finite part of the integral of
// phi(t)/(t-x)^2 for a function phi that is 0 at both ends. It computes the
// integral over |t-x| > eps minus 2 phi(x)/eps for two gaps and removes the
// error of the order eps by extrapolation.
func FinitePart(phi func(t float64) float64, x, eps float64, n int) float64 {
	cut := func(e float64) float64 {
		side := func(sign, length float64) float64 {
			f := func(q float64) float64 {
				s := e * math.Pow(length/e, q)
				return phi(x+sign*s) / s
			}
			return integrate(f, 0, 1, n) * math.Log(length/e)
		}
		return side(1, 1-x) + side(-1, 1+x) - 2*phi(x)/e
	}
	return (2*cut(eps/2) - cut(eps)) / math.Pi
}
