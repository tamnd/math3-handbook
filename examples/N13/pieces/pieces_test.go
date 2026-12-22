package pieces

import (
	"math"
	"math/rand"
	"testing"
)

// want fails unless x and w differ by at most tol.
func want(t *testing.T, name string, x, w, tol float64) {
	t.Helper()
	if !(math.Abs(x-w) <= tol) {
		t.Errorf("%s = %.12g, want %.12g", name, x, w)
	}
}

// The ratios of ex:hlp-opening for N = 16.
func TestOpening(t *testing.T) {
	f, g := []int{}, []int{}
	for j := 1; j <= 16; j++ {
		f, g = append(f, 1<<j), append(g, j)
	}
	want(t, "powers of 2", float64(Quadruples(f))/256, 1.9375, 0)
	want(t, "1 to 16", float64(Quadruples(g))/256, 10.6875, 0)
	want(t, "1, 2, 4", float64(Quadruples([]int{1, 2, 4})), 15, 0)
}

// ex:hlp-fourth-moment: all 2^12 signs for integers, and two other lists.
func TestFourthMoment(t *testing.T) {
	a, b, eq, inv := []int64{}, []float64{}, []float64{}, []float64{}
	h := 0.0
	for j := 1; j <= 12; j++ {
		a, b = append(a, int64(j)), append(b, float64(j))
		eq, inv = append(eq, 1/math.Sqrt(12)), append(inv, 1/float64(j))
		h += 1 / float64(j*j)
	}
	if s := SignSums(a); s != 1146080<<12 {
		t.Errorf("sum over all signs = %d", s)
	}
	want(t, "formula", FourthMoment(b), 1146080, 0)
	want(t, "equal", FourthMoment(eq), 2.8333, 5e-5)
	want(t, "1/j", FourthMoment(inv)/(h*h), 2.1163, 5e-5)
	r := rand.New(rand.NewSource(1))
	for i := 0; i < 20; i++ {
		x, y := make([]int64, 12), make([]float64, 12)
		for j := range x {
			x[j] = int64(r.Intn(41) - 20)
			y[j] = float64(x[j])
		}
		want(t, "random integers", float64(SignSums(x))/4096, FourthMoment(y), 0)
	}
}

// The mean and the pieces add up to the function, to 1e-12.
func TestSum(t *testing.T) {
	r := rand.New(rand.NewSource(2))
	for _, m := range []int{1, 2, 5, 10, 14} {
		f := make([]float64, 1<<m)
		for i := range f {
			f[i] = r.NormFloat64()
		}
		mean, p := Pieces(f)
		if len(p) != m {
			t.Fatalf("%d pieces, want %d", len(p), m)
		}
		for i := range f {
			s := mean
			for _, q := range p {
				s += q[i]
			}
			want(t, "sum of the pieces", s, f[i], 1e-12)
		}
	}
}

// The pieces of a trigonometric polynomial with the frequencies 1, 3 and 8
// (exr:hlp-three-frequencies).
func TestThreeFrequencies(t *testing.T) {
	c := func(k, x float64) float64 { return math.Cos(2 * math.Pi * k * x) }
	const n = 64
	_, p := Pieces(Sample(func(x float64) float64 { return c(1, x) + c(3, x) + c(8, x) }, n))
	for i := 0; i < n; i++ {
		x := float64(i) / n
		for j, w := range []float64{c(1, x), c(3, x) / 2, c(3, x) / 2, c(8, x), 0, 0} {
			want(t, "piece", p[j][i], w, 1e-13)
		}
	}
}

// sups returns the sup of each piece of f on a grid of 2^16 points.
func sups(f func(float64) float64) []float64 {
	_, p := Pieces(Sample(f, 1<<16))
	y := make([]float64, len(p))
	for j, q := range p {
		y[j] = Sup(q)
	}
	return y
}

// The tables of ex:hlp-exponents and exr:hlp-compute: the fits for 3 <= j <= 10.
func TestExponents(t *testing.T) {
	for _, c := range []struct {
		name   string
		f      func(float64) float64
		gamma  float64
		fit, e float64
		tol    float64
	}{
		{"cusp", Root(0.5), 0.5, 0.4984, 0.0006, 0.02},
		{"corner", Root(1), 1, 1.0005, 0.0003, 0.02},
		{"jump", Jump, 0, -0.0001, 0.0002, 0.02},
		{"Weierstrass", Weierstrass(0.5), 0.5, 0.5, 0, 1e-12},
		{"root 3/4", Root(0.75), 0.75, 0.7499, 0.0003, 0.02},
		{"root 3/2", Root(1.5), 1.5, 1.5014, 0.0006, 0.02},
		{"Weierstrass 1/4", Weierstrass(0.25), 0.25, 0.25, 0, 1e-12},
	} {
		y := sups(c.f)
		g, e := Exponent(y, 3, 10)
		t.Logf("%s: %.6f +- %.6f, sups %.4e", c.name, g, e, y)
		want(t, c.name, g, c.gamma, c.tol)
		want(t, c.name+" rounded", g, c.fit, 5.1e-5)
		want(t, c.name+" error", e, c.e, 5.1e-5)
	}
	g, _ := Exponent(sups(Root(0.5)), 3, 14)
	want(t, "cusp, long range", g, 0.4537, 5.1e-5)
}

// The pieces of a jump and of a cusp (ex:hlp-sign, ex:hlp-root), and the
// limits for the functions of period 1.
func TestShapes(t *testing.T) {
	g, f := 0.0, 0.0
	for i := 0; i <= 2000; i++ {
		x := float64(i) / 1000
		g = math.Max(g, math.Abs(SignPiece(x)))
		f = math.Max(f, math.Abs(CuspPiece(x)))
	}
	t.Logf("sup G = %.6f, sup F = %.6f", g, f)
	want(t, "sup of G", g, 0.4149, 5e-5)
	want(t, "sup of F", f, 0.1081, 5e-5)
	want(t, "F(0)", math.Abs(CuspPiece(0)), f, 0)
	want(t, "jump", sups(Jump)[8], g, 2e-3)
	want(t, "cusp", sups(Root(0.5))[8]*16/math.Sqrt(math.Pi), f, 1e-3)
}

// ex:hlp-many-intervals and the lower bound of exr:hlp-fs-one.
func TestManyIntervals(t *testing.T) {
	sum := func(k int) float64 {
		s := 1.0
		for m := 1; m <= k; m++ {
			s += 2 / float64(2*m+1)
		}
		return s
	}
	want(t, "N = 9", ManyIntervals(9, 0.5), sum(4), 1e-12)
	want(t, "N = 99", ManyIntervals(99, 0.5), sum(49), 1e-9)
	want(t, "N = 9", sum(4), 2.5746, 5e-5)
	want(t, "N = 99", sum(49), 4.8755, 5e-5)
	r := rand.New(rand.NewSource(3))
	for _, n := range []int{1, 2, 3, 10, 101, 1000} {
		for i := 0; i < 50; i++ {
			if x := r.Float64(); ManyIntervals(n, x) < math.Log(float64(n))/2 {
				t.Errorf("n = %d, x = %g: below the bound", n, x)
			}
		}
	}
}
