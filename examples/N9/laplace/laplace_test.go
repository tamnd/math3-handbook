package laplace

import (
	"math"
	"math/rand"
	"testing"
)

// power returns the real part of (a.x + i b.x)^k, a harmonic polynomial of
// degree k when a and b are orthogonal unit vectors.
func power(a, b Point, k int) func(Point) float64 {
	return func(x Point) float64 {
		p := a[0]*x[0] + a[1]*x[1] + a[2]*x[2]
		q := b[0]*x[0] + b[1]*x[1] + b[2]*x[2]
		re, im := 1.0, 0.0
		for range k {
			re, im = re*p-im*q, re*q+im*p
		}
		return re
	}
}

// frame returns two random orthogonal unit vectors.
func frame(rng *rand.Rand) (a, b Point) {
	random := func() (p Point) {
		for i := range p {
			p[i] = rng.NormFloat64()
		}
		return p
	}
	unit := func(p Point) Point {
		s := math.Sqrt(p[0]*p[0] + p[1]*p[1] + p[2]*p[2])
		return Point{p[0] / s, p[1] / s, p[2] / s}
	}
	a, b = unit(random()), random()
	d := a[0]*b[0] + a[1]*b[1] + a[2]*b[2]
	return a, unit(Point{b[0] - d*a[0], b[1] - d*a[1], b[2] - d*a[2]})
}

func TestMeanOfHarmonicPolynomials(t *testing.T) {
	rng := rand.New(rand.NewSource(3))
	for i := range 20 {
		a, b := frame(rng)
		u := power(a, b, i%8)
		c := Point{rng.Float64() - 0.5, rng.Float64() - 0.5, rng.Float64() - 0.5}
		if d := math.Abs(Mean(u, c, 0.8, 5) - u(c)); d > 1e-12 {
			t.Errorf("polynomial %d of degree %d: mean differs from the value by %g", i, i%8, d)
		}
	}
}

func TestMeanOfOtherFunctions(t *testing.T) {
	u := func(x Point) float64 { return x[0]*x[0] + 3*x[1] }
	if d := math.Abs(Mean(u, Point{}, 1, 2) - 1.0/3); d > 1e-14 {
		t.Errorf("mean of x^2 + 3y over the unit sphere is wrong by %g", d)
	}
	if d := math.Abs(Mean(u, Point{1, 2, 0}, 2, 2) - 25.0/3); d > 1e-13 {
		t.Errorf("second mean is wrong by %g", d)
	}
	// Newton: the mean of 1/|x - a| over |x| = r is 1/max(r, |a|).
	a := Point{0, 0.6, 0.8}
	v := func(x Point) float64 {
		return 1 / math.Hypot(math.Hypot(x[0]-a[0], x[1]-a[1]), x[2]-a[2])
	}
	for _, r := range []float64{0.5, 2} {
		if d := math.Abs(Mean(v, Point{}, r, 40) - 1/math.Max(r, 1)); d > 1e-10 {
			t.Errorf("radius %g: wrong by %g", r, d)
		}
	}
	t.Logf("8 heights: %.10f %.10f", Mean(v, Point{}, 0.5, 8), Mean(v, Point{}, 2, 8))
}

func TestHotSideCenter(t *testing.T) {
	for _, n := range []int{8, 16, 32} {
		u := NewGrid(n, HotSide)
		k := Solve(u, Zero, 1.7, 1e-13, 10000)
		if d := math.Abs(u[n/2][n/2] - 0.25); d > 1e-9 {
			t.Errorf("N = %d: center differs from 1/4 by %g after %d sweeps", n, d, k)
		}
	}
}

func smooth(x, y float64) float64 {
	return math.Sin(math.Pi*x) * math.Sinh(math.Pi*y) / math.Sinh(math.Pi)
}

func TestFivePointOrder(t *testing.T) {
	old := 0.0
	for _, n := range []int{8, 16, 32, 64} {
		u := NewGrid(n, smooth)
		Solve(u, Zero, 2/(1+math.Sin(math.Pi/float64(n))), 1e-14, 100000)
		e := MaxError(u, smooth)
		bound := math.Pow(math.Pi, 4) / float64(48*n*n)
		t.Logf("N = %d: error %.3e, bound %.3e, ratio %.3f", n, e, bound, old/e)
		if e > bound {
			t.Errorf("N = %d: the error %g is above the bound %g", n, e, bound)
		}
		if q := old / e; old > 0 && (q < 3.8 || q > 4.2) {
			t.Errorf("N = %d: factor %g", n, q)
		}
		old = e
	}
}

func TestSquareWithSource(t *testing.T) {
	for _, n := range []int{16, 32, 64} {
		u := NewGrid(n, Zero)
		Solve(u, One, 2/(1+math.Sin(math.Pi/float64(n))), 1e-14, 100000)
		c := u[n/2][n/2]
		t.Logf("N = %d: center %.6f", n, c)
		if c < 1.0/16 || c > 1.0/8 {
			t.Errorf("center %g is outside the bounds", c)
		}
	}
}

func TestSweepCounts(t *testing.T) {
	for _, w := range []float64{1, 1.5, 1.8, 1.82, 1.9} {
		t.Logf("N = 32, omega = %.2f: %d sweeps", w, Solve(NewGrid(32, HotSide), Zero, w, 1e-10, 100000))
	}
	for _, n := range []int{8, 16, 32, 64} {
		w, s := BestFactor(n, 1e-10)
		best := 2 / (1 + math.Sin(math.Pi/float64(n)))
		one := Solve(NewGrid(n, HotSide), Zero, 1, 1e-10, 100000)
		t.Logf("N = %d: best factor %.2f with %d sweeps, factor 1 needs %d, formula %.4f", n, w, s, one, best)
		if math.Abs(w-best) > 0.05 {
			t.Errorf("N = %d: best factor %.2f is far from %.4f", n, w, best)
		}
	}
}
