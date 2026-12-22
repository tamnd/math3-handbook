package phaseflow

import (
	"fmt"
	"math"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s = %.12g, want %.12g within %g", name, got, want, tol)
	}
}

func TestLegendre(t *testing.T) {
	half := func(v float64) float64 { return v * v / 2 }
	id := func(v float64) float64 { return v }
	one := func(float64) float64 { return 1 }
	four := func(v float64) float64 { return v * v * v * v / 4 }
	cube := func(v float64) float64 { return v * v * v }
	sq3 := func(v float64) float64 { return 3 * v * v }
	for p := -20.0; p <= 20; p += 0.125 {
		v, g := Legendre(half, id, one, p)
		near(t, "p of p^2/2", v, p, 1e-12)
		near(t, "p^2/2", g, p*p/2, 1e-12*(1+p*p))
		v, g = Legendre(four, cube, sq3, p)
		near(t, "cube root", v, math.Cbrt(p), 1e-12)
		near(t, "3/4 |p|^(4/3)", g, 0.75*math.Pow(math.Abs(p), 4.0/3), 1e-12*(1+math.Abs(g)))
	}
	_, g := Legendre(four, cube, sq3, 8)
	near(t, "g(8)", g, 12, 1e-12)
	// f(v) = cosh v, with the transform p arsinh p - sqrt(1 + p^2)
	_, g = Legendre(math.Cosh, math.Sinh, math.Cosh, 2)
	near(t, "cosh", g, 2*math.Asinh(2)-math.Sqrt(5), 1e-12)
}

// The steps for v^3 = 10 from 0, as the text prints them.
func TestLegendreSteps(t *testing.T) {
	var at []float64
	cube := func(v float64) float64 { at = append(at, v); return v * v * v }
	v, g := Legendre(func(v float64) float64 { return v * v * v * v / 4 }, cube,
		func(v float64) float64 { return 3 * v * v }, 10)
	near(t, "v", v, 2.154434690032, 5e-13)
	near(t, "g(10)", g, 16.15826017524, 5e-12)
	at = at[len(at)-6:] // without the calls for the interval
	for i, w := range []float64{0, 2, 2.166667, 2.154504, 2.154434692} {
		near(t, "step", at[i], w, 5e-7)
	}
	near(t, "step 5", at[4], 2.154434692, 5e-10)
	t.Log(at)
}

// The remaining numbers of the text: the running Kepler orbit in polar
// coordinates, the damping factor, the areas and the model of the gas.
func TestNumbers(t *testing.T) {
	for _, r := range []float64{1, 18.0 / 7} {
		near(t, "Kepler H", 1.2*1.2/(2*r*r)-1/r, -0.28, 1e-12)
	}
	near(t, "18/7", 18.0/7, 2.571429, 5e-7)
	near(t, "exp(-1)", math.Exp(-1), 0.367879, 5e-7)
	near(t, "shrunk disk", math.Pi/4*math.Exp(-1), 0.288932, 5e-7)
	near(t, "2^100", math.Pow(2, 100), 1.27e30, 5e27)
	near(t, "years", math.Pow(2, 100)/(365.25*86400), 4.0e22, 5e20)
	near(t, "side of the square", 0.07*math.Sqrt2, 0.099, 5e-4)
}

func TestLegendre2(t *testing.T) {
	quart := Convex2{
		F:    func(v Point) float64 { s := v[0]*v[0] + v[1]*v[1]; return s * s / 4 },
		Grad: func(v Point) Point { s := v[0]*v[0] + v[1]*v[1]; return Point{s * v[0], s * v[1]} },
		Hess: func(v Point) (float64, float64, float64) {
			s := v[0]*v[0] + v[1]*v[1]
			return s + 2*v[0]*v[0], 2 * v[0] * v[1], s + 2*v[1]*v[1]
		},
	}
	form := Convex2{ // v.Mv/2 with M = (2 c; c 1), c = 1/2, of determinant 7/4
		F:    func(v Point) float64 { return v[0]*v[0] + v[0]*v[1]/2 + v[1]*v[1]/2 },
		Grad: func(v Point) Point { return Point{2*v[0] + v[1]/2, v[0]/2 + v[1]} },
		Hess: func(v Point) (float64, float64, float64) { return 2, 0.5, 1 },
	}
	for _, p := range []Point{{0, 0}, {1, 0}, {3, -4}, {-0.1, 0.2}, {10, 7}} {
		r := math.Hypot(p[0], p[1])
		_, g := Legendre2(quart, p)
		near(t, "|v|^4/4", g, 0.75*math.Pow(r, 4.0/3), 1e-12*(1+r*r))
		_, g = Legendre2(form, p)
		near(t, "form", g, (p[0]*p[0]-p[0]*p[1]+2*p[1]*p[1])/3.5, 1e-12*(1+r*r))
	}
}

func TestSeparatrix(t *testing.T) {
	// p = 2 cos(q/2) to the right and p = -2 cos(q/2) back, counterclockwise from below
	sep := func(s float64) Point {
		if s < 0.5 {
			q := -math.Pi + 4*math.Pi*s
			return Point{q, -2 * math.Cos(q/2)}
		}
		q := math.Pi - 4*math.Pi*(s-0.5)
		return Point{q, 2 * math.Cos(q/2)}
	}
	for s := 0.0; s <= 1; s += 1.0 / 64 {
		near(t, "H on the separatrix", Energy(sep(s)), 1, 1e-12)
	}
	_, a := PhaseArea(sep, func(z Point) Point { return z }, 40000, 0)
	near(t, "area of the separatrix", a, 16, 1e-6)
}

// Disk of the worked example and of the computing exercise.
var center, radius = Point{0, 1.4}, 0.5

func TestDisk(t *testing.T) {
	disk := Circle(center, radius)
	area := math.Pi * radius * radius
	near(t, "area", area, 0.785398, 5e-7)
	for _, tm := range []float64{0, 1.5, 3, 5, 10} {
		n := int(tm*100) + 1
		flow := Flow(Pendulum(0), tm, n)
		z, a := PhaseArea(disk, flow, 2000, 0)
		length, gap := 0.0, 0.0
		for i, p := range z {
			q := z[(i+1)%len(z)]
			d := math.Hypot(p[0]-q[0], p[1]-q[1])
			length += d
			gap = math.Max(gap, d)
		}
		near(t, "carried area", a, area, 1e-4)
		few, b := PhaseArea(disk, flow, 40, 0)
		more, c := PhaseArea(disk, flow, 40, 0.02)
		t.Log(fmt.Sprintf("t=%g area %.6f length %.3f gap %.4f; %d points %.6f; %d points %.6f",
			tm, a, length, gap, len(few), b, len(more), c))
		want := map[float64][2]float64{0: {0.785397, 3.14}, 1.5: {0.785397, 3.38}, 3: {0.785396, 5.42}, 5: {0.785394, 6.82}}
		if w, ok := want[tm]; ok {
			near(t, "table area", a, w[0], 5e-7)
			near(t, "table length", length, w[1], 5e-3)
		}
		if tm == 5 {
			near(t, "gap", gap, 0.008, 5e-4)
			near(t, "40 points", b, 0.7744, 5e-5)
			near(t, "refined", c, 0.7853, 5e-5)
			if len(more) != 500 {
				t.Errorf("refined points %d", len(more))
			}
		}
	}
	const c = 0.2
	for _, tm := range []float64{1.5, 3, 5} {
		_, a := PhaseArea(disk, Flow(Pendulum(c), tm, 400), 8000, 0)
		near(t, "damped area", a, area*math.Exp(-c*tm), 1e-6)
		t.Log(tm, a, math.Exp(-c*tm))
	}
}

func TestReturn(t *testing.T) {
	x, y := math.Sqrt2-1, math.Sqrt(3)-1
	for _, r := range []float64{0.1, 0.08, 0.07, 0.06, 0.05, 0.03, 0.01} {
		k := FirstReturn(x, y, r)
		if float64(k) > 1/(math.Pi*r*r) {
			t.Errorf("r = %g: return %d after the bound", r, k)
		}
		if r == 0.07 && k != 34 {
			t.Errorf("first return %d", k)
		}
		t.Log(r, k, 1/(math.Pi*r*r))
	}
}
