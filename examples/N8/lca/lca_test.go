package lca

import (
	"math"
	"math/cmplx"
	"testing"
)

const pi = math.Pi

// want fails unless x rounds to w at d decimals.
func want(t *testing.T, name string, x float64, d int, w float64) {
	t.Helper()
	p := math.Pow(10, float64(d))
	if r := math.Round(x*p) / p; math.Abs(r-w) > 1e-9/p {
		t.Errorf("%s = %.*f, want %.*f", name, d+4, x, d, w)
	}
}

// sampled returns the values g(|j|) on Z/nZ, |j| the distance from j to 0.
func sampled(n int, g func(float64) float64) []complex128 {
	f := make([]complex128, n)
	for j := range f {
		f[j] = complex(g(float64(min(j, n-j))), 0)
	}
	return f
}

// integral is the midpoint rule on [a, b] with m steps.
func integral(g func(float64) float64, a, b float64, m int) float64 {
	h, s := (b-a)/float64(m), 0.0
	for j := 0; j < m; j++ {
		s += g(a + (float64(j)+0.5)*h)
	}
	return s * h
}

// Example ex:pont-decay: the transforms of 2^{-|j|} on Z/8Z and on Z.
func TestDecay(t *testing.T) {
	f := sampled(8, func(r float64) float64 { return math.Pow(2, -r) })
	want(t, "k = 0", real(at(f, 0)), 10, 45.0/16)
	want(t, "k = 4", real(at(f, 4)), 10, 5.0/16)
	if !Positive(f, 1e-12) {
		t.Error("the transform on Z/8Z is not positive")
	}
	for _, th := range []float64{0, 0.7, 2, pi} {
		s := 1.0
		for n := 1; n < 60; n++ {
			s += 2 * math.Pow(2, -float64(n)) * math.Cos(float64(n)*th)
		}
		if math.Abs(s-3/(5-4*math.Cos(th))) > 1e-12 {
			t.Errorf("series at %g: %g", th, s)
		}
	}
	// Check yourself, Section 10.6: both sides of Plancherel's theorem are 5/3.
	left := 1.0
	for n := 1; n < 40; n++ {
		left += 2 * math.Pow(4, -float64(n))
	}
	right := integral(func(th float64) float64 { return math.Pow(3/(5-4*math.Cos(th)), 2) }, -pi, pi, 4000) / (2 * pi)
	want(t, "left", left, 10, 1.6666666667)
	want(t, "right", right, 10, 1.6666666667)
}

// Algorithm alg:pont-characters: the roots of unity at (1, 1), with their
// multiplicities.
func TestCharacters(t *testing.T) {
	for _, c := range []struct {
		orders      []int
		root, times int
	}{{[]int{2, 3}, 6, 1}, {[]int{2, 4}, 4, 2}} {
		vals := Characters(c.orders, []int{1, 1})
		for r := 0; r < c.root; r++ {
			z, count := cmplx.Exp(complex(0, 2*pi*float64(r)/float64(c.root))), 0
			for _, v := range vals {
				if cmplx.Abs(v-z) < 1e-12 {
					count++
				}
			}
			if count != c.times {
				t.Errorf("%v: root %d occurs %d times", c.orders, r, count)
			}
		}
		if len(vals) != c.root*c.times {
			t.Errorf("%v: %d characters", c.orders, len(vals))
		}
	}
	// Each character is multiplicative.
	orders := []int{4, 6, 5}
	x, y, z := []int{1, 5, 3}, []int{3, 2, 4}, []int{0, 1, 2}
	a, b, c := Characters(orders, x), Characters(orders, y), Characters(orders, z)
	for k := range a {
		if cmplx.Abs(a[k]*b[k]-c[k]) > 1e-12 {
			t.Errorf("character %d is not multiplicative", k)
		}
	}
}

// Algorithm alg:pont-positive: e^{-|j|} and the box |j| <= 8 on Z/64Z.
func TestPositive(t *testing.T) {
	least := func(f []complex128) float64 {
		m := math.Inf(1)
		for l := range f {
			m = math.Min(m, real(at(f, l)))
		}
		return m
	}
	e := sampled(64, func(r float64) float64 { return math.Exp(-r) })
	box := sampled(64, func(r float64) float64 {
		if r <= 8 {
			return 1
		}
		return 0
	})
	want(t, "e^-|j|", least(e), 4, 0.4621)
	want(t, "box", least(box), 4, -3.5300)
	if !Positive(e, 1e-10) || Positive(box, 1e-10) {
		t.Error("the test gives the wrong answer")
	}
	// The identity eq:pont-finite-positive.
	z := make([]complex128, 64)
	for j := range z {
		z[j] = cmplx.Exp(complex(0, float64(j*j))) * complex(float64(j%5), 1)
	}
	for _, f := range [][]complex128{e, box} {
		var left, right complex128
		for j := range z {
			for k := range z {
				left += f[(j-k+64)%64] * z[j] * cmplx.Conj(z[k])
			}
		}
		for l := range z {
			w := cmplx.Abs(at(z, (64-l)%64))
			right += at(f, l) * complex(w*w/64, 0)
		}
		if cmplx.Abs(left-right) > 1e-8 {
			t.Errorf("sums %v and %v", left, right)
		}
	}
}

func largest(f func(float64) complex128, hat func(float64) float64, n int) float64 {
	m := 0.0
	for i, v := range Scaled(f, n) {
		xi := float64(i-n/2) / math.Sqrt(float64(n))
		m = math.Max(m, cmplx.Abs(v-complex(hat(xi), 0)))
	}
	return m
}

// Algorithm alg:pont-scaling and exr:pont-scaling-compute.
func TestScaling(t *testing.T) {
	gauss := func(x float64) float64 { return math.Exp(-pi * x * x) }
	cg := func(x float64) complex128 { return complex(gauss(x), 0) }
	ce := func(x float64) complex128 { return complex(math.Exp(-math.Abs(x)), 0) }
	hat := func(xi float64) float64 { return 2 / (1 + 4*pi*pi*xi*xi) }
	want(t, "Gaussian, 16", 1e6*largest(cg, gauss, 16), 1, 2.7)
	for _, n := range []int{64, 256, 1024} {
		if e := largest(cg, gauss, n); e > 1e-14 {
			t.Errorf("Gaussian, %d: %g", n, e)
		}
	}
	for i, n := range []int{16, 64, 256, 1024} {
		want(t, "e^-|x|", 1e5*largest(ce, hat, n), 0, []float64{26167, 3408, 123, 29}[i])
	}
	// The limit of N times the error: the aliases at the edge xi = sqrt(N)/2.
	c := (pi*pi - 4) / (2 * pi * pi)
	want(t, "limit", c, 3, 0.297)
	want(t, "N = 4096", 4096*largest(ce, hat, 4096), 3, 0.297)
}

// Section 10.3 and fig:pont-compact-open: |e^{ia} - 1| < 1/2 is |a| < 0.5054,
// and |2 pi xi| < 0.5054 is |xi| < 0.0804.
func TestNeighbourhood(t *testing.T) {
	a := 2 * math.Asin(0.25)
	want(t, "angle", a, 4, 0.5054)
	want(t, "xi", a/(2*pi), 4, 0.0804)
}

// Section 10.5: the least value of sin(2 pi xi)/(pi xi) is -0.4345.
func TestBox(t *testing.T) {
	m := 0.0
	for j := 1; j < 40000; j++ {
		xi := float64(j) * 1e-4
		m = math.Min(m, math.Sin(2*pi*xi)/(pi*xi))
	}
	want(t, "least value", m, 4, -0.4345)
}

func det3(f func(float64) float64, x [3]float64) float64 {
	var a [3][3]float64
	for i := range a {
		for j := range a {
			a[i][j] = f(x[i] - x[j])
		}
	}
	return a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1]) -
		a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0]) +
		a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0])
}

// Example ex:pont-positive and the check of Section 10.8: determinants, and
// the mixture of triangles that gives e^{-|t|}.
func TestMatrices(t *testing.T) {
	box := func(x float64) float64 {
		if math.Abs(x) <= 1 {
			return 1
		}
		return 0
	}
	want(t, "box", det3(box, [3]float64{0, 1, 2}), 10, -1)
	want(t, "1 - t^2", det3(func(x float64) float64 { return math.Max(0, 1-x*x) }, [3]float64{0, 0.5, 1}), 10, -0.125)
	for _, u := range []float64{0, 0.5, 2} {
		v := integral(func(s float64) float64 { return (1 - u/s) * s * math.Exp(-s) }, u, 40, 400000)
		want(t, "mixture", v-math.Exp(-u), 8, 0)
	}
}

// Solutions: the transform of e^{-|x|}/2 as f * f^*, the density
// pi e^{-2 pi |xi|} of 1/(1 + x^2), and the masses of cos^2(2 pi x).
func TestSolutions(t *testing.T) {
	for _, x := range []float64{0, 0.4, 1.5} {
		// f * f^*(x) is the integral of f(x + y) f(y) over y > 0.
		v := integral(func(y float64) float64 { return math.Exp(-x-y) * math.Exp(-y) }, 0, 30, 300000)
		want(t, "f * f^*", v-math.Exp(-x)/2, 7, 0)
		w := integral(func(xi float64) float64 {
			return 2 * pi * math.Exp(-2*pi*xi) * math.Cos(2*pi*x*xi)
		}, 0, 8, 200000)
		want(t, "1/(1 + x^2)", w-1/(1+x*x), 7, 0)
		c := math.Cos(2 * pi * x)
		want(t, "cos^2", c*c-0.5-0.5*math.Cos(4*pi*x), 12, 0)
	}
}
