package monotone

import (
	"math"
	"math/rand/v2"
	"testing"
)

// The tests work in floating point. A matrix counts as positive semidefinite
// when its smallest eigenvalue is at least -tol, with tol = 1e-10 unless a
// test says otherwise.

const tol = 1e-10

var (
	root = Fn{
		F:  math.Sqrt,
		D:  func(x float64) float64 { return 0.5 / math.Sqrt(x) },
		D2: func(x float64) float64 { return -0.25 / (x * math.Sqrt(x)) },
	}
	logp = Fn{
		F:  math.Log1p,
		D:  func(x float64) float64 { return 1 / (1 + x) },
		D2: func(x float64) float64 { return -1 / ((1 + x) * (1 + x)) },
	}
	half = Fn{
		F:  func(x float64) float64 { return 2 * x / (1 + x) },
		D:  func(x float64) float64 { return 2 / ((1 + x) * (1 + x)) },
		D2: func(x float64) float64 { return -4 / ((1 + x) * (1 + x) * (1 + x)) },
	}
	cubic = Fn{
		F:  func(x float64) float64 { return x + x*x*x },
		D:  func(x float64) float64 { return 1 + 3*x*x },
		D2: func(x float64) float64 { return 6 * x },
	}
	power3 = Fn{
		F:  func(x float64) float64 { return x * x * x },
		D:  func(x float64) float64 { return 3 * x * x },
		D2: func(x float64) float64 { return 6 * x },
	}
)

func randSym(r *rand.Rand, n int) Matrix {
	a := New(n, n)
	for i := 0; i < n; i++ {
		for j := i; j < n; j++ {
			a[i][j] = 2*r.Float64() - 1
			a[j][i] = a[i][j]
		}
	}
	return a
}

func randPoints(r *rand.Rand, n int, lo, hi float64) []float64 {
	p := make([]float64, n)
	for i := range p {
		p[i] = lo + (hi-lo)*r.Float64()
	}
	return p
}

func TestEigSym(t *testing.T) {
	r := rand.New(rand.NewPCG(1, 2))
	for _, n := range []int{1, 2, 3, 5, 8} {
		for k := 0; k < 20; k++ {
			a := randSym(r, n)
			vals, v := EigSym(a)
			for i := 1; i < n; i++ {
				if vals[i] < vals[i-1] {
					t.Fatalf("eigenvalues not increasing: %v", vals)
				}
			}
			d := New(n, n)
			for i := range vals {
				d[i][i] = vals[i]
			}
			if e := MaxAbs(Minus(Mul(Mul(v, d), v.T()), a)); e > 1e-12 {
				t.Fatalf("V D V^T differs from A by %g", e)
			}
			if e := MaxAbs(Minus(Mul(v.T(), v), Identity(n))); e > 1e-12 {
				t.Fatalf("V is not orthogonal: %g", e)
			}
		}
	}
}

func TestFunc(t *testing.T) {
	// The matrix A = [[1, 1], [1, 1]] has A^2 = 2A, and e^A = I + (e^2 - 1)/2 A
	// as in the check of Section 8.1.
	a := FromRows([][]float64{{1, 1}, {1, 1}})
	if e := MaxAbs(Minus(Func(a, func(x float64) float64 { return x * x }), Scale(2, a))); e > 1e-12 {
		t.Fatalf("A^2 != 2A: %g", e)
	}
	want := Add(Identity(2), Scale((math.Exp(2)-1)/2, a))
	if e := MaxAbs(Minus(Func(a, math.Exp), want)); e > 1e-12 {
		t.Fatalf("e^A: %g", e)
	}
	// The square root of a positive definite matrix squares to the matrix.
	r := rand.New(rand.NewPCG(3, 4))
	for k := 0; k < 20; k++ {
		p, _ := RandomPair(r, 4, 0.1)
		s := Func(p, math.Sqrt)
		if e := MaxAbs(Minus(Mul(s, s), p)); e > 1e-11 {
			t.Fatalf("sqrt(P)^2 != P: %g", e)
		}
	}
}

func TestDivided(t *testing.T) {
	// For f(t) = t^3, f[x, y] = x^2 + xy + y^2 and f[x, u, y] = x + u + y, also
	// for repeated points.
	for _, p := range [][3]float64{{0.5, 2, 3}, {1, 1, 2}, {2, 1, 2}, {1.5, 1.5, 1.5}, {-1, 0.3, 0.7}} {
		x, u, y := p[0], p[1], p[2]
		if d := Divided(power3, x, y); math.Abs(d-(x*x+x*y+y*y)) > 1e-12 {
			t.Fatalf("f[%g, %g] = %g", x, y, d)
		}
		if d := Divided2(power3, x, u, y); math.Abs(d-(x+u+y)) > 1e-9 {
			t.Fatalf("f[%g, %g, %g] = %g", x, u, y, d)
		}
	}
}

// The Loewner matrices of sqrt t, log(1 + t) and 2t/(1 + t) at random points
// of (0, 5) are positive semidefinite, as Loewner's test requires for
// operator monotone functions.
func TestLoewnerMonotone(t *testing.T) {
	r := rand.New(rand.NewPCG(5, 6))
	for _, f := range []Fn{root, logp, half} {
		for _, n := range []int{2, 3, 4, 6} {
			for k := 0; k < 200; k++ {
				pts := randPoints(r, n, 0.01, 5)
				if m := MinEig(LoewnerMatrix(f, pts)); m < -tol {
					t.Fatalf("Loewner matrix at %v has the eigenvalue %g", pts, m)
				}
			}
		}
	}
}

// Example ex:mmon-loewner-examples: L_f(1, 2) = [[2, 3], [3, 4]] for
// f = t^2, with the determinant -1. Example ex:mmon-square-order-two: for the
// pair A + I <= B + I, (B + I)^2 - (A + I)^2 = [[5, 1], [1, 0]].
func TestSquare(t *testing.T) {
	sq := Fn{F: func(x float64) float64 { return x * x }, D: func(x float64) float64 { return 2 * x }}
	l := LoewnerMatrix(sq, []float64{1, 2})
	if MaxAbs(Minus(l, FromRows([][]float64{{2, 3}, {3, 4}}))) > 1e-12 || MinEig(l) >= 0 {
		t.Fatalf("L = %v", l)
	}
	a := FromRows([][]float64{{2, 1}, {1, 2}})
	b := FromRows([][]float64{{3, 1}, {1, 2}})
	d := Minus(Func(b, sq.F), Func(a, sq.F))
	if MaxAbs(Minus(d, FromRows([][]float64{{5, 1}, {1, 0}}))) > 1e-12 || Gap(sq.F, a, b) >= 0 {
		t.Fatalf("(B + I)^2 - (A + I)^2 = %v", d)
	}
}

// Example ex:mmon-loewner-examples, part 3: the Loewner matrices of tan at
// random points of (-pi/2, pi/2) are positive semidefinite.
func TestLoewnerTan(t *testing.T) {
	tan := Fn{F: math.Tan, D: func(x float64) float64 { c := math.Cos(x); return 1 / (c * c) }}
	r := rand.New(rand.NewPCG(15, 16))
	for k := 0; k < 500; k++ {
		pts := randPoints(r, 4, -1.5, 1.5)
		l := LoewnerMatrix(tan, pts)
		if m := MinEig(l); m < -1e-9*MaxAbs(l) {
			t.Fatalf("tan fails at %v: %g", pts, m)
		}
	}
}

// Exercise exr:mmon-gap: the determinant of L_f(x, y) for f = t + t^3 is
// (x - y)^2 (1 - x^2 - 4xy - y^2); f is monotone of order 2 on (-a, a) for
// a = 1/sqrt 6; and L_f(-h, 0, h) fails the test with v = (1, -2, 1).
func TestCubicGap(t *testing.T) {
	r := rand.New(rand.NewPCG(7, 8))
	for k := 0; k < 1000; k++ {
		x, y := 4*r.Float64()-2, 4*r.Float64()-2
		l := LoewnerMatrix(cubic, []float64{x, y})
		det := l[0][0]*l[1][1] - l[0][1]*l[1][0]
		want := (x - y) * (x - y) * (1 - x*x - 4*x*y - y*y)
		if math.Abs(det-want) > 1e-10*math.Max(1, math.Abs(want)) {
			t.Fatalf("det L(%g, %g) = %g, want %g", x, y, det, want)
		}
	}
	a := 1 / math.Sqrt(6)
	for k := 0; k < 2000; k++ {
		pts := randPoints(r, 2, -a, a)
		if m := MinEig(LoewnerMatrix(cubic, pts)); m < -tol {
			t.Fatalf("order 2 fails at %v: %g", pts, m)
		}
	}
	for _, h := range []float64{0.4, 0.1, 0.01} {
		l := LoewnerMatrix(cubic, []float64{-h, 0, h})
		v := Matrix{{1}, {-2}, {1}}
		lv := Mul(l, v)
		q := Mul(v.T(), lv)[0][0]
		if math.Abs(q) > 1e-12 || MaxAbs(lv) < 1e-6 {
			t.Fatalf("h = %g: v^T L v = %g, |Lv| = %g", h, q, MaxAbs(lv))
		}
		if m := MinEig(l); m >= 0 {
			t.Fatalf("h = %g: L passed the test", h)
		} else {
			t.Logf("h = %g: smallest eigenvalue of L_f(-h, 0, h) is %.3e", h, m)
		}
	}
}

// Kraus's test and example ex:mmon-kraus-examples: for the operator convex
// functions t^2, 1/t and -sqrt t the Kraus matrices are positive
// semidefinite; for t^3 the matrix at two points x != y has the determinant
// -(x - y)^2.
func TestKraus(t *testing.T) {
	sq := Fn{F: func(x float64) float64 { return x * x }, D: func(x float64) float64 { return 2 * x },
		D2: func(float64) float64 { return 2 }}
	negRoot := Fn{F: func(x float64) float64 { return -root.F(x) }, D: func(x float64) float64 { return -root.D(x) },
		D2: func(x float64) float64 { return -root.D2(x) }}
	inv := Fn{F: func(x float64) float64 { return 1 / x }, D: func(x float64) float64 { return -1 / (x * x) },
		D2: func(x float64) float64 { return 2 / (x * x * x) }}
	r := rand.New(rand.NewPCG(9, 10))
	for _, f := range []Fn{sq, inv, negRoot} {
		for k := 0; k < 300; k++ {
			pts := randPoints(r, 3, 0.05, 4)
			u := 0.05 + 3.95*r.Float64()
			if m := MinEig(KrausMatrix(f, pts, u)); m < -1e-8 {
				t.Fatalf("Kraus matrix at %v, %g: %g", pts, u, m)
			}
		}
	}
	for k := 0; k < 100; k++ {
		x, y, u := 0.1+3*r.Float64(), 0.1+3*r.Float64(), 0.1+3*r.Float64()
		m := KrausMatrix(power3, []float64{x, y}, u)
		det := m[0][0]*m[1][1] - m[0][1]*m[1][0]
		if math.Abs(det+(x-y)*(x-y)) > 1e-9 {
			t.Fatalf("t^3 at %g, %g, %g: det = %g", x, y, u, det)
		}
	}
}

// The pair A = [[1, 1], [1, 1]] <= B = [[2, 1], [1, 1]] breaks t^2, t^{3/2}
// and e^t - 1; a random search finds more pairs for t^{3/2} of size 2, but
// none for sqrt t.
func TestPairs(t *testing.T) {
	a := FromRows([][]float64{{1, 1}, {1, 1}})
	b := FromRows([][]float64{{2, 1}, {1, 1}})
	if MinEig(Minus(b, a)) < -tol {
		t.Fatal("A <= B fails")
	}
	clip := func(f func(float64) float64) func(float64) float64 {
		return func(x float64) float64 { return f(math.Max(x, 0)) }
	}
	for name, f := range map[string]func(float64) float64{
		"t^2":     func(x float64) float64 { return x * x },
		"t^{3/2}": func(x float64) float64 { return math.Pow(x, 1.5) },
		"e^t - 1": func(x float64) float64 { return math.Expm1(x) },
	} {
		if g := Gap(clip(f), a, b); g >= -1e-3 {
			t.Fatalf("%s: the pair gives %g", name, g)
		}
	}
	r := rand.New(rand.NewPCG(11, 12))
	pa, pb, g := SearchPair(func(x float64) float64 { return math.Pow(x, 1.5) }, r, 2, 5000)
	if g >= 0 || MinEig(pa) <= 0 || MinEig(Minus(pb, pa)) < -tol {
		t.Fatalf("no pair for t^{3/2}: %g", g)
	}
	t.Logf("t^{3/2}: A = %v, B = %v, smallest eigenvalue of B^{3/2} - A^{3/2} = %.4f", pa, pb, g)
	for _, n := range []int{2, 3} {
		if _, _, g := SearchPair(math.Sqrt, r, n, 3000); g < -tol {
			t.Fatalf("sqrt failed on a pair of size %d: %g", n, g)
		}
	}
}

func TestExtreme(t *testing.T) {
	for _, lam := range []float64{0, 0.125, 0.25, 0.5, 0.75, 1} {
		if math.Abs(G(lam, 1)-1) > 1e-15 {
			t.Fatalf("g_%g(1) = %g", lam, G(lam, 1))
		}
	}
	for _, x := range []float64{0.1, 0.5, 2, 4, 9} {
		if got := SqrtIntegral(x, 20000); math.Abs(got-math.Sqrt(x)) > 1e-8 {
			t.Fatalf("integral at %g = %g", x, got)
		}
	}
}

// Example ex:mmon-cubic-fails: the moments 1, 0, a^2, 0, 0 give a matrix
// with the determinant -a^6.
func TestHankelCubic(t *testing.T) {
	for _, a := range []float64{0.1, 0.4, 1} {
		h, err := Hankel([]float64{1, 0, a * a, 0, 0}, 3)
		if err != nil {
			t.Fatal(err)
		}
		det := h[0][0]*(h[1][1]*h[2][2]-h[1][2]*h[2][1]) - h[0][1]*(h[1][0]*h[2][2]-h[1][2]*h[2][0]) +
			h[0][2]*(h[1][0]*h[2][1]-h[1][1]*h[2][0])
		if math.Abs(det+math.Pow(a, 6)) > 1e-14 || MinEig(h) >= 0 {
			t.Fatalf("a = %g: det = %g", a, det)
		}
	}
	if _, err := Hankel([]float64{1, 0}, 2); err == nil {
		t.Fatal("too few moments accepted")
	}
}

// The means of Section 8.9: f = (1 + t)/2 gives (A + B)/2, f = 2t/(1 + t)
// gives 2(A^{-1} + B^{-1})^{-1}, f = sqrt t gives the geometric mean G with
// G A^{-1} G = B, and the means keep the order in B.
func TestMeans(t *testing.T) {
	r := rand.New(rand.NewPCG(13, 14))
	for k := 0; k < 50; k++ {
		a, _ := RandomPair(r, 3, 0.2)
		b, c := RandomPair(r, 3, 0.2)
		m, err := Mean(func(x float64) float64 { return (1 + x) / 2 }, a, b)
		if err != nil {
			t.Fatal(err)
		}
		if e := MaxAbs(Minus(m, Scale(0.5, Add(a, b)))); e > 1e-9 {
			t.Fatalf("arithmetic mean: %g", e)
		}
		m, _ = Mean(half.F, a, b)
		want := Scale(2, Inverse(Add(Inverse(a), Inverse(b))))
		if e := MaxAbs(Minus(m, want)) / MaxAbs(want); e > 1e-8 {
			t.Fatalf("harmonic mean: %g", e)
		}
		g, _ := Mean(math.Sqrt, a, b)
		if e := MaxAbs(Minus(Mul(Mul(g, Inverse(a)), g), b)) / MaxAbs(b); e > 1e-8 {
			t.Fatalf("geometric mean: %g", e)
		}
		for _, f := range []func(float64) float64{math.Sqrt, half.F, math.Log1p} {
			s := func(x float64) float64 { return f(x) / f(1) }
			m1, _ := Mean(s, a, b)
			m2, _ := Mean(s, a, c)
			if e := MinEig(Minus(m2, m1)); e < -1e-8 {
				t.Fatalf("the mean does not keep the order: %g", e)
			}
		}
	}
	if _, err := Mean(math.Sqrt, FromRows([][]float64{{1, 0}, {0, 0}}), Identity(2)); err == nil {
		t.Fatal("a singular matrix accepted")
	}
}
