package lipschitz

import (
	"math"
	"math/rand"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.9g, want %.9g", name, got, want)
	}
}

func g(x, y float64) float64 {
	if x == 0 && y == 0 {
		return 0
	}
	return x * x * y / (x*x + y*y)
}

func TestSlopes(t *testing.T) {
	near(t, "g(1,1)", g(1, 1), 0.5, 1e-15)
	worst := 0.0
	for i := range 100000 {
		s := math.Pi * float64(i) / 100000
		x, y := math.Cos(s), math.Sin(s)
		a, b := 2*x*y*y*y, x*x*(x*x-y*y)
		if math.Abs(a) > 1 || math.Abs(b) > 1 {
			t.Fatal("a partial derivative is larger than 1")
		}
		u := y * y
		near(t, "formula", a*a+b*b, 1-6*u+13*u*u-8*u*u*u, 1e-12)
		worst = math.Max(worst, a*a+b*b)
	}
	near(t, "best constant", worst, 1, 1e-12)
}

func points(r *rand.Rand, n int) ([][]float64, []float64) {
	a, f := make([][]float64, n), make([]float64, n)
	for i := range a {
		a[i] = []float64{r.Float64(), r.Float64()}
		f[i] = r.Float64()
	}
	return a, f
}

func TestThreePoints(t *testing.T) {
	a, f := [][]float64{{0}, {1}, {3}}, []float64{0, 1, 0}
	near(t, "Lip", Constant(a, f), 1, 0)
	for _, c := range [][3]float64{{0.5, 0.5, 0.5}, {1.5, 1.5, 0.5}, {2, 1, 0}, {2.5, 0.5, -0.5}, {4, 1, -1}} {
		hi, lo := Extend(a, f, 1, []float64{c[0]})
		near(t, "F+", hi, c[1], 1e-15)
		near(t, "F-", lo, c[2], 1e-15)
	}
}

func TestExtend(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	for range 20 {
		a, f := points(r, 20)
		l := Constant(a, f)
		z, _ := points(r, 40)
		v := make([]float64, len(z))
		hi, lo := make([]float64, len(z)), make([]float64, len(z))
		for i := range a { // the extensions agree with the data
			h, w := Extend(a, f, l, a[i])
			near(t, "F+", h, f[i], 1e-9)
			near(t, "F-", w, f[i], 1e-9)
		}
		// Any extension: take random values between the bounds, one by one.
		b, e := append([][]float64{}, a...), append([]float64{}, f...)
		for i := range z {
			hi[i], lo[i] = Extend(a, f, l, z[i])
			h, w := Extend(b, e, l, z[i])
			v[i] = w + r.Float64()*(h-w)
			if v[i] > hi[i]+1e-9 || v[i] < lo[i]-1e-9 {
				t.Error("an extension leaves the bounds")
			}
			b, e = append(b, z[i]), append(e, v[i])
		}
		for _, w := range [][]float64{hi, lo, v} { // they keep the constant
			if c := Constant(append(append([][]float64{}, a...), z...), append(append([]float64{}, f...), w...)); c > l*(1+1e-6) {
				t.Errorf("constant %g > %g", c, l)
			}
		}
	}
}

func TestCoordinates(t *testing.T) {
	a := [][]float64{{0, 0}, {1, 0}, {0, 1}}
	f := func(x []float64) []float64 {
		u, _ := Extend(a, []float64{0, 1, 0}, 1, x)
		v, _ := Extend(a, []float64{0, 0, 1}, 1, x)
		return []float64{u, v}
	}
	x := [][]float64{{0, 0}, {0.3, 0.1}, {0.15, 0.05}, {-0.2, 0.3}}
	y := make([][]float64, len(x))
	for i := range x {
		y[i] = f(x[i])
		near(t, "coordinate", y[i][0], math.Hypot(x[i][0], x[i][1]), 1e-15)
	}
	near(t, "constant", VectorConstant(x, y), math.Sqrt2, 1e-12)
}

func triangle() (x, y [][]float64) {
	for i := range 3 {
		s := 2 * math.Pi * float64(i) / 3
		x = append(x, []float64{math.Cos(s), math.Sin(s)})
	}
	return x, [][]float64{{0, 0}, {1.5, 0}, {0, 0.8}}
}

func TestTriangle(t *testing.T) {
	x, y := triangle()
	near(t, "side", Dist(x[0], x[1]), 1.732, 1e-4)
	near(t, "side", Dist(y[1], y[2]), 1.7, 1e-12)
	near(t, "Lip", VectorConstant(x, y), 0.981, 6e-4)
	p, l := BallStep(y, []float64{1, 1, 1})
	near(t, "lambda", l, 0.85, 1e-9)
	near(t, "p", Dist(p, []float64{0.75, 0.4}), 0, 1e-6)
}

func TestMaxNorm(t *testing.T) {
	h := math.Sqrt(3)
	_, l := BallStep([][]float64{{0, 0}, {2, 0}, {1, h}}, []float64{1, 1, 1})
	near(t, "lambda", l, 2/h, 1e-9)
	near(t, "2/sqrt 3", 2/h, 1.1547, 1e-5)
}

func TestKirszbraun(t *testing.T) {
	r := rand.New(rand.NewSource(2))
	for range 4 {
		x, _ := points(r, 6)
		y, _ := points(r, 6)
		z, _ := points(r, 12)
		l := VectorConstant(x, y)
		w := Kirszbraun(x, y, z, l)
		if c := VectorConstant(append(x, z...), append(y, w...)); c > l*(1+1e-5) {
			t.Errorf("constant %.9g > %.9g", c, l)
		}
	}
}

func TestCantor(t *testing.T) {
	x, y := []float64{0}, []float64{0}
	p, q := 1.0, 1.0
	for range 9 {
		p, q = p/3, q/9
		for i := range len(x) {
			x, y = append(x, x[i]+2*p), append(y, y[i]+2*q)
		}
	}
	worst := 0.0
	for i := range x {
		for j := range i {
			worst = math.Max(worst, math.Abs(y[i]-y[j])/((x[i]-x[j])*(x[i]-x[j])))
		}
	}
	if worst > 2.25 {
		t.Errorf("quotient %g > 9/4", worst)
	}
	// The ends of the gap (1/3, 2/3) have the values 1/36 and 2/9.
	near(t, "gap", (2.0/9-1.0/36)*9, 1.75, 1e-12)
}

func TestCells(t *testing.T) {
	near(t, "16 cells", CellFactor(4, 41), 1.092, 5e-4)
	near(t, "4 cells", CellFactor(2, 41), 1.190, 5e-4)
}

func TestSquares(t *testing.T) {
	if n := CountSquares(); n != 36 {
		t.Errorf("%d squares, want 36", n)
	}
}

// TestRandom has the numbers of the table in the solution of the exercise.
func TestRandom(t *testing.T) {
	rows := []struct {
		n              int
		lip, gap, fail float64
	}{
		{10, 0.840, 0.732, 0.285},
		{40, 1.000, 0.429, 0.213},
		{160, 1.000, 0.192, 0.095},
		{640, 1.000, 0.120, 0.060},
	}
	for _, w := range rows {
		r := rand.New(rand.NewSource(7))
		a := make([][]float64, w.n)
		f := make([]float64, w.n)
		for i := range a {
			a[i] = []float64{r.Float64(), r.Float64()}
			f[i] = Target(a[i])
		}
		gap, fail := 0.0, 0.0
		for i := range 101 {
			for j := range 101 {
				x := []float64{float64(i) / 100, float64(j) / 100}
				hi, lo := Extend(a, f, 1, x)
				gap = math.Max(gap, hi-lo)
				fail = math.Max(fail, math.Abs((hi+lo)/2-Target(x)))
			}
		}
		near(t, "Lip", Constant(a, f), w.lip, 5e-4)
		near(t, "gap", gap, w.gap, 5e-4)
		near(t, "error", fail, w.fail, 5e-4)
		if fail > gap/2+1e-12 {
			t.Error("the error is larger than half of the gap")
		}
	}
}
