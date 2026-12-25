package curvature

import (
	"math"
	"math/rand/v2"
	"testing"
)

func close(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s: got %.12g, want %.12g (tolerance %g)", name, got, want, tol)
	}
}

func source() *rand.Rand { return rand.New(rand.NewPCG(8, 4)) }

// wave returns the function c + the sum of three terms a sin(b.x + s) with small integers b.
func wave(rnd *rand.Rand, n int, c, a float64) func([]Jet) Jet {
	var b [3][Dim]float64
	var s, h [3]float64
	for m := range b {
		s[m], h[m] = 6*rnd.Float64(), a*(2*rnd.Float64()-1)
		for i := range n {
			b[m][i] = float64(rnd.IntN(5) - 2)
		}
	}
	return func(x []Jet) Jet {
		v := Const(c)
		for m := range b {
			p := Const(s[m])
			for i := range x {
				p = p.Add(x[i].Scale(b[m][i]))
			}
			v = v.Add(p.Sin().Scale(h[m]))
		}
		return v
	}
}

// random returns a metric near the one of R^n, with entries that have the period 2 pi in each coordinate.
func random(rnd *rand.Rand, n int, a float64) Metric {
	f := make([][]func([]Jet) Jet, n)
	for i := range f {
		f[i] = make([]func([]Jet) Jet, n)
		for j := range i + 1 {
			c := 0.0
			if i == j {
				c = 1
			}
			f[i][j] = wave(rnd, n, c, a)
		}
	}
	return func(x []Jet) [][]Jet {
		g := make([][]Jet, n)
		for i := range g {
			g[i] = make([]Jet, n)
			for j := range i + 1 {
				g[i][j] = f[i][j](x)
				g[j][i] = g[i][j]
			}
		}
		return g
	}
}

func vector(rnd *rand.Rand, n int) []float64 {
	v := make([]float64, n)
	for i := range v {
		v[i] = rnd.NormFloat64()
	}
	return v
}

func TestSymmetries(t *testing.T) {
	rnd, worst := source(), 0.0
	for range 20 {
		_, _, R := Riemann(random(rnd, 4, 0.08), vector(rnd, 4))
		each(4, func(i, j, k, l int) {
			for _, e := range []float64{R[i][j][k][l] + R[j][i][k][l], R[i][j][k][l] + R[i][j][l][k],
				R[i][j][k][l] - R[k][l][i][j], R[i][j][k][l] + R[j][k][i][l] + R[k][i][j][l]} {
				worst = max(worst, math.Abs(e))
			}
		})
	}
	t.Logf("largest fault of the four symmetries on 20 metrics: %.1e", worst)
	close(t, "symmetries", worst, 0, 1e-10)
}

func TestModels(t *testing.T) {
	rnd := source()
	for _, c := range []struct {
		name string
		g    Metric
		k    float64
	}{{"sphere", SphereMetric, 1}, {"plane and space", EuclideanMetric, 0}, {"hyperbolic", HyperbolicMetric, -1}, {"half-space", HalfSpace, -1}} {
		for _, x := range [][]float64{{0.7, 0.9}, {0.7, 0.9, 0.4}, {1.3, 2.1, 1.1}} {
			n := len(x)
			h, _, R := Riemann(c.g, x)
			each(n, func(i, j, k, l int) {
				close(t, c.name+" tensor", R[i][j][k][l], c.k*(h[i][l]*h[j][k]-h[i][k]*h[j][l]), 1e-10)
			})
			for range 10 {
				close(t, c.name, Sectional(c.g, x, vector(rnd, n), vector(rnd, n)), c.k, 1e-10)
			}
			ric, scal := Ricci(c.g, x)
			close(t, c.name+" Ric", ric[0][0], c.k*float64(n-1)*h[0][0], 1e-10)
			close(t, c.name+" scal", scal, c.k*float64(n*(n-1)), 1e-10)
		}
	}
}

func TestFormulas(t *testing.T) {
	rnd := source()
	// the conformal formula on R^3: K' = e^{-2u}(-Hess u(X, X) - Hess u(Y, Y) + (Xu)^2 + (Yu)^2 - |grad u|^2)
	for range 10 {
		u := wave(rnd, 3, 0, 0.3)
		x := vector(rnd, 3)
		X := unit(vector(rnd, 3))
		Y := vector(rnd, 3)
		s := dot(X, Y)
		for i := range Y {
			Y[i] -= s * X[i]
		}
		Y = unit(Y)
		j := u(Vars(x))
		want := 0.0
		for a := range 3 {
			want -= j.D[a] * j.D[a]
			for b := range 3 {
				want += (X[a]*X[b] + Y[a]*Y[b]) * (j.D[a]*j.D[b] - j.H[a][b])
			}
		}
		got := Sectional(func(x []Jet) [][]Jet { return scaled(x, u(x).Scale(2).Exp()) }, x, X, Y)
		close(t, "conformal", got, math.Exp(-2*j.V)*want, 1e-10)
	}
	// warped products with f = 2 + sin r over a circle, a unit sphere and a hyperbolic plane
	f := func(x []Jet) Jet { return square(x[0].Sin().Add(Const(2))) }
	for _, c := range []struct {
		h func(Jet) Jet
		k float64
	}{{Jet.Sin, 1}, {Jet.Sinh, -1}, {func(a Jet) Jet { return a }, 0}} {
		g := Diagonal(one, f, func(x []Jet) Jet { return f(x).Mul(square(c.h(x[1]))) })
		r := 0.8
		v, d, dd := 2+math.Sin(r), math.Cos(r), -math.Sin(r)
		x := []float64{r, 0.6, 0.1}
		close(t, "radial plane", Sectional(g, x, []float64{1, 0, 0}, []float64{0, 0.3, 1}), -dd/v, 1e-10)
		close(t, "tangential plane", Sectional(g, x, []float64{0, 1, 0}, []float64{0, 0.3, 1}), (c.k-d*d)/(v*v), 1e-10)
		ric, scal := Ricci(g, x)
		close(t, "Ric(dr, dr)", ric[0][0], -2*dd/v, 1e-10)
		close(t, "Ric on the fibre", ric[1][1]/(v*v), (c.k-d*d)/(v*v)-dd/v, 1e-10)
		close(t, "scal", scal, -4*dd/v+2*(c.k-d*d)/(v*v), 1e-10)
	}
	// dr^2 + r^4 dt^2 has K = -2/r^2
	close(t, "r^4", Sectional(Diagonal(one, func(x []Jet) Jet { return square(square(x[0])) }), []float64{1.7, 0}, []float64{1, 0}, []float64{0, 1}), -2/(1.7*1.7), 1e-10)
}

func dot(u, v []float64) float64 {
	s := 0.0
	for i := range u {
		s += u[i] * v[i]
	}
	return s
}

func unit(u []float64) []float64 {
	s := math.Sqrt(dot(u, u))
	for i := range u {
		u[i] /= s
	}
	return u
}

// ranges returns the smallest and the largest sectional curvature of m random planes.
func ranges(rnd *rand.Rand, g Metric, x []float64, m int) (lo, hi float64) {
	lo, hi = math.Inf(1), math.Inf(-1)
	h, _, R := Riemann(g, x)
	for range m {
		k := quotient(h, R, vector(rnd, len(x)), vector(rnd, len(x)))
		lo, hi = min(lo, k), max(hi, k)
	}
	return lo, hi
}

func TestExamples(t *testing.T) {
	rnd := source()
	// S^2 x S^2
	x := []float64{0.8, 0.2, 1.1, 0.5}
	lo, hi := ranges(rnd, TwoSpheres, x, 4000)
	t.Logf("S^2 x S^2: K from %.4f to %.4f on random planes", lo, hi)
	if lo < -1e-12 || hi > 1+1e-12 || lo > 0.02 || hi < 0.9 {
		t.Errorf("S^2 x S^2: range %g to %g", lo, hi)
	}
	h, _, _ := Riemann(TwoSpheres, x)
	ric, _ := Ricci(TwoSpheres, x)
	for i := range 4 {
		close(t, "Ric of S^2 x S^2", ric[i][i], h[i][i], 1e-12)
	}
	// Berger spheres
	for _, e := range []float64{0.25, 0.5, 0.75, 1} {
		g := Berger(e)
		x := []float64{0.9, 0.3, 0.7}
		s, c := math.Sin(0.9), math.Cos(0.9)
		fibre, a, b := []float64{0, 1, 1}, []float64{1, 0, 0}, []float64{0, c * c, -s * s}
		close(t, "Berger, fibre 1", Sectional(g, x, fibre, a), e*e, 1e-11)
		close(t, "Berger, fibre 2", Sectional(g, x, fibre, b), e*e, 1e-11)
		close(t, "Berger, horizontal", Sectional(g, x, a, b), 4-3*e*e, 1e-11)
		lo, hi := ranges(rnd, g, x, 4000)
		ric, scal := Ricci(g, x)
		t.Logf("Berger %.2f: K from %.4f to %.4f, Ric(fibre) = %.4f, Ric(horizontal) = %.4f, scal = %.4f", e, lo, hi, form(ric, fibre, fibre)/(e*e), ric[0][0], scal)
		if lo < e*e-1e-11 || hi > 4-3*e*e+1e-11 {
			t.Errorf("Berger %g: range %g to %g", e, lo, hi)
		}
	}
	// CP^2
	for _, x := range [][]float64{{0, 0, 0, 0}, {0.3, -0.5, 0.8, 0.2}} {
		lo, hi := ranges(rnd, ProjectivePlane, x, 4000)
		t.Logf("CP^2: K from %.4f to %.4f on random planes", lo, hi)
		if lo < 1-1e-11 || hi > 4+1e-11 || lo > 1.05 || hi < 3.8 {
			t.Errorf("CP^2: range %g to %g", lo, hi)
		}
		close(t, "complex line", Sectional(ProjectivePlane, x, []float64{1, 2, 3, 4}, []float64{-2, 1, -4, 3}), 4, 1e-11)
		h, _, _ := Riemann(ProjectivePlane, x)
		ric, _ := Ricci(ProjectivePlane, x)
		close(t, "Ric of CP^2", ric[0][2], 6*h[0][2], 1e-11)
		close(t, "Ric of CP^2", ric[0][0], 6*h[0][0], 1e-11)
	}
	close(t, "real plane", Sectional(ProjectivePlane, []float64{0.3, 0, 0.8, 0}, []float64{1, 0, 0, 0}, []float64{0, 0, 1, 0}), 1, 1e-11)
	// spheroid
	for _, c := range []float64{0.5, 2, 3} {
		close(t, "pole", Sectional(Spheroid(c), []float64{1e-4, 0}, []float64{1, 0}, []float64{0, 1}), c*c, 1e-5*c*c*c*c)
		close(t, "equator", Sectional(Spheroid(c), []float64{math.Pi / 2, 0}, []float64{1, 0}, []float64{0, 1}), 1/(c*c), 1e-12)
	}
	// Heisenberg group: the frame d_x, d_y + x d_z, d_z
	x = []float64{0.7, -0.2, 0.4}
	ric, scal := Ricci(Heisenberg, x)
	e := [][]float64{{1, 0, 0}, {0, 1, x[0]}, {0, 0, 1}}
	want := []float64{-0.5, -0.5, 0.5}
	for i := range e {
		for j := range e {
			w := 0.0
			if i == j {
				w = want[i]
			}
			close(t, "Heisenberg", form(ric, e[i], e[j]), w, 1e-12)
		}
	}
	close(t, "Heisenberg scal", scal, -0.5, 1e-12)
}

func TestSchwarzschild(t *testing.T) {
	const m = 1.0
	for i := range 10 {
		r := 2.5 + 1.5*float64(i)
		x := []float64{r, 0.4 + 0.2*float64(i), 0}
		ric, scal := Ricci(Schwarzschild(m), x)
		rr, tt := ric[0][0]*(1-2*m/r), ric[1][1]/(r*r)
		t.Logf("r = %4.1f: Ric = %+.6f, %+.6f, scal = %.1e", r, rr, tt, scal)
		close(t, "scal", scal, 0, 1e-12)
		close(t, "Ric radial", rr, -2*m/(r*r*r), 1e-12)
		close(t, "Ric tangential", tt, m/(r*r*r), 1e-12)
	}
}

func TestSmallBalls(t *testing.T) {
	for _, c := range []struct{ r, sphere, hyperbolic float64 }{{0.5, 0.951174, 1.051207}, {1, 0.818027, 1.220145}} {
		s, h, e := BallRatio(SphereMetric, c.r, 12), BallRatio(HyperbolicMetric, c.r, 12), BallRatio(EuclideanMetric, c.r, 12)
		t.Logf("r = %.1f: ratios %.6f, %.6f, %.6f; 1 -/+ r^2/5 = %.4f, %.4f", c.r, s, e, h, 1-c.r*c.r/5, 1+c.r*c.r/5)
		close(t, "S^3", s, c.sphere, 1e-6)
		close(t, "S^3, closed form", s, 3*(c.r-math.Sin(c.r)*math.Cos(c.r))/(2*c.r*c.r*c.r), 1e-6)
		close(t, "H^3", h, c.hyperbolic, 1e-6)
		close(t, "H^3, closed form", h, 3*(math.Sinh(c.r)*math.Cosh(c.r)-c.r)/(2*c.r*c.r*c.r), 1e-6)
		close(t, "R^3", e, 1, 1e-6)
	}
}

// TestNormal compares the second derivatives at 0 of the metric of S^3 in normal coordinates with the formula
// g_ij = delta_ij - R_iklj x^k x^l/3 + O(|x|^3). With s = |x|^2 the metric is p(s) delta_ij + q(s) x_i x_j, where
// p = sin^2|x|/|x|^2 = 1 - s/3 + ... and q = (1 - p)/s = 1/3 - ...
func TestNormal(t *testing.T) {
	g := func(x []Jet) [][]Jet {
		s := Const(0)
		for _, a := range x {
			s = s.Add(square(a))
		}
		p := Const(1).Sub(s.Scale(1.0 / 3)).Add(s.Mul(s).Scale(2.0 / 45))
		q := Const(1.0 / 3).Sub(s.Scale(2.0 / 45))
		h := scaled(x, p)
		for i := range h {
			for j := range h {
				h[i][j] = h[i][j].Add(q.Mul(x[i]).Mul(x[j]))
			}
		}
		return h
	}
	x := make([]float64, 3)
	_, _, R := Riemann(g, x)
	a := g(Vars(x))
	each(3, func(i, j, k, l int) {
		w := -(R[i][k][l][j] + R[i][l][k][j]) / 3
		close(t, "normal coordinates", a[i][j].H[k][l], w, 1e-13)
	})
	close(t, "K at 0", R[0][1][1][0], 1, 1e-13)
}

func TestGaussBonnet(t *testing.T) {
	rnd := source()
	for i := range 10 {
		g := random(rnd, 2, 0.12)
		pos := 0.0
		for a := range 40 {
			for b := range 40 {
				pos += math.Abs(density(g, []float64{2 * math.Pi * float64(a) / 40, 2 * math.Pi * float64(b) / 40}))
			}
		}
		s := Total(g, 2*math.Pi, 2*math.Pi, 40)
		t.Logf("torus %d: %.1e, the integral of |K| dA is %.3f", i, s, pos*4*math.Pi*math.Pi/1600)
		close(t, "torus", s, 0, 1e-6)
	}
	for i := range 10 {
		north, south := OnSphere(random(rnd, 3, 0.1))
		s := TotalDisc(north, 16) + TotalDisc(south, 16)
		t.Logf("sphere %d: %.9f, 4 pi = %.9f", i, s, 4*math.Pi)
		close(t, "sphere", s, 4*math.Pi, 1e-6)
	}
}
