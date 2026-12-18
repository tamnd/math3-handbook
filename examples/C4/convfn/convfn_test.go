package convfn

import (
	"math"
	"math/rand"
	"testing"
)

func grid(a, b, h float64) []float64 {
	n := int(math.Round((b - a) / h))
	x := make([]float64, n+1)
	for i := range x {
		x[i] = a + float64(i)*h
	}
	return x
}

func sample(x []float64, f func(float64) float64) []float64 {
	y := make([]float64, len(x))
	for i, v := range x {
		y[i] = f(v)
	}
	return y
}

func logSumExp(x []float64) float64 {
	m := math.Inf(-1)
	for _, v := range x {
		m = math.Max(m, v)
	}
	s := 0.0
	for _, v := range x {
		s += math.Exp(v - m)
	}
	return m + math.Log(s)
}

func softmax(x []float64) []float64 {
	l := logSumExp(x)
	p := make([]float64, len(x))
	for i, v := range x {
		p[i] = math.Exp(v - l)
	}
	return p
}

func TestCheckConvexPasses(t *testing.T) {
	rng := rand.New(rand.NewSource(1))
	lo, hi := []float64{-3, -3, -3}, []float64{3, 3, 3}
	if w := CheckConvex(logSumExp, softmax, lo, hi, 100000, 1e-12, rng); w != nil {
		t.Fatalf("log-sum-exp reported nonconvex: %+v", w)
	}
	sqAbs := func(x []float64) float64 { return x[0]*x[0] + math.Abs(x[0]) }
	if w := CheckConvex(sqAbs, nil, []float64{-2}, []float64{2}, 100000, 1e-12, rng); w != nil {
		t.Fatalf("x^2 + |x| reported nonconvex: %+v", w)
	}
}

func TestCheckConvexFinds(t *testing.T) {
	rng := rand.New(rand.NewSource(1))
	well := func(x []float64) float64 { return (x[0]*x[0] - 1) * (x[0]*x[0] - 1) }
	w := CheckConvex(well, nil, []float64{-2}, []float64{2}, 1000, 1e-12, rng)
	if w == nil {
		t.Fatal("the double well (x^2-1)^2 passed the test")
	}
	// the largest gap of the chord test is at most f(0) - 0 = 1, reached for x = -1, y = 1, t = 1/2
	if w.Gap <= 0.5 || w.Gap > 1+1e-12 {
		t.Fatalf("gap %v", w.Gap)
	}
	t.Logf("double well: x=%.3f y=%.3f t=%.3f gap=%.4f", w.X[0], w.Y[0], w.T, w.Gap)
}

func TestConjugateHalfSquare(t *testing.T) {
	x := grid(-5, 5, 0.01)
	f := sample(x, func(v float64) float64 { return v * v / 2 })
	s := grid(-4, 4, 0.01)
	g := Conjugate(x, f, s)
	for j, sj := range s {
		if d := math.Abs(g[j] - sj*sj/2); d > 1e-12 {
			t.Fatalf("f*(%v) = %v, want %v", sj, g[j], sj*sj/2)
		}
	}
	// the biconjugate on the same grids gives f back
	s = grid(-5, 5, 0.01)
	g = Conjugate(x, f, s)
	ff := Conjugate(s, g, x)
	for i := range x {
		if d := math.Abs(ff[i] - f[i]); d > 1e-12 {
			t.Fatalf("f**(%v) = %v, want %v", x[i], ff[i], f[i])
		}
	}
}

func TestConjugateEnvelope(t *testing.T) {
	x := grid(-2, 2, 0.001)
	well := func(v float64) float64 { return (v*v - 1) * (v*v - 1) }
	f := sample(x, well)
	s := grid(-30, 30, 0.001)
	g := Conjugate(x, f, s)
	ff := Conjugate(s, g, x)
	worst := 0.0
	for i, v := range x {
		want := 0.0
		if math.Abs(v) >= 1 {
			want = f[i]
		}
		worst = math.Max(worst, math.Abs(ff[i]-want))
	}
	if worst > 1e-13 {
		t.Fatalf("f** differs from the convex envelope by %v", worst)
	}
	t.Logf("double well: max |f** - envelope| = %.2e", worst)
	// the hull of the samples has the vertices -2..-1 and 1..2 only
	if h := LowerHull(x, f); x[h[0]] != -2 || len(h) != 2002 {
		t.Fatalf("hull has %d vertices", len(h))
	}
}

func TestSmoothness(t *testing.T) {
	mu, L := Smoothness([][]float64{{1, 0}, {0, 10}}, 60)
	if math.Abs(mu-1) > 1e-12 || math.Abs(L-10) > 1e-12 {
		t.Fatalf("mu=%v L=%v", mu, L)
	}
	mu, L = Smoothness([][]float64{{2, -1, 0}, {-1, 2, -1}, {0, -1, 2}}, 200)
	if math.Abs(mu-(2-math.Sqrt2)) > 1e-12 || math.Abs(L-(2+math.Sqrt2)) > 1e-12 {
		t.Fatalf("mu=%v L=%v", mu, L)
	}
}
