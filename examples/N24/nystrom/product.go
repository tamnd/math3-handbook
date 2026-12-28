package nystrom

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/N24/fredholm"
	"github.com/tamnd/math3-handbook/examples/N24/layers"
)

// Graded returns the points T (i/m)^r for i = 0, ..., m.
func Graded(T, r float64, m int) []float64 {
	t := make([]float64, m+1)
	for i := range t {
		t[i] = T * math.Pow(float64(i)/float64(m), r)
	}
	return t
}

// Pair returns the two integrals of (t-s)^(-a) times a linear function that is
// 1 at one end of [lo, hi] and 0 at the other, for hi <= t and a < 1.
func Pair(t, lo, hi, a float64) (left, right float64) {
	d, p := hi-lo, t-hi
	if p > 2*d { // the closed form would lose digits, and the integrand is smooth
		r := fredholm.Gauss(0, 1, 8)
		for i, x := range r.X {
			w := r.W[i] * d * math.Pow(p+x*d, -a)
			left += w * x
			right += w * (1 - x)
		}
		return left, right
	}
	// region pair
	q := t - lo
	zero := (math.Pow(q, 1-a) - math.Pow(p, 1-a)) / (1 - a)
	one := (math.Pow(q, 2-a) - math.Pow(p, 2-a)) / (2 - a)
	return (one - p*zero) / d, (q*zero - one) / d
	// endregion
}

// Volterra solves u(t) = g(t) + integral over s < t of (t-s)^(-a) h(t, s) u(s)
// on the points t[0] = 0 < t[1] < ... . Between two points the product h u is
// replaced by a linear function of s.
func Volterra(g func(t float64) float64, h fredholm.Kernel, a float64, t []float64) []float64 {
	// region volterra
	u := make([]float64, len(t))
	u[0] = g(0)
	for i := 1; i < len(t); i++ {
		sum, own := g(t[i]), 0.0
		for j := 1; j <= i; j++ {
			left, right := Pair(t[i], t[j-1], t[j], a)
			sum += left * h(t[i], t[j-1]) * u[j-1]
			if j < i {
				sum += right * h(t[i], t[j]) * u[j]
			} else {
				own = right * h(t[i], t[i])
			}
		}
		u[i] = sum / (1 - own)
	}
	return u
	// endregion
}

// AbelFirst solves Abel's equation: the integral over s < t of (t-s)^(-a) u(s)
// is f(t). It uses the same weights on the points t, and start is u(0).
func AbelFirst(f func(t float64) float64, start, a float64, t []float64) []float64 {
	u := make([]float64, len(t))
	u[0] = start
	for i := 1; i < len(t); i++ {
		sum := f(t[i])
		for j := 1; j <= i; j++ {
			left, right := Pair(t[i], t[j-1], t[j], a)
			sum -= left * u[j-1]
			if j < i {
				sum -= right * u[j]
			} else {
				u[i] = sum / right
			}
		}
	}
	return u
}

// SquareError solves the Dirichlet problem in the square with the corners
// (+-1, +-1) with a double layer potential and m nodes on each side, for data f
// of a harmonic function. It returns the error at the point (x, y). The nodes
// of a side are v((j + 1/2)/m), where v(s) = s^p/(s^p + (1-s)^p). For p = 1
// they have equal distances, and for p > 1 they are close together near the
// corners.
func SquareError(f func(x, y float64) float64, p float64, m int, x, y float64) float64 {
	var q layers.Nodes
	for side := range 4 {
		sn, cs := math.Sincos(math.Pi / 2 * float64(side))
		for j := range m {
			s := (float64(j) + 0.5) / float64(m)
			l, r := math.Pow(s, p), math.Pow(1-s, p)
			v := l / (l + r)
			dv := p * math.Pow(s*(1-s), p-1) / ((l + r) * (l + r))
			e := 2*v - 1
			q.X, q.Y = append(q.X, cs-e*sn), append(q.Y, sn+e*cs)
			q.NX, q.NY = append(q.NX, cs), append(q.NY, sn)
			q.Kappa = append(q.Kappa, 0)
			q.W = append(q.W, 2*dv/float64(m))
		}
	}
	b := make([]float64, 4*m)
	for i := range b {
		b[i] = f(q.X[i], q.Y[i])
	}
	return math.Abs(q.Double(q.Dirichlet(b), x, y) - f(x, y))
}
