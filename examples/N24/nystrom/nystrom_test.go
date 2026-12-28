package nystrom

import (
	"math"
	"testing"

	"github.com/tamnd/math3-handbook/examples/N24/abel"
	"github.com/tamnd/math3-handbook/examples/N24/fredholm"
	"github.com/tamnd/math3-handbook/examples/N24/layers"
	"github.com/tamnd/math3-handbook/examples/N24/volterra"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.IsNaN(got) || math.Abs(got-want) > tol {
		t.Errorf("%s: got %.12g, want %.12g", name, got, want)
	}
}

// about compares two numbers with a relative tolerance of 2 percent.
func about(t *testing.T, name string, got, want float64) {
	t.Helper()
	near(t, name, got/want, 1, 0.02)
}

// below checks that |got| <= bound.
func below(t *testing.T, name string, got, bound float64) {
	t.Helper()
	if math.IsNaN(got) || math.Abs(got) > bound {
		t.Errorf("%s: got %.3g, want at most %.3g", name, got, bound)
	}
}

// The equation of Section 12.1 with the solution e^x.
func kernel(x, y float64) float64 { return math.Exp(x*y) / 2 }

func data(x float64) float64 {
	return math.Exp(x) - (math.Exp(x+1)-1)/(2*(x+1))
}

func harmonic(x, y float64) float64 { return math.Exp(x) * math.Cos(y) }

func sample(q layers.Nodes) []float64 {
	b := make([]float64, len(q.X))
	for i := range b {
		b[i] = harmonic(q.X[i], q.Y[i])
	}
	return b
}

func TestOpening(t *testing.T) {
	for n, want := range map[int]float64{2: .3552, 4: .08136, 8: .01992, 16: .004954} {
		about(t, "trapezoid", Solve(kernel, Trapezoid(0, 1, n), data).Error(math.Exp, 0, 1, 200), want)
	}
	for n, want := range map[int]float64{2: .01057, 3: 8.075e-5, 4: 3.351e-7} {
		about(t, "Gauss", Solve(kernel, fredholm.Gauss(0, 1, n), data).Error(math.Exp, 0, 1, 200), want)
	}
	below(t, "8 nodes", Solve(kernel, fredholm.Gauss(0, 1, 8), data).Error(math.Exp, 0, 1, 200), 1e-13)
	for n, want := range map[int]float64{2: .0164, 4: 1.089e-3, 8: 6.935e-5, 16: 4.356e-6} {
		about(t, "Simpson", Solve(kernel, Simpson(0, 1, n), data).Error(math.Exp, 0, 1, 200), want)
	}
}

func TestRichardson(t *testing.T) {
	for n, want := range map[int]float64{2: 9.925e-3, 4: 5.616e-4, 8: 3.428e-5, 16: 2.13e-6} {
		a, b := Solve(kernel, Trapezoid(0, 1, n), data), Solve(kernel, Trapezoid(0, 1, 2*n), data)
		top := 0.0
		for i := range 201 {
			x := float64(i) / 200
			top = math.Max(top, math.Abs((4*b.At(x)-a.At(x))/3-math.Exp(x)))
		}
		about(t, "Richardson", top, want)
	}
}

func TestDefectAndCondition(t *testing.T) {
	fine := fredholm.Gauss(0, 1, 30)
	xs := make([]float64, 201)
	for i := range xs {
		xs[i] = float64(i) / 200
	}
	for n, want := range map[int]float64{2: .03207, 4: .007758, 8: .001923, 16: 4.796e-4} {
		about(t, "defect", Defect(kernel, Trapezoid(0, 1, n), fine, xs), want)
	}
	near(t, "inverse", Norm(Inverse(Matrix(kernel, fine))), 3.6869, 1e-4)
	near(t, "condition 16", Condition(Matrix(kernel, Trapezoid(0, 1, 16))), 6.554, 1e-3)
	near(t, "condition 64", Condition(Matrix(kernel, Trapezoid(0, 1, 64))), 6.781, 1e-3)
}

func TestSineKernel(t *testing.T) {
	sine := func(x, y float64) float64 {
		if x == y {
			return 1
		}
		return math.Sin(math.Pi*(x-y)) / (math.Pi * (x - y))
	}
	for n, want := range map[int]float64{2: .1784087772, 3: .1698488222, 4: .1702271421, 6: .1702174237, 8: .1702174214} {
		near(t, "sine kernel", fredholm.DetReal(sine, fredholm.Gauss(0, 1, n), 1), want, 1e-10)
	}
	for n, want := range map[int]float64{4: .1794723, 8: .1725595, 16: .1708047, 32: .1703643} {
		near(t, "sine kernel, trapezoid", fredholm.DetReal(sine, Trapezoid(0, 1, n), 1), want, 1e-7)
	}
}

func TestLamps(t *testing.T) {
	f := func(t float64) float64 { return t * math.Exp(-t) }
	k := func(t, s float64) float64 { return f(t - s) }
	for m, want := range map[int]float64{40: 1.455e-3, 80: 3.644e-4, 160: 9.114e-5, 320: 2.279e-5} {
		top := 0.0
		for i, u := range volterra.Solve(f, k, 4, m) {
			top = math.Max(top, math.Abs(u-(1-math.Exp(-8*float64(i)/float64(m)))/2))
		}
		about(t, "lamps", top, want)
	}
}

func TestEllipse(t *testing.T) {
	q := layers.Ellipse(2, 1)
	ref := q.Nodes(256)
	want := ref.Dirichlet(sample(ref))
	for n, size := range map[int]float64{8: 2.80e-2, 16: 4.74e-6} {
		p, top := q.Nodes(n).Dirichlet(sample(q.Nodes(n))), 0.0
		for i := range p {
			top = math.Max(top, math.Abs(p[i]-want[i*256/n]))
		}
		about(t, "density", top, size)
		near(t, "condition", Condition(SecondKind(q, n)), 3.34, 0.02)
	}
}

// symm returns the exact solution of Symm's equation for the data harmonic on
// the ellipse with the half axes 2 and 1.
func symm(t float64) float64 {
	c := func(m int) float64 {
		s := 0.0
		for j := max(0, -m); j < 40; j++ {
			a, _ := math.Lgamma(float64(m + j + 1))
			b, _ := math.Lgamma(float64(j + 1))
			s += math.Exp(float64(m+j)*math.Log(1.5) - float64(j)*math.Ln2 - a - b)
		}
		return s
	}
	s := -c(0) / math.Log(1.5)
	for m := 1; m < 40; m++ {
		s += (c(m) + c(-m)) * 2 * float64(m) / (1 + math.Pow(3, -float64(m))) * math.Cos(float64(m)*t)
	}
	return s
}

func TestSymm(t *testing.T) {
	q := layers.Ellipse(2, 1)
	for N, want := range map[int][2]float64{8: {.546, 9.991}, 16: {6.37e-4, 18.225}, 32: {1.38e-11, 34.376}, 48: {0, 50.393}} {
		top := 0.0
		for i, g := range Symm(q, N/2, harmonic) {
			top = math.Max(top, math.Abs(g-symm(2*math.Pi*float64(i)/float64(N))))
		}
		if N < 30 {
			about(t, "Symm", top, want[0])
		} else {
			below(t, "Symm", top, 5e-11)
		}
		near(t, "condition", Condition(SymmMatrix(q, N/2)), want[1], 2e-3)
	}
}

func TestLogWeights(t *testing.T) {
	for l, want := range []float64{-5 * math.Pi / 4, math.Pi / 4, 3 * math.Pi / 4, math.Pi / 4} {
		near(t, "N = 4", LogWeight(2, math.Pi/2*float64(l)), want, 1e-13)
	}
	const n = 5
	for m := 0; m <= n; m++ {
		at, s, c := 0.3, 0.0, 0.0
		for j := range 2 * n {
			x := math.Pi * float64(j) / n
			s += LogWeight(n, at-x) * math.Sin(float64(m)*x)
			c += LogWeight(n, at-x) * math.Cos(float64(m)*x)
		}
		w := 0.0
		if m > 0 {
			w = -2 * math.Pi / float64(m)
		}
		near(t, "cosine", c, w*math.Cos(float64(m)*at), 1e-13)
		if m < n {
			near(t, "sine", s, w*math.Sin(float64(m)*at), 1e-13)
		}
	}
}

func TestProductRule(t *testing.T) {
	h := func(t, s float64) float64 { return -1 / math.Sqrt(math.Pi) }
	one := func(float64) float64 { return 1 }
	u := func(t float64) float64 { return math.Exp(t) * math.Erfc(math.Sqrt(t)) }
	worst := func(r float64, m int) float64 {
		x, top := Graded(1, r, m), 0.0
		for i, v := range Volterra(one, h, 0.5, x) {
			top = math.Max(top, math.Abs(v-u(x[i])))
		}
		return top
	}
	for m, want := range map[int][2]float64{10: {.0118, 1.16e-3}, 40: {3.35e-3, 7.64e-5}, 160: {8.90e-4, 4.91e-6}} {
		about(t, "equal steps", worst(1, m), want[0])
		about(t, "graded", worst(4, m), want[1])
	}
}

func TestAbelFirst(t *testing.T) {
	f := func(t float64) float64 { return math.Sqrt(math.Pi) * math.Exp(t) * math.Erf(math.Sqrt(t)) }
	for m, want := range map[int][2]float64{10: {2.09e-3, 1.91e-2}, 40: {1.36e-4, 4.26e-3}} {
		x, top := Graded(1, 1, m), 0.0
		for i, v := range AbelFirst(f, 1, 0.5, x) {
			top = math.Max(top, math.Abs(v-math.Exp(x[i])))
		}
		about(t, "linear", top, want[0])
		b := make([]float64, m)
		for i := range b {
			b[i] = f(x[i+1])
		}
		top = 0
		for i, v := range abel.Invert(abel.One, 0.5, b, 1/float64(m)) {
			top = math.Max(top, math.Abs(v-math.Exp((float64(i)+0.5)/float64(m))))
		}
		about(t, "steps", top, want[1])
	}
}

func TestSquare(t *testing.T) {
	for m, want := range map[int][2]float64{8: {4.74e-3, 3.04e-2}, 16: {1.20e-3, 9.90e-4}, 32: {3.03e-4, 9.99e-8}} {
		about(t, "equal", SquareError(harmonic, 1, m, .5, .3), want[0])
		about(t, "graded", SquareError(harmonic, 3, m, .5, .3), want[1])
	}
}

func TestNear(t *testing.T) {
	q := layers.Ellipse(2, 1)
	want := harmonic(1.9, 0)
	for N, w := range map[int][4]float64{32: {.319, 7.39e-3, 6.39e-6, 1.8e-3}, 64: {8.52e-3, 1.97e-4, 0, 5.2e-6}} {
		nodes := q.Nodes(N)
		phi := nodes.Dirichlet(sample(nodes))
		about(t, "plain", math.Abs(nodes.Double(phi, 1.9, 0)-want), w[0])
		about(t, "subtraction", math.Abs(Subtract(nodes, phi, 0, 1.9, 0)-want), w[1])
		fine := math.Abs(q.Nodes(4*N).Double(Refine(phi, 4), 1.9, 0) - want)
		if N == 32 {
			about(t, "more nodes", fine, w[2])
		} else {
			below(t, "more nodes", fine, 2e-11)
		}
		near(t, "local", math.Abs(-real(Sum(Local(nodes, phi, 1.6, 5), 1.6, 1.9))-want)/w[3], 1, .05)
	}
	nodes := q.Nodes(128)
	a := Local(nodes, nodes.Dirichlet(sample(nodes)), 1.6, 10)
	below(t, "local 10", -real(Sum(a, 1.6, 1.9))-want, 1e-12)
}

func TestGMRES(t *testing.T) {
	q := layers.Ellipse(2, 1)
	for _, N := range []int{16, 32, 64, 128} {
		b := sample(q.Nodes(N))
		a := SecondKind(q, N)
		x, res := GMRES(Apply(a), b, 1e-10, 100)
		near(t, "steps", float64(len(res)-1), 6, 0.1)
		for i, v := range Apply(a)(x) {
			below(t, "residual", v-b[i], 1e-8)
		}
	}
	r := abel.Noise{State: 5}
	last := 0
	for _, N := range []int{16, 32, 64, 128} {
		b := make([]float64, N)
		for i := range b {
			b[i] = r.Next()
		}
		_, second := GMRES(Apply(SecondKind(q, N)), b, 1e-10, 100)
		_, first := GMRES(Apply(SymmMatrix(q, N/2)), b, 1e-10, 300)
		below(t, "second kind", float64(len(second)-1), 10)
		if len(first) <= last {
			t.Errorf("first kind: %d steps for N = %d, and %d before", len(first)-1, N, last-1)
		}
		last = len(first)
	}
}
