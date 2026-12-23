package decompositions

import (
	"maps"
	"math"
	"math/rand/v2"
	"slices"
	"testing"
)

func near(t *testing.T, name string, got, want, eps float64) {
	t.Helper()
	if !(math.Abs(got-want) <= eps) {
		t.Errorf("%s = %v, want %v", name, got, want)
	}
}

func same(t *testing.T, name string, got, want Matrix, eps float64) {
	t.Helper()
	for i := range want {
		for j := range want[i] {
			near(t, name, got[i][j], want[i][j], eps)
		}
	}
}

// Section 11.1: the matrix ((2, 1), (1, 1)).
func TestFirstExample(t *testing.T) {
	g := Matrix{{2, 1}, {1, 1}}
	k, a, n := Iwasawa(g)
	same(t, "k", k, Matrix{{0.8944, -0.4472}, {0.4472, 0.8944}}, 5e-5)
	near(t, "a1", a[0], 2.2361, 5e-5)
	near(t, "a2", a[1], 0.4472, 5e-5)
	same(t, "n", n, Matrix{{1, 0.6}, {0, 1}}, 1e-14)
	k1, d, k2 := KAK(g)
	near(t, "d1", d[0], 2.6180, 5e-5)
	near(t, "d2", d[1], 0.3820, 5e-5)
	near(t, "log d1", math.Log(d[0]), 0.9624, 5e-5)
	near(t, "2 log phi", 2*math.Log(math.Phi), math.Log(d[0]), 1e-14)
	same(t, "k1 k2", Mul(k1, k2), Identity(2), 1e-14)
	r, p := Polar(g)
	same(t, "polar k", r, Identity(2), 1e-14)
	same(t, "polar p", p, g, 1e-14)
	z := (2i + 1) / (1i + 1)
	near(t, "Re g(i)", real(z), 1.5, 1e-15)
	near(t, "Im g(i)", imag(z), 0.5, 1e-15)
	near(t, "distance", math.Acosh(3.5), 1.9248, 5e-5)
	near(t, "4 log phi", 4*math.Log(math.Phi), math.Acosh(3.5), 1e-14)
	// The order nak: the entries of a are sqrt(y) and 1/sqrt(y) for g(i) = x + iy.
	near(t, "sqrt y", math.Sqrt(imag(z)), 0.7071, 5e-5)
	near(t, "1/sqrt y", 1/math.Sqrt(imag(z)), 1.4142, 5e-5)
}

// The three factorizations of ((1, 1), (0, 1)).
func TestShear(t *testing.T) {
	g := Matrix{{1, 1}, {0, 1}}
	k1, a, k2 := KAK(g)
	near(t, "a1", a[0], math.Phi, 1e-14)
	near(t, "1.6180", a[0], 1.6180, 5e-5)
	same(t, "k1", k1, Matrix{{0.8507, -0.5257}, {0.5257, 0.8507}}, 5e-5)
	same(t, "k2", k2, Matrix{{0.5257, 0.8507}, {-0.8507, 0.5257}}, 5e-5)
	k, p := Polar(g)
	s := math.Sqrt(5)
	same(t, "p", p, Matrix{{2 / s, 1 / s}, {1 / s, 3 / s}}, 1e-14)
	same(t, "k", k, Matrix{{2 / s, 1 / s}, {-1 / s, 2 / s}}, 1e-14)
	near(t, "angle", math.Atan2(k[1][0], k[0][0])*180/math.Pi, -26.57, 5e-3)
}

func random(r *rand.Rand, n int) Matrix {
	for {
		g := New(n, n)
		for i := range g {
			for j := range g[i] {
				g[i][j] = r.NormFloat64()
			}
		}
		d := Det(g)
		if d < 0 {
			g[0], g[1], d = g[1], g[0], -d
		}
		if d < 1e-2 {
			continue
		}
		f := math.Pow(d, -1/float64(n))
		for i := range g {
			for j := range g[i] {
				g[i][j] *= f
			}
		}
		return g
	}
}

func TestRandomSL4(t *testing.T) {
	r := rand.New(rand.NewPCG(11, 1))
	for range 1000 {
		g := random(r, 4)
		k, a, n := Iwasawa(g)
		same(t, "kan", Mul(k, Diag(a), n), g, 1e-10)
		same(t, "k^T k", Mul(Transpose(k), k), Identity(4), 1e-10)
		near(t, "det k", Det(k), 1, 1e-10)
		k1, d, k2 := KAK(g)
		same(t, "k1 a k2", Mul(k1, Diag(d), k2), g, 1e-10)
		same(t, "k1^T k1", Mul(Transpose(k1), k1), Identity(4), 1e-10)
		same(t, "k2^T k2", Mul(Transpose(k2), k2), Identity(4), 1e-10)
		near(t, "det k2", Det(k2), 1, 1e-10)
		if !(d[0] >= d[1] && d[1] >= d[2] && d[2] >= d[3] && d[3] > 0) {
			t.Fatalf("middle factor %v", d)
		}
		q, p := Polar(g)
		same(t, "kp", Mul(q, p), g, 1e-10)
		same(t, "p^T", Transpose(p), p, 1e-10)
	}
}

func TestPermutation(t *testing.T) {
	for _, c := range []struct {
		g [][]int64
		w []int
	}{
		{[][]int64{{1, 0, 1}, {2, 2, 1}, {1, 1, 1}}, []int{2, 0, 1}},
		{[][]int64{{1, 2, 0}, {1, 2, -1}, {0, 1, 1}}, []int{1, 2, 0}},
		{[][]int64{{0, -1}, {1, 1}}, []int{1, 0}},
		{[][]int64{{1, 1}, {0, 1}}, []int{0, 1}},
	} {
		if w := Permutation(c.g); !slices.Equal(w, c.w) {
			t.Errorf("w = %v, want %v", w, c.w)
		}
	}
	// w does not change if g is multiplied by upper triangular matrices.
	r := rand.New(rand.NewPCG(11, 2))
	upper := func() [][]int64 {
		b := make([][]int64, 5)
		for i := range b {
			b[i] = make([]int64, 5)
			for j := i; j < 5; j++ {
				b[i][j] = r.Int64N(7) - 3
			}
			b[i][i] = 1 + r.Int64N(3)
		}
		return b
	}
	mul := func(a, b [][]int64) [][]int64 {
		c := make([][]int64, 5)
		for i := range c {
			c[i] = make([]int64, 5)
			for k, x := range a[i] {
				for j, y := range b[k] {
					c[i][j] += x * y
				}
			}
		}
		return c
	}
	for range 40 {
		w := r.Perm(5)
		p := make([][]int64, 5)
		for i := range p {
			p[i] = make([]int64, 5)
		}
		for j, i := range w {
			p[i][j] = 1
		}
		if v := Permutation(mul(mul(upper(), p), upper())); !slices.Equal(v, w) {
			t.Fatalf("w = %v, want %v", v, w)
		}
	}
}

func TestCells(t *testing.T) {
	dims := map[int]int{}
	for _, w := range [][]int{{0, 1, 2}, {1, 0, 2}, {0, 2, 1}, {1, 2, 0}, {2, 0, 1}, {2, 1, 0}} {
		dims[Inversions(w)]++
	}
	if !maps.Equal(dims, map[int]int{0: 1, 1: 2, 2: 2, 3: 1}) {
		t.Errorf("dimensions %v", dims)
	}
}

func TestRestrictedRoots(t *testing.T) {
	w := Weights(Boost(2, 1, []float64{1}), SU(2, 1))
	if !maps.Equal(w, map[float64]int{0: 2, 1: 2, -1: 2, 2: 1, -2: 1}) {
		t.Errorf("su(2, 1): %v", w)
	}
	w = Weights(Boost(2, 3, []float64{1, 4}), SU(2, 3))
	want := map[float64]int{0: 4}
	for x, m := range map[float64]int{1: 2, 4: 2, 3: 2, 5: 2, 2: 1, 8: 1} {
		want[x], want[-x] = m, m
	}
	if !maps.Equal(w, want) {
		t.Errorf("su(3, 2): %v", w)
	}
}

// Section 11.6: the volume of a ball, as the integral of 4 pi sinh(2t).
func TestBall(t *testing.T) {
	for i, want := range []float64{17.36, 165.30, 1261.13} {
		r, sum := float64(i+1), 0.0
		const m = 20000
		for j := range m {
			sum += 4 * math.Pi * math.Sinh(2*r*(float64(j)+0.5)/m) * r / m
		}
		near(t, "volume", 4*math.Pi*math.Sinh(r)*math.Sinh(r), want, 6e-3)
		near(t, "integral", sum, 4*math.Pi*math.Sinh(r)*math.Sinh(r), 1e-3)
	}
}

// The A-parts of ak for a fixed a in SL(3, R).
func TestConvexity(t *testing.T) {
	r := rand.New(rand.NewPCG(11, 3))
	x := []float64{1, 0.25, -1.25}
	a := Diag([]float64{math.Exp(x[0]), math.Exp(x[1]), math.Exp(x[2])})
	low, high := math.Inf(1), math.Inf(-1)
	for range 2000 {
		k, _, _ := Iwasawa(random(r, 3))
		_, d, _ := Iwasawa(Mul(a, k))
		y := []float64{math.Log(d[0]), math.Log(d[1]), math.Log(d[2])}
		near(t, "sum", y[0]+y[1]+y[2], 0, 1e-10)
		low, high = min(low, y[0]), max(high, y[0])
		slices.Sort(y)
		if y[2] > x[0]+1e-10 || y[1]+y[2] > x[0]+x[1]+1e-10 {
			t.Fatalf("%v is outside the hexagon", y)
		}
	}
	near(t, "low", low, -1.2013, 5e-5)
	near(t, "high", high, 0.9996, 5e-5)
}

// Section 11.9: a value of H at which roots coincide.
func TestCoincidingRoots(t *testing.T) {
	w := Weights(Boost(2, 3, []float64{1, 2}), SU(2, 3))
	want := map[float64]int{0: 4}
	for x, m := range map[float64]int{1: 4, 2: 3, 3: 2, 4: 1} {
		want[x], want[-x] = m, m
	}
	if !maps.Equal(w, want) {
		t.Errorf("su(3, 2): %v", w)
	}
}
