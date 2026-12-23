package chaining

import (
	"math"
	"math/rand/v2"
	"testing"
)

func seeded(s uint64) *rand.Rand { return rand.New(rand.NewPCG(s, 2026)) }

func TestNumbers(t *testing.T) {
	for _, n := range []int{2, 10, 1000, 1000000} {
		t.Log("gap", n, GapIntegral(n), GapMean(n))
	}
	t.Log("line", LineIntegral())
	for _, n := range []int{10, 100, 1000, 10000} {
		t.Log("walk", n, GridWalkMean(n), math.Sqrt(2/math.Pi)-GridWalkMean(n), 0.5826/math.Sqrt(float64(n)))
	}
	for _, m := range []int{1, 2, 3, 4, 5, 6, 8, 10, 12} {
		t.Log("paths", m, PathCount(m))
	}
	rng := seeded(1)
	for _, n := range []int{10, 100, 1000, 10000} {
		s := 0.0
		for range 400 {
			xs := make([]float64, n)
			for i := range xs {
				xs[i] = rng.Float64()
			}
			s += LipschitzError(xs)
		}
		t.Log("lip", n, s/400*math.Sqrt(float64(n)), math.Sqrt(2/math.Pi)*math.Pi/8)
	}
	const n = 10000
	xs := make([]float64, n)
	for i := range xs {
		xs[i] = rng.Float64()
	}
	worst, sq := 0.0, 0.0
	for range 1000 {
		z := NewZigzag(rng, 100)
		s := 0.0
		for _, x := range xs {
			s += z.At(x)
		}
		e := math.Abs(s/n - z.Mean())
		worst = max(worst, e)
		sq += e * e
	}
	t.Log("1000 zigzags", worst, math.Sqrt(sq/1000), LipschitzError(xs), math.Sqrt(math.Log(2000)/(2*n)))
	// integrals
	f := func(g func(float64) float64, a, b float64) float64 {
		const k = 2000000
		s := 0.0
		for i := range k {
			// substitution x = a + (b-a) u^2
			u := (float64(i) + 0.5) / k
			s += g(a+(b-a)*u*u) * 2 * u * (b - a) / k
		}
		return s
	}
	t.Log("ball", f(func(e float64) float64 { return math.Sqrt(math.Log(1 + 2/e)) }, 0, 1))
	t.Log("vc", f(func(e float64) float64 { return math.Sqrt(math.Log(2 / e)) }, 0, 0.5))
	s := math.Sqrt(1 / (2 * math.Pi))
	for k := 1; k < 200; k++ {
		s += math.Sqrt(math.Pow(2, 1-float64(k)) * math.Log(math.Pow(2, float64(k-1))+1))
	}
	t.Log("dyadic", s)
	s = 0
	for k := 1; k < 200; k++ {
		s += math.Sqrt(float64(k)) * math.Pow(2, -float64(k))
	}
	t.Log("sqrt k 2^-k", s)
	for _, dim := range []int{2, 5, 20} {
		pts := make([][]float64, 200)
		for i := range pts {
			pts[i] = make([]float64, dim)
			for j := range pts[i] {
				pts[i][j] = rng.NormFloat64()
			}
		}
		_, r := Nets(pts)
		m, e := SupMean(rng, pts, 4000)
		t.Log("nets", dim, EntropySum(r), m, e, 4*math.Sqrt2*EntropySum(r))
	}
}
