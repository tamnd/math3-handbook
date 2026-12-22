package quasilinear

import (
	"math"
	"testing"
)

// scherk is Scherk's solution over the square |x|, |y| < pi/2.
func scherk(x, y float64) float64 { return math.Log(math.Cos(y) / math.Cos(x)) }

func ring(h float64) func(x, y float64) float64 {
	return func(x, y float64) float64 {
		if math.Hypot(x, y) < 1.01 {
			return h
		}
		return 0
	}
}

func worst(m Mesh, u []float64, exact func(x, y float64) float64) float64 {
	e := 0.0
	for i, p := range m.P {
		e = max(e, math.Abs(u[i]-exact(p[0], p[1])))
	}
	return e
}

// The film between the rings 1 and 2 against the catenoid.
func TestCatenoid(t *testing.T) {
	for _, h := range []float64{0.5, 1} {
		c, ok := Catenoid(h, 2)
		if !ok {
			t.Fatalf("no film for h = %g", h)
		}
		exact := func(x, y float64) float64 {
			return c * (math.Acosh(2/c) - math.Acosh(max(1, math.Hypot(x, y)/c)))
		}
		var e [2]float64
		for i, m := range []int{16, 32} {
			mesh := Polar(1, 2, m, 4*m)
			u, _ := mesh.Solve(ring(h), Newton, 1e-11, 40)
			e[i] = worst(mesh, u, exact)
			t.Logf("h = %g, m = %d: error %.2e, pull %.5f, c %.5f", h, m, e[i], mesh.Pull(u, 4*m), c)
		}
		if e[1] > 5e-4 || e[0]/e[1] < 3 {
			t.Errorf("h = %g: errors %.2e", h, e)
		}
	}
	mesh := Polar(1, 2, 64, 256)
	c, _ := Catenoid(1, 2)
	u, _ := mesh.Solve(ring(1), Newton, 1e-11, 40)
	e := worst(mesh, u, func(x, y float64) float64 {
		return c * (math.Acosh(2/c) - math.Acosh(max(1, math.Hypot(x, y)/c)))
	})
	t.Logf("m = 64: error %.2e", e)
	if e > 1e-4 {
		t.Errorf("error %.2e", e)
	}
}

// Above the height arcosh 2 the discrete film has a jump at the inner ring, and
// its pull is that of a vertical wall.
func TestNoFilm(t *testing.T) {
	if _, ok := Catenoid(1.4, 2); ok {
		t.Error("a film of height 1.4")
	}
	for _, h := range []float64{0.5, 1, 1.2, 1.3, 1.4, 1.6} {
		for _, m := range []int{16, 32, 64} {
			k := 32
			mesh := Polar(1, 2, m, k)
			u, change := mesh.Solve(ring(h), Newton, 1e-9, 100)
			drop := h - u[k]
			c, ok := Catenoid(h, 2)
			t.Logf("h = %g, m = %d: %d steps, drop %.4f, slope %.2f, pull %.5f, c %.5f", h, m, len(change), drop, drop*float64(m), mesh.Pull(u, k), c)
			if !ok && m == 64 && drop < h-math.Acosh(2) {
				t.Errorf("h = %g: drop %.4f", h, drop)
			}
		}
	}
}

// Newton's method is quadratic, and frozen coefficients give a fixed factor.
func TestRates(t *testing.T) {
	mesh := Polar(0, 1, 32, 128)
	u, newton := mesh.Solve(scherk, Newton, 1e-12, 30)
	v, frozen := mesh.Solve(scherk, Frozen, 1e-12, 200)
	t.Logf("Scherk: error %.2e", worst(mesh, u, scherk))
	t.Logf("newton %.2e", newton)
	t.Logf("frozen %.2e", frozen)
	for i := range u {
		if math.Abs(u[i]-v[i]) > 1e-10 {
			t.Fatalf("the two methods differ by %.2e", u[i]-v[i])
		}
	}
	if e := worst(mesh, u, scherk); e > 1e-3 {
		t.Errorf("error %.2e", e)
	}
	if len(newton) > 7 {
		t.Errorf("%d steps of Newton", len(newton))
	}
	n := len(frozen)
	rate := frozen[n-2] / frozen[n-3]
	t.Logf("rate %.4f, bound %.4f", rate, math.Pow(math.Sin(1), 2))
	if rate > math.Pow(math.Sin(1), 2) {
		t.Errorf("rate %.4f", rate)
	}
}

// The area falls in each step with frozen coefficients, without halving.
func TestArea(t *testing.T) {
	mesh := Polar(1, 2, 16, 64)
	u := mesh.Start(ring(1.2))
	old := mesh.Area(u)
	for i := 0; i < 10; i++ {
		mesh.Step(u, Frozen)
		a := mesh.Area(u)
		t.Logf("step %d: %.6f", i+1, a)
		if a > old+1e-12 {
			t.Errorf("the area grows from %g to %g", old, a)
		}
		old = a
	}
}

// The outer radius is 3. Below the height arcosh 3 the slope at the inner ring
// settles on finer meshes, and above it a jump remains, so the slope doubles.
func TestCritical(t *testing.T) {
	for _, h := range []float64{1.5, 2} {
		var steep []float64
		for _, m := range []int{16, 32} {
			mesh := Polar(1, 3, m, 32)
			u, _ := mesh.Solve(ring(h), Newton, 1e-9, 100)
			steep = append(steep, (h-u[32])*float64(m)/2)
		}
		quotient := steep[1] / steep[0]
		t.Logf("h = %g: slopes %.2f, quotient %.2f", h, steep, quotient)
		if (quotient > math.Sqrt2) != (h > math.Acosh(3)) {
			t.Errorf("h = %g: quotient %.2f", h, quotient)
		}
	}
}
