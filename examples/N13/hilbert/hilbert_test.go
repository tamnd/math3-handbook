package hilbert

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

// The constants cot(pi/(2p)) of thm:hht-riesz, by the recursion
// c -> c + sqrt(c^2 + 1) from c = 1.
func TestConstants(t *testing.T) {
	c, p := 1.0, 2.0
	for _, w := range []float64{1, 2.4142, 5.0273, 10.1532} {
		want(t, "cot", 1/math.Tan(math.Pi/(2*p)), c, 1e-12)
		want(t, "rounded", c, w, 5e-5)
		c, p = c+math.Sqrt(c*c+1), 2*p
	}
}

// The transform of 1/(1 + x^2) is x/(1 + x^2) (ex:hht-fft).
func TestTransform(t *testing.T) {
	run := func(L float64, n int, near float64) (inside, edge float64) {
		f := make([]float64, n)
		for j := range f {
			x := -L/2 + float64(j)*L/float64(n)
			f[j] = 1 / (1 + x*x)
		}
		for j, v := range Transform(f) {
			x := -L/2 + float64(j)*L/float64(n)
			d := math.Abs(v - x/(1+x*x))
			edge = math.Max(edge, d)
			if math.Abs(x) <= near {
				inside = math.Max(inside, d)
			}
		}
		return
	}
	for _, c := range []struct {
		L            float64
		n            int
		inside, edge float64
	}{{100, 1 << 12, 3.3e-3, 2e-2}, {200, 1 << 13, 8.2e-4, 1e-2}, {400, 1 << 14, 2.1e-4, 5e-3}} {
		in, edge := run(c.L, c.n, 10)
		t.Logf("L = %g: error %.3g for |x| <= 10, %.3g in all; pi^2 x/(3 L^2) = %.3g, 2/L = %.3g",
			c.L, in, edge, math.Pi*math.Pi*10/(3*c.L*c.L), 2/c.L)
		want(t, "inside", in, c.inside, 0.05*c.inside)
		want(t, "edge", edge, c.edge, 0.05*c.edge)
	}
	want(t, "distance of the points", 100/4096.0, 0.0244, 5e-5)
	// ex:hht-constants: the norms in L^4 of f and Hf, by x = tan(t).
	a, b, n := 0.0, 0.0, 64
	for j := 0; j < n; j++ {
		s, c := math.Sincos(math.Pi * float64(j) / float64(n))
		a += math.Pow(c, 6) * math.Pi / float64(n)
		b += math.Pow(s, 4) * c * c * math.Pi / float64(n)
	}
	want(t, "integral of f^4", a, 5*math.Pi/16, 1e-12)
	want(t, "integral of (Hf)^4", b, math.Pi/16, 1e-12)
	want(t, "ratio in L^4", math.Pow(b/a, 0.25), 0.6687, 5e-5)
	in, _ := run(400, 1<<14, 10)
	want(t, "error at L = 400", in, 0.00020, 5e-6)
	want(t, "estimate at L = 400", math.Pi*math.Pi*10/(3*400*400), 0.00021, 5e-6)
}

// thm:hht-stein-weiss for one interval and for twenty random unions.
func TestLaw(t *testing.T) {
	want(t, "law 1/2", Law(1, 0.5), 0.86907, 5e-6)
	want(t, "law 1", Law(1, 1), 0.17318, 5e-6)
	r := rand.New(rand.NewSource(1))
	for k := 0; k < 20; k++ {
		e := RandomUnion(1+k%7, r)
		for _, a := range []float64{0.1, 0.5, 1, 2} {
			set := e.LevelSet(a)
			for j := 1; j < len(set); j++ {
				if set[j].A < set[j-1].B {
					t.Errorf("intervals of the level set meet")
				}
			}
			want(t, "measure", set.Length(), Law(e.Length(), a), 1e-9)
			// The part inside e, from the proof: 2|E|/(e^{pi a} + 1).
			in := 0.0
			for j, i := range set {
				if j%2 == 0 {
					in += i.B - e[j/2].A
				} else {
					in += e[j/2].B - i.A
				}
			}
			want(t, "inside", in, 2*e.Length()/(math.Exp(math.Pi*a)+1), 1e-9)
		}
	}
	// ex:hht-level-set
	e := Union{{0, 0.25}, {0.5, 0.75}, {2, 2.5}}
	want(t, "at 3/2 for two blocks", Union{{0, 1}, {2, 3}}.H(1.5), 0, 1e-15)
	set := e.LevelSet(0.5)
	t.Logf("level set of %v at 1/2: %.4f, measure %.8f", e, set, set.Length())
	want(t, "three intervals", set.Length(), 0.86907, 5e-6)
	for j, w := range (Union{{-0.1387, 0.0734}, {0.2306, 0.2709}, {0.4636, 0.5322}, {0.7028, 0.8167}, {1.9126, 2.0666}, {2.3945, 2.6749}}) {
		want(t, "left end", set[j].A, w.A, 5e-5)
		want(t, "right end", set[j].B, w.B, 5e-5)
	}
	two := Union{{0, 1}, {2, 3}}.LevelSet(0.5)
	t.Logf("two blocks at 1/2: %.4f", two)
	want(t, "two blocks", two.Length(), 1.73815, 5e-6)
	// exr:hht-two-intervals: the intervals of H 1_e > 1/2 are at the points 1 and 3.
	k := math.Exp(math.Pi / 2)
	u, v := math.Sqrt(k*k-k+1), math.Sqrt(k*k+k+1)
	for _, c := range [][3]float64{
		{two[1].B, (2*k - 1 - u) / (k - 1), 1.1086}, {two[3].B, (2*k - 1 + u) / (k - 1), 3.4163},
		{two[1].A, (2*k + 1 - v) / (k + 1), 0.9019}, {two[3].A, (2*k + 1 + v) / (k + 1), 2.7539}} {
		want(t, "root", c[0], c[1], 1e-12)
		want(t, "rounded root", c[1], c[2], 5e-5)
	}
	// chk:hht-stein-weiss
	want(t, "sinh", 2/math.Sinh(math.Log(2+math.Sqrt(5))), 1, 1e-15)
	want(t, "alpha", math.Log(2+math.Sqrt(5))/math.Pi, 0.4595, 5e-5)
}

// The norms of the sections of the matrix 1/(i - j).
func TestSections(t *testing.T) {
	last := 0.0
	for _, c := range []struct {
		n int
		w float64
	}{{2, 1}, {4, 1.803}, {10, 2.484}, {40, 2.939}} {
		v := Section(c.n)
		t.Logf("N = %d: %.6f", c.n, v)
		want(t, "section", v, c.w, 6e-4)
		if v <= last || v >= math.Pi {
			t.Errorf("section %d out of order", c.n)
		}
		last = v
	}
	// cor:hht-discrete-lp: the sum of |k(n) - 1/n| over n != 0 is 2(1 - gamma).
	g := func(x float64) float64 {
		if x == 0 {
			return 0
		}
		return x * math.Log(x)
	}
	s := 0.0
	for n := 1; n <= 20000; n++ {
		x := float64(n)
		d := g(x+1) - 2*g(x) + g(x-1) - 1/x
		if n <= 1000 && d <= 0 {
			t.Errorf("difference %d is %g", n, d)
		}
		if n <= 1000 {
			s += d
		} else {
			s += 1 / (6 * x * x * x)
		}
	}
	want(t, "2(1 - gamma)", 2*s, 2*(1-0.5772156649015329), 1e-6)
	want(t, "rounded", 2*(1-0.5772156649015329), 0.8456, 5e-5)
	want(t, "k(1)", g(2)-2*g(1)+g(0), 2*math.Log(2), 1e-15)
}

// exr:hht-compute.
func TestMaximal(t *testing.T) {
	r := rand.New(rand.NewSource(2))
	for _, c := range []struct {
		n    int
		mean float64
	}{{16, 1.17}, {64, 1.20}, {256, 1.22}} {
		n, mean := c.n, 0.0
		for k := 0; k < 10; k++ {
			a, b := Maximal(Signs(n, r), 4*n)
			want(t, "norm", b, 1, 1e-9)
			mean += a / 10
		}
		ones := make([]complex128, n)
		for k := range ones {
			ones[k] = complex(1/math.Sqrt(float64(n)), 0)
		}
		equal, _ := Maximal(ones, 4*n)
		t.Logf("n = %d: mean %.4f, equal coefficients %.4f, bound %.1f", n, mean, equal, math.Log2(float64(n))+1)
		want(t, "mean", mean, c.mean, 5e-3)
		want(t, "equal", equal, 1.085, 1e-3)
	}
}
