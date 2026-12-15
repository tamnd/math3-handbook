package modulus

import (
	"math"
	"math/rand"
	"testing"
)

// samples returns f at the points i/1024, i = 0, ..., 1024. These points and
// their differences are exact in floating point.
func samples(f func(float64) float64) ([]float64, []float64) {
	var xs, ys []float64
	for i := 0; i <= 1024; i++ {
		x := float64(i) / 1024
		xs = append(xs, x)
		ys = append(ys, f(x))
	}
	return xs, ys
}

// scales returns delta = 2^-k for k = 1, ..., 10.
func scales() []float64 {
	var ds []float64
	for k := 1; k <= 10; k++ {
		ds = append(ds, math.Ldexp(1, -k))
	}
	return ds
}

// For sqrt on [0, 1] the largest change over a step delta is at 0, so the
// modulus is sqrt(delta).
func TestSqrt(t *testing.T) {
	xs, ys := samples(math.Sqrt)
	for k := 1; k <= 1024; k *= 2 {
		d := float64(k) / 1024
		if w := Modulus(xs, ys, d); math.Abs(w-math.Sqrt(d)) > 1e-15 {
			t.Errorf("delta %v: got %v, want %v", d, w, math.Sqrt(d))
		}
	}
}

// For x^2 on [0, 1] the largest change over a step delta is at 1, so the
// modulus is 1 - (1 - delta)^2 = 2 delta - delta^2.
func TestSquare(t *testing.T) {
	xs, ys := samples(func(x float64) float64 { return x * x })
	for k := 1; k <= 1024; k += 37 {
		d := float64(k) / 1024
		if w := Modulus(xs, ys, d); math.Abs(w-(2*d-d*d)) > 1e-14 {
			t.Errorf("delta %v: got %v, want %v", d, w, 2*d-d*d)
		}
	}
}

// The fitted exponents of x^(1/4), x^(1/2) and x are 1/4, 1/2 and 1.
func TestExponent(t *testing.T) {
	for _, a := range []float64{0.25, 0.5, 1} {
		xs, ys := samples(func(x float64) float64 { return math.Pow(x, a) })
		ds := scales()
		if e := Exponent(ds, Profile(xs, ys, ds)); math.Abs(e-a) > 1e-12 {
			t.Errorf("x^%v: exponent %v", a, e)
		}
	}
}

// On a random walk with random steps in x, Modulus agrees with the check of
// all pairs.
func TestBrute(t *testing.T) {
	rng := rand.New(rand.NewSource(5))
	xs, ys := []float64{0}, []float64{0}
	for i := 1; i < 600; i++ {
		xs = append(xs, xs[i-1]+rng.Float64())
		ys = append(ys, ys[i-1]+rng.NormFloat64())
	}
	for _, d := range []float64{0, 0.3, 1, 2.5, 10, 80, 1000} {
		if w, b := Modulus(xs, ys, d), Brute(xs, ys, d); w != b {
			t.Errorf("delta %v: %v and %v", d, w, b)
		}
	}
}
