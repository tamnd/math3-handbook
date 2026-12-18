package flow

import (
	"math"
	"testing"
)

func norm(x []float64) float64 {
	s := 0.0
	for _, v := range x {
		s += v * v
	}
	return math.Sqrt(s)
}

func dist(x, y []float64) float64 {
	s := 0.0
	for i := range x {
		s += (x[i] - y[i]) * (x[i] - y[i])
	}
	return math.Sqrt(s)
}

// The flow of the rotation field about the z-axis is the rotation by t, it stays on S^2, and it obeys the group law.
func TestSphereRotation(t *testing.T) {
	Z := Rotation([]float64{0, 0, 1})
	p := []float64{0.6, 0, 0.8}
	q := Flow(Z, p, 1.3, 200)
	want := []float64{0.6 * math.Cos(1.3), 0.6 * math.Sin(1.3), 0.8}
	if d := dist(q, want); d > 1e-10 {
		t.Fatalf("rotation flow: error %g", d)
	}
	if e := math.Abs(norm(q) - 1); e > 1e-12 {
		t.Fatalf("rotation flow leaves S^2 by %g", e)
	}
	a := Flow(Z, Flow(Z, p, 0.7, 100), 0.6, 100)
	if d := dist(a, q); d > 1e-10 {
		t.Fatalf("group law: error %g", d)
	}
}

// The Hopf field has no zero on S^3, it is orthogonal to the point, and its curves are great circles of period 2 pi.
func TestHopf(t *testing.T) {
	p := []float64{0.5, 0.5, 0.5, 0.5}
	v := Hopf(p)
	dot := 0.0
	for i := range p {
		dot += p[i] * v[i]
	}
	if math.Abs(dot) > 1e-15 || math.Abs(norm(v)-1) > 1e-15 {
		t.Fatalf("Hopf field at p: %v", v)
	}
	q := Flow(Hopf, p, 2*math.Pi, 1000)
	if d := dist(p, q); d > 1e-9 {
		t.Fatalf("Hopf curve does not close: error %g", d)
	}
	if e := math.Abs(norm(Flow(Hopf, p, 1, 100)) - 1); e > 1e-12 {
		t.Fatalf("Hopf flow leaves S^3 by %g", e)
	}
}

// The flow of d/dtheta + alpha d/dphi on the torus moves the angles by (t, alpha t), and stays on the torus.
func TestTorus(t *testing.T) {
	a, b, alpha := 2.0, 0.75, math.Sqrt2
	X := Torus(a, b, alpha)
	p := TorusPoint(a, b, 0.3, 0.2)
	q := Flow(X, p, 2.0, 400)
	want := TorusPoint(a, b, 2.3, 0.2+2*alpha)
	if d := dist(q, want); d > 1e-8 {
		t.Fatalf("torus flow: error %g", d)
	}
}

// The bracket of d/dx and x d/dy is d/dy, and the rotation fields satisfy [L_x, L_y] = -L_z.
func TestBracket(t *testing.T) {
	X := func(x []float64) []float64 { return []float64{1, 0} }
	Y := func(x []float64) []float64 { return []float64{0, x[0]} }
	b := Bracket(X, Y, []float64{0.4, -1.2}, 1e-5)
	if dist(b, []float64{0, 1}) > 1e-9 {
		t.Fatalf("[d/dx, x d/dy] = %v, want (0, 1)", b)
	}
	Lx, Ly := Rotation([]float64{1, 0, 0}), Rotation([]float64{0, 1, 0})
	Lz := Rotation([]float64{0, 0, 1})
	p := []float64{0.3, -0.5, 0.7}
	b = Bracket(Lx, Ly, p, 1e-5)
	want := Lz(p)
	for i := range want {
		want[i] = -want[i]
	}
	if d := dist(b, want); d > 1e-9 {
		t.Fatalf("[Lx, Ly] = %v, want %v", b, want)
	}
}

// The gap of the four flows divided by t^2 tends to the bracket, with an error of order t.
func TestGap(t *testing.T) {
	Lx, Ly := Rotation([]float64{1, 0, 0}), Rotation([]float64{0, 1, 0})
	p := []float64{0.3, -0.5, 0.7}
	br := Bracket(Lx, Ly, p, 1e-5)
	prev := math.Inf(1)
	for _, s := range []float64{0.2, 0.1, 0.05, 0.025} {
		g := Gap(Lx, Ly, p, s, 50)
		for i := range g {
			g[i] /= s * s
		}
		e := dist(g, br)
		t.Logf("t = %5.3f: |gap/t^2 - [X, Y]| = %.6f", s, e)
		if e > 0.6*prev {
			t.Fatalf("the error %g at t = %g does not shrink like t", e, s)
		}
		prev = e
	}
	X := func(x []float64) []float64 { return []float64{1, 0} }
	Y := func(x []float64) []float64 { return []float64{0, x[0]} }
	g := Gap(X, Y, []float64{0, 0}, 0.3, 50)
	if dist(g, []float64{0, 0.09}) > 1e-12 {
		t.Fatalf("gap of d/dx and x d/dy at t = 0.3: %v, want (0, 0.09)", g)
	}
}

// The solution of x' = x^2 from x0 = 1 is 1/(1 - t), which leaves every bounded set before t = 1.
func TestEscape(t *testing.T) {
	X := func(x []float64) []float64 { return []float64{x[0] * x[0]} }
	for _, s := range []float64{0.5, 0.9, 0.99} {
		got := Flow(X, []float64{1}, s, 4000)[0]
		if e := math.Abs(got-1/(1-s)) / (1 / (1 - s)); e > 1e-6 {
			t.Fatalf("x(%g) = %g, want %g", s, got, 1/(1-s))
		}
	}
}

// Exercise exr:vff-compute. Halving the step of Step divides the error of the Hopf flow by about 16, the order 4
// of the method, and |Gap|/t^2 for L_x, L_y tends to |[L_x, L_y]| = |L_z| as t halves.
func TestOrder(t *testing.T) {
	p := []float64{0.5, 0.5, 0.5, 0.5}
	c, s := math.Cos(2), math.Sin(2)
	want := []float64{0.5*c - 0.5*s, 0.5*s + 0.5*c, 0.5*c - 0.5*s, 0.5*s + 0.5*c}
	errs := []float64{}
	for _, n := range []int{10, 20, 40} {
		errs = append(errs, dist(Flow(Hopf, p, 2, n), want))
	}
	if math.Abs(errs[0]-2.666e-5) > 1e-8 || math.Abs(errs[2]-1.042e-7) > 1e-10 {
		t.Fatalf("Hopf errors %v", errs)
	}
	for i := 0; i+1 < len(errs); i++ {
		if r := errs[i] / errs[i+1]; r < 15.9 || r > 16.1 {
			t.Fatalf("Hopf error ratio %g", r)
		}
	}
	Lx := Rotation([]float64{1, 0, 0})
	Ly := Rotation([]float64{0, 1, 0})
	q := []float64{0.3, -0.5, 0.7}
	lz := norm(Rotation([]float64{0, 0, 1})(q))
	wants := []float64{0.6712, 0.6292, 0.6067, 0.5950, 0.5891, 0.5861}
	ts := 0.2
	for i, w := range wants {
		r := norm(Gap(Lx, Ly, q, ts, 50)) / (ts * ts)
		if math.Abs(r-w) > 1e-4 {
			t.Fatalf("t=%g: |gap|/t^2 = %g, want %g", ts, r, w)
		}
		ts /= 2
		if i == len(wants)-1 && math.Abs(r-lz) > 0.004 {
			t.Fatalf("|gap|/t^2 = %g is far from |L_z| = %g", r, lz)
		}
	}
}
