package haar

import (
	"math"
	"math/rand"
	"testing"
)

const (
	degree   = math.Pi / 180
	samples  = 100_000
	matrices = 20_000 // for each size
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s: got %.6g, want %.6g", name, got, want)
	}
}

// integral is Simpson's rule with 400 steps.
func integral(f func(float64) float64, a, b float64) float64 {
	const n = 400
	h := (b - a) / n
	s := f(a) + f(b)
	for i := 1; i < n; i++ {
		s += float64(2+2*(i%2)) * f(a+float64(i)*h)
	}
	return s * h / 3
}

// mean returns the mean of n values of f and the standard error.
func mean(n int, f func() float64) (m, e float64) {
	var s, q float64
	for range n {
		x := f()
		s += x
		q += x * x
	}
	m = s / float64(n)
	return m, math.Sqrt((q/float64(n) - m*m) / float64(n))
}

func TestAngleLaw(t *testing.T) {
	density := func(x float64) float64 { return (1 - math.Cos(x)) / math.Pi }
	near(t, "total", integral(density, 0, math.Pi), 1, 1e-10)
	near(t, "at most 10", integral(density, 0, 10*degree), 0.000282, 0.5e-6)
	near(t, "uniform angle", 10.0/180, 0.0556, 0.5e-4)
	near(t, "more than 90", integral(density, math.Pi/2, math.Pi), 0.818, 0.5e-3)
	m := integral(func(x float64) float64 { return x * density(x) }, 0, math.Pi)
	near(t, "mean", m, math.Pi/2+2/math.Pi, 1e-10)
	near(t, "mean in radians", m, 2.2074, 0.5e-4)
	near(t, "mean in degrees", m/degree, 126.48, 0.5e-2)
	for _, x := range []float64{0, 1, 2} {
		near(t, "moment", integral(func(a float64) float64 {
			return math.Pow(1+2*math.Cos(a), x) * density(a)
		}, 0, math.Pi), []float64{1, 0, 1}[int(x)], 1e-9)
	}
}

// The first law has the density 1/(1 - cos t) with respect to Haar measure. We
// integrate it over the products of a turn by 90 degrees and a turn by x with
// x at most 10 degrees, whose axis has the third coordinate u.
func TestFirstLawAfterATurn(t *testing.T) {
	c := math.Cos(45 * degree)
	p := integral(func(x float64) float64 {
		return (1 - math.Cos(x)) / math.Pi * integral(func(u float64) float64 {
			h := c * (math.Cos(x/2) + u*math.Sin(x/2)) // cosine of half of the angle
			return 0.5 / (2 - 2*h*h)
		}, -1, 1)
	}, 0, 10*degree)
	near(t, "after the turn", p, 0.00028, 0.5e-5)
}

func TestEulerAndLines(t *testing.T) {
	near(t, "mass of SO(3)", 4*math.Pi*math.Pi*integral(math.Sin, 0, math.Pi), 8*math.Pi*math.Pi, 1e-6)
	near(t, "density at the boundary", math.Pow(math.Sin(math.Pi/2)/(math.Pi/2), 2), 0.405, 0.5e-3)
	l := integral(func(x float64) float64 {
		return math.Hypot(0.7*math.Sin(x), 0.4*math.Cos(x))
	}, 0, 2*math.Pi)
	near(t, "length of the ellipse", l, 3.52, 0.5e-2)
	near(t, "probability", l/(2*math.Pi), 0.560, 0.5e-3)
	near(t, "radius of the mean circle", math.Sqrt(8.0/5), 1.265, 0.5e-3)
}

func TestRandomRotation(t *testing.T) {
	r := rand.New(rand.NewSource(2))
	for range 1000 {
		g := RandomRotation(r)
		q := [][]float64{g[0][:], g[1][:], g[2][:]}
		near(t, "defect", Defect(q), 0, 1e-12)
		near(t, "determinant", Determinant(q), 1, 1e-12)
	}
	m, e := mean(samples, func() float64 { return RandomRotation(r).Angle() / degree })
	t.Logf("mean angle %.2f, standard error %.3f", m, e)
	near(t, "mean angle", m, 126.48, 0.5)
	near(t, "standard error", e, 0.12, 0.5e-2)
	near(t, "mean angle, printed", m, printedMean, 0.5e-2)
	m, e = mean(samples, func() float64 { x := RandomRotation(r).Trace(); return x * x })
	near(t, "squared trace", m, 1, 4*e)
}

func TestTwoLaws(t *testing.T) {
	r := rand.New(rand.NewSource(1))
	h := Turn([3]float64{0, 0, 1}, math.Pi/2)
	for i, c := range []struct {
		name string
		law  func() Rotation
	}{
		{"uniform angle", func() Rotation { return AxisAngle(r) }},
		{"uniform angle, turned", func() Rotation { return h.Times(AxisAngle(r)) }},
		{"invariant", func() Rotation { return RandomRotation(r) }},
		{"invariant, turned", func() Rotation { return h.Times(RandomRotation(r)) }},
	} {
		m, e := mean(samples, func() float64 { return c.law().Angle() / degree })
		t.Logf("%s: %.2f, standard error %.3f", c.name, m, e)
		near(t, c.name, m, printedLaws[i], 0.5e-2)
	}
}

func TestRandomOrthogonal(t *testing.T) {
	r := rand.New(rand.NewSource(7))
	for n := 1; n <= 12; n++ {
		for range 100 {
			q := RandomOrthogonal(r, n)
			near(t, "defect", Defect(q), 0, 1e-12)
			near(t, "determinant", math.Abs(Determinant(q)), 1, 1e-12)
		}
	}
	for i, n := range []int{3, 4, 5} {
		var second, fourth, plus float64
		square := func(x float64) float64 { return x * x }
		m2, m4 := 1/float64(n), 3/float64(n*(n+2))
		for range matrices {
			q := RandomOrthogonal(r, n)
			x := square(q[0][0])
			second += x
			fourth += x * x
			if Determinant(q) > 0 {
				plus++
			}
		}
		second, fourth, plus = second/matrices, fourth/matrices, plus/matrices
		// The moments of order 6 and 8 of the first column give the variances.
		m8 := 105 / float64(n*(n+2)*(n+4)*(n+6))
		t.Logf("n = %d: %.4f %.4f, plus %.4f", n, second, fourth, plus)
		near(t, "second moment", second, m2, 4*math.Sqrt((m4-m2*m2)/matrices))
		near(t, "fourth moment", fourth, m4, 4*math.Sqrt((m8-m4*m4)/matrices))
		near(t, "determinant 1", plus, 0.5, 4*math.Sqrt(0.25/matrices))
		near(t, "second moment, printed", second, printedMoments[i][0], 0.5e-4)
		near(t, "fourth moment, printed", fourth, printedMoments[i][1], 0.5e-4)
	}
}
