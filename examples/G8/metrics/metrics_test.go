package metrics

import (
	"math"
	"math/rand"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.IsNaN(got) || math.Abs(got-want) > tol {
		t.Errorf("%s = %.7f, want %.7f within %g", name, got, want, tol)
	}
}

// The three model planes: the circle r = 1 has the length 2 pi f(1).
func TestCircles(t *testing.T) {
	near(t, "2 pi sin 1", 2*math.Pi*math.Sin(1), 5.28712, 5e-6)
	near(t, "2 pi", 2*math.Pi, 6.28319, 5e-6)
	near(t, "2 pi sinh 1", 2*math.Pi*math.Sinh(1), 7.38401, 5e-6)
	round := func(a float64) func(float64) Point {
		return func(s float64) Point { return Point{a * math.Cos(s), a * math.Sin(s)} }
	}
	// In the conformal charts the circle of radius r has the radius tan(r/2)
	// or tanh(r/2).
	near(t, "circle on the sphere", Length(Stereo, Curve(round(math.Tan(0.5)), 0, 2*math.Pi, 2000), 1), 5.28712, 2e-5)
	near(t, "circle in the ball", Length(Ball, Curve(round(math.Tanh(0.5)), 0, 2*math.Pi, 2000), 1), 7.38401, 2e-5)
}

// The half-plane: the segment from (-1, 1) to (1, 1), the geodesic arc and the
// distance arcosh 3.
func TestHalfPlane(t *testing.T) {
	p, q := Point{-1, 1}, Point{1, 1}
	near(t, "segment", Length(HalfPlane, []Point{p, q}, 10), 2, 1e-12)
	near(t, "distance", HalfPlaneDistance(p, q), 1.76275, 5e-6)
	near(t, "arcosh 3", math.Acosh(3), 1.76275, 5e-6)
	near(t, "2 ln(1 + sqrt 2)", 2*math.Log(1+math.Sqrt2), math.Acosh(3), 1e-12)
	arc := func(s float64) Point { return Point{math.Sqrt2 * math.Cos(s), math.Sqrt2 * math.Sin(s)} }
	near(t, "arc", Length(HalfPlane, Curve(arc, math.Pi/4, 3*math.Pi/4, 1000), 1), 1.76275, 5e-6)
	// the polygon through (0, sqrt 2)
	near(t, "two sides", Length(HalfPlane, []Point{p, {0, math.Sqrt2}, q}, 1000), 1.81128, 5e-6)
}

// The Compute exercise: grids of 50, 100 and 200 steps on [-1.25, 1.25] x
// [0.5, 3].
func TestGridDistance(t *testing.T) {
	exact := math.Acosh(3)
	want := map[int]float64{50: 1.763802, 100: 1.763767, 200: 1.763746}
	for _, n := range []int{50, 100, 200} {
		h := 2.5 / float64(n)
		k := n / 10
		gr := Grid{X: -1.25, Y: 0.5, H: h, NX: n, NY: n, M: 5}
		d, path := gr.Distance(HalfPlane, [2]int{k, 2 * k}, [2]int{n - k, 2 * k})
		t.Logf("n = %d: d = %.6f, error %.6f, %.3f percent, path of %d points, true length %.6f", n, d, d-exact,
			100*(d-exact)/exact, len(path), Length(HalfPlane, path, 50))
		if d < exact-1e-3 || d > 1.01*exact {
			t.Errorf("n = %d: d = %.6f", n, d)
		}
		near(t, "grid distance", d, want[n], 5e-7)
	}
	percent := map[int]float64{1: 2.61, 2: 0.69, 3: 0.23, 5: 0.06}
	for _, m := range []int{1, 2, 3, 5} {
		gr := Grid{X: -1.25, Y: 0.5, H: 0.0125, NX: 200, NY: 200, M: m}
		d, _ := gr.Distance(HalfPlane, [2]int{20, 40}, [2]int{180, 40})
		t.Logf("M = %d: %d steps, d = %.6f, error %.3f percent", m, len(Steps(m)), d, 100*(d-exact)/exact)
		near(t, "error in percent", 100*(d-exact)/exact, percent[m], 5e-3)
	}
	gr := Grid{X: -1.25, Y: 0.5, H: 0.0125, NX: 200, NY: 200, M: 10}
	d, _ := gr.Distance(HalfPlane, [2]int{20, 40}, [2]int{180, 40})
	t.Logf("M = 10: d = %.6f, error %.6f, the error with M = 5 is %.3f times as large", d, d-exact, 0.000999/(d-exact))
	if n := len(Steps(5)); n != 80 {
		t.Errorf("%d steps of size at most 5", n)
	}
}

// segmentLength is the exact length of the segment from p to q in the
// half-plane: |q - p| times the mean of 1/y on it.
func segmentLength(p, q Point) float64 {
	v := math.Hypot(q[0]-p[0], q[1]-p[1])
	if p[1] == q[1] {
		return v / p[1]
	}
	return v * math.Log(q[1]/p[1]) / (q[1] - p[1])
}

// The grid with exact weights: its output is a true upper bound, and with 200
// steps the error for M = 5 is about 2.6 times the error for M = 10.
func TestExactWeights(t *testing.T) {
	near(t, "one segment", segmentLength(Point{0, 1}, Point{2, 2}), Length(HalfPlane, []Point{{0, 1}, {2, 2}}, 2000), 1e-6)
	exact := math.Acosh(3)
	e := map[int]float64{}
	for _, m := range []int{5, 10} {
		gr := Grid{X: -1.25, Y: 0.5, H: 0.0125, NX: 200, NY: 200, M: m}
		d, _ := gr.Shortest(segmentLength, [2]int{20, 40}, [2]int{180, 40})
		e[m] = d - exact
		t.Logf("M = %d, exact weights: d = %.6f, error %.6f", m, d, e[m])
		if e[m] < 0 {
			t.Errorf("M = %d: the output %.6f is below the distance", m, d)
		}
	}
	t.Logf("factor %.3f", e[5]/e[10])
	near(t, "factor", e[5]/e[10], 2.6, 0.05)
}

// In the flat plane the grid distance does not converge to the distance: the
// worst ratio is 1/cos(a/2) for the largest angle a between two neighbouring
// steps.
func TestDirections(t *testing.T) {
	for _, m := range []int{1, 2, 5} {
		var ang []float64
		for _, s := range Steps(m) {
			if a := math.Atan2(float64(s[1]), float64(s[0])); a >= 0 && a <= math.Pi/2 {
				ang = append(ang, a)
			}
		}
		worst := 0.0
		for _, a := range ang {
			next := math.Inf(1)
			for _, b := range ang {
				if b > a && b < next {
					next = b
				}
			}
			if !math.IsInf(next, 1) && next-a > worst {
				worst = next - a
			}
		}
		t.Logf("M = %d: largest gap %.4f rad, %.2f degrees, worst factor %.5f", m, worst, worst*180/math.Pi, 1/math.Cos(worst/2))
	}
	a := math.Atan(0.2)
	near(t, "factor for M = 5", 1/math.Cos(a/2), 1.00489, 5e-6)
	// a segment of slope 1/10 from (0, 0) to (10, 1) with steps (1, 0), (5, 1)
	for _, n := range []int{20, 100} {
		gr := Grid{H: 10 / float64(n), NX: n, NY: n / 10, M: 5}
		d, _ := gr.Distance(Euclid, [2]int{0, 0}, [2]int{n, n / 10})
		near(t, "flat grid", d, 5+math.Sqrt(26), 1e-9)
		t.Logf("flat grid %d: %.6f against %.6f, ratio %.6f", n, d, math.Sqrt(101), d/math.Sqrt(101))
	}
}

func TestLattice(t *testing.T) {
	c := math.Sqrt(2 / math.Sqrt(3))
	near(t, "side", c, 1.07457, 5e-6)
	a, b := Reduce(Point{c, 0}, Point{7*c + c/2, c * math.Sqrt(3) / 2})
	near(t, "shortest", math.Sqrt(dot(a, a)), 1.07457, 5e-6)
	near(t, "area", math.Abs(a[0]*b[1]-a[1]*b[0]), 1, 1e-12)
	a, b = Reduce(Point{1, 0}, Point{5, 1})
	near(t, "square", dot(a, a), 1, 1e-12)
	near(t, "square", dot(b, b), 1, 1e-12)
	// the lattice of the text
	a, b = Reduce(Point{4, 1}, Point{7, 4})
	if a != (Point{-1, 2}) || b != (Point{-4, -1}) || dot(a, a) != 5 || dot(a, b) != 2 || dot(b, b) != 17 {
		t.Errorf("(4, 1), (7, 4): %v %v", a, b)
	}
	rng := rand.New(rand.NewSource(1))
	for i := 0; i < 200; i++ {
		u := Point{rng.Float64()*4 - 2, rng.Float64()*4 - 2}
		v := Point{rng.Float64()*4 - 2, rng.Float64()*4 - 2}
		if math.Abs(u[0]*v[1]-u[1]*v[0]) < 0.2 {
			continue
		}
		a, b := Reduce(u, v)
		best := math.Inf(1)
		for m := -60; m <= 60; m++ {
			for n := -60; n <= 60; n++ {
				if m != 0 || n != 0 {
					w := Point{float64(m)*u[0] + float64(n)*v[0], float64(m)*u[1] + float64(n)*v[1]}
					best = math.Min(best, dot(w, w))
				}
			}
		}
		near(t, "|a|^2", dot(a, a), best, 1e-9)
		if s := dot(a, b); s < 0 || 2*s > dot(a, a)+1e-12 || dot(a, a) > dot(b, b)+1e-12 {
			t.Errorf("not reduced: %v %v", a, b)
		}
	}
}

// The metric of CP^n in the chart is ((1 + |w|^2)|v|^2 - |<w, v>|^2)/(1 +
// |w|^2)^2, with the determinant (1 + |w|^2)^(-2n-2).
func TestFubiniStudy(t *testing.T) {
	rng := rand.New(rand.NewSource(2))
	for n := 1; n <= 3; n++ {
		for s := 0; s < 20; s++ {
			w, v := make([]complex128, n), make([]complex128, n)
			x := make([]float64, 2*n)
			r, vv := 1.0, 0.0
			var wv complex128
			for j := range w {
				w[j] = complex(rng.NormFloat64(), rng.NormFloat64())
				v[j] = complex(rng.NormFloat64(), rng.NormFloat64())
				x[2*j], x[2*j+1] = real(v[j]), imag(v[j])
				r += real(w[j] * conj(w[j]))
				vv += real(v[j] * conj(v[j]))
				wv += conj(w[j]) * v[j]
			}
			g := FubiniStudy(w)
			q := 0.0
			for a := range x {
				for b := range x {
					q += g[a][b] * x[a] * x[b]
				}
			}
			near(t, "g(v, v)", q, (r*vv-real(wv*conj(wv)))/(r*r), 1e-9)
			near(t, "det", Det(g)*math.Pow(r, float64(2*n+2)), 1, 1e-6)
		}
	}
}

func TestProjectiveVolume(t *testing.T) {
	near(t, "vol S^3", SphereVolume(3), 2*math.Pi*math.Pi, 1e-9)
	near(t, "vol S^5", SphereVolume(5), math.Pow(math.Pi, 3), 1e-9)
	near(t, "pi^3", math.Pow(math.Pi, 3), 31.0063, 5e-5)
	near(t, "pi^2/2", math.Pi*math.Pi/2, 4.93480, 5e-6)
	for n, want := range map[int]float64{1: math.Pi, 2: math.Pi * math.Pi / 2} {
		got := ProjectiveVolume(n, 200000, 1)
		t.Logf("n = %d: %.4f against %.4f, %.2f percent", n, got, want, 100*(got/want-1))
		near(t, "volume of CP^n", got, want, 0.01*want)
	}
}

// Half of the Hopf map keeps the length of a horizontal vector.
func TestHopf(t *testing.T) {
	rng := rand.New(rand.NewSource(3))
	for s := 0; s < 50; s++ {
		z := [2]complex128{complex(rng.NormFloat64(), rng.NormFloat64()), complex(rng.NormFloat64(), rng.NormFloat64())}
		r := complex(math.Sqrt(real(z[0]*conj(z[0])+z[1]*conj(z[1]))), 0)
		z[0], z[1] = z[0]/r, z[1]/r
		a := complex(rng.NormFloat64(), rng.NormFloat64())
		v := [2]complex128{-conj(z[1]) * a, conj(z[0]) * a}
		const h = 1e-5
		p := Hopf(z[0]+h*v[0], z[1]+h*v[1])
		q := Hopf(z[0]-h*v[0], z[1]-h*v[1])
		d := 0.0
		for i := range p {
			d += (p[i] - q[i]) * (p[i] - q[i]) / (4 * h * h)
		}
		near(t, "|dH v|/|v|", math.Sqrt(d/real(a*conj(a))), 2, 1e-6)
	}
}

// The volume of a ball of H^3 of radius r is pi (sinh 2r - 2r).
func TestHyperbolicBall(t *testing.T) {
	for _, r := range []float64{0.5, 1, 2} {
		sum, n := 0.0, 20000
		for k := 0; k < n; k++ {
			s := math.Sinh((float64(k) + 0.5) * r / float64(n))
			sum += 4 * math.Pi * s * s * r / float64(n)
		}
		near(t, "ball", sum, math.Pi*(math.Sinh(2*r)-2*r), 1e-6)
		t.Logf("r = %g: %.4f against %.4f in R^3", r, sum, 4*math.Pi*r*r*r/3)
	}
	near(t, "ball of radius 1", math.Pi*(math.Sinh(2)-2), 5.1109, 5e-5)
	near(t, "ball in R^3", 4*math.Pi/3, 4.1888, 5e-5)
}

// The three models: the hyperboloid, the ball and the half-space.
func TestModels(t *testing.T) {
	rng := rand.New(rand.NewSource(4))
	kappa := func(p Point) Point {
		s := p[0]*p[0] + (p[1]+1)*(p[1]+1)
		return Point{2 * p[0] / s, 2*(p[1]+1)/s - 1}
	}
	sheet := func(p Point) [3]float64 {
		s := p[0]*p[0] + p[1]*p[1]
		return [3]float64{2 * p[0] / (1 - s), 2 * p[1] / (1 - s), (1 + s) / (1 - s)}
	}
	for i := 0; i < 200; i++ {
		r, a := rng.Float64()*0.9, rng.Float64()*2*math.Pi
		s, b := rng.Float64()*0.9, rng.Float64()*2*math.Pi
		p, q := Point{r * math.Cos(a), r * math.Sin(a)}, Point{s * math.Cos(b), s * math.Sin(b)}
		x, y := sheet(p), sheet(q)
		near(t, "on the sheet", x[0]*x[0]+x[1]*x[1]-x[2]*x[2], -1, 1e-9)
		ch := x[2]*y[2] - x[0]*y[0] - x[1]*y[1]
		near(t, "distance", HalfPlaneDistance(kappa(p), kappa(q)), math.Acosh(ch), 1e-6)
		v := Point{math.Cos(b), math.Sin(b)}
		const h = 1e-6
		u1, u2 := kappa(Point{p[0] + h*v[0], p[1] + h*v[1]}), kappa(Point{p[0] - h*v[0], p[1] - h*v[1]})
		w := Point{(u1[0] - u2[0]) / (2 * h), (u1[1] - u2[1]) / (2 * h)}
		near(t, "isometry", HalfPlaneNorm(kappa(p), w)/Metric(Ball).Norm(p, v), 1, 1e-6)
	}
}

// HalfPlaneNorm is the length of v at p in the half-plane.
func HalfPlaneNorm(p, v Point) float64 { return Metric(HalfPlane).Norm(p, v) }

// The graph of xy: E = 1 + y^2, F = xy, G = 1 + x^2.
func TestSaddle(t *testing.T) {
	g := func(p Point) (E, F, G float64) { return 1 + p[1]*p[1], p[0] * p[1], 1 + p[0]*p[0] }
	near(t, "density", Metric(g).Area(Point{0.3, 0.7}), math.Sqrt(1+0.09+0.49), 1e-12)
}

// The line v = 2u + 1 on the torus of revolution with the radii 2 and 0.8 and
// on the flat torus, for 0 <= u <= 2 pi.
func TestLineOnTorus(t *testing.T) {
	line := Curve(func(s float64) Point { return Point{s, 2*s + 1} }, 0, 2*math.Pi, 2000)
	near(t, "torus of revolution", Length(Revolution(2, 0.8), line, 1), 16.2517, 5e-5)
	near(t, "flat torus", Length(Euclid, line, 1), 14.0496, 5e-5)
}
