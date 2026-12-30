package rng

import "math"

// Ziggurat holds the layers of the ziggurat of f(x) = exp(-x^2/2) on
// [0, inf). X[0] = 0 < X[1] < ... < X[N-1] = R. Layer i >= 1 is the
// rectangle [0, X[i]] x [f(X[i]), f(X[i-1])]; layer 0 is the base
// [0, R] x [0, f(R)] with the tail {x > R, y <= f(x)}. All N layers have
// the area V.
type Ziggurat struct {
	N    int
	R, V float64
	X, F []float64
}

func gauss(x float64) float64 { return math.Exp(-x * x / 2) }

// gaussTail is the integral of exp(-x^2/2) over (r, inf).
func gaussTail(r float64) float64 {
	return math.Sqrt(math.Pi/2) * math.Erfc(r/math.Sqrt2)
}

// layers builds the right ends from r downwards. It returns the ends, the
// area v, and the gap f(0) - (v/x_1 + f(x_1)), which is zero for the true r.
// When the layers reach the top too early, the gap is reported as -1.
func layers(n int, r float64) ([]float64, float64, float64) {
	v := r*gauss(r) + gaussTail(r)
	x := make([]float64, n)
	x[n-1] = r
	for i := n - 1; i >= 2; i-- {
		y := v/x[i] + gauss(x[i])
		if y >= 1 {
			return nil, v, -1
		}
		x[i-1] = math.Sqrt(-2 * math.Log(y))
	}
	return x, v, 1 - (v/x[1] + gauss(x[1]))
}

// region table
// NewZiggurat finds r by bisection on the gap of the top layer, so that
// N - 1 rectangles and the base all have the area v.
func NewZiggurat(n int) *Ziggurat {
	lo, hi := 0.5, 10.0 // gap < 0 at lo, gap > 0 at hi
	for k := 0; k < 200; k++ {
		mid := (lo + hi) / 2
		if _, _, gap := layers(n, mid); gap < 0 {
			lo = mid
		} else {
			hi = mid
		}
	}
	x, v, _ := layers(n, hi)
	f := make([]float64, n)
	for i := range x {
		f[i] = gauss(x[i])
	}
	return &Ziggurat{N: n, R: hi, V: v, X: x, F: f}
}

// endregion

// Efficiency is the acceptance probability: the area under f over N v.
func (z *Ziggurat) Efficiency() float64 {
	return math.Sqrt(math.Pi/2) / (float64(z.N) * z.V)
}

// region sample
// HalfNormal samples the density proportional to exp(-x^2/2) on [0, inf).
func (z *Ziggurat) HalfNormal(s Source) float64 {
	for {
		i := int(Below(s, uint64(z.N)))
		if i == 0 { // the base: a rectangle and the tail, area v
			x := z.V * Uniform(s) / z.F[z.N-1]
			if x < z.R {
				return x
			}
			return z.R + NormalTail(s, z.R)
		}
		x := Uniform(s) * z.X[i]
		if x < z.X[i-1] { // under the curve for sure
			return x
		}
		y := z.F[i] + Uniform(s)*(z.F[i-1]-z.F[i])
		if y < gauss(x) {
			return x
		}
	}
}

// endregion

// Normal samples the standard normal law: a half-normal with a random sign.
func (z *Ziggurat) Normal(s Source) float64 {
	x := z.HalfNormal(s)
	if s.Uint64()>>63 == 1 {
		return -x
	}
	return x
}

// NormalTail returns X - r for X with the density proportional to
// exp(-x^2/2) on (r, inf): the proposal r + E/r is accepted when
// 2 E' >= (E/r)^2, for independent exponentials E and E'.
func NormalTail(s Source, r float64) float64 {
	for {
		x := Exponential(s) / r
		if 2*Exponential(s) >= x*x {
			return x
		}
	}
}

// Zig128 is the ziggurat with 128 layers, the size that Marsaglia and Tsang
// (2000) use for the normal law.
var Zig128 = NewZiggurat(128)
