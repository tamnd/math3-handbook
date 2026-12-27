package lagrangian

import (
	"math"
	"math/cmplx"
	"testing"
)

const tau = 2 * math.Pi

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s: got %.6f, want %.6f", name, got, want)
	}
}

func e(t float64) complex128 { return cmplx.Exp(complex(0, tau*t)) }

func TestTangentSpaces(t *testing.T) {
	c := func(x, y float64) complex128 { return complex(x, y) }
	maps := map[string]func([]float64) []complex128{
		"gradient": func(x []float64) []complex128 {
			return []complex128{c(x[0], 2*x[0]*x[1]), c(x[1], x[0]*x[0])}
		},
		"torus": func(x []float64) []complex128 {
			return []complex128{e(x[0]), 2 * e(x[1])}
		},
		"conormal": func(x []float64) []complex128 {
			u := e(x[0])
			return []complex128{c(2*real(u), x[1]*real(u)), c(2*imag(u), x[1]*imag(u))}
		},
		"whitney": func(x []float64) []complex128 {
			r, u := math.Cos(x[0]), e(x[1])
			w := c(1, math.Sin(x[0]))
			return []complex128{w * c(r*real(u), 0), w * c(r*imag(u), 0)}
		},
	}
	for name, f := range maps {
		for _, x := range [][]float64{{1, 2}, {0.3, -0.7}, {-0.2, 0.45}} {
			if d := Defect(f, x, 1e-4); d > 1e-6 {
				t.Errorf("%s at %v: defect %g", name, x, d)
			}
		}
	}
	bad := func(x []float64) []complex128 { return []complex128{c(x[0], x[1]), c(x[1], 0)} }
	near(t, "q2 dq1", Defect(bad, []float64{1, 2}, 1e-4), 1, 1e-6)
	near(t, "gradient, first plane", Omega([]complex128{c(1, 4)}, []complex128{c(0, 2)}), 2, 0)
	near(t, "gradient, second plane", Omega([]complex128{c(0, 2)}, []complex128{c(1, 0)}), -2, 0)
}

// The Klein bottle in S^2 x S^2: the pullback of the two area forms is zero.
func TestKleinBottle(t *testing.T) {
	pt := func(r, th, h float64) [3]float64 { return [3]float64{r * math.Cos(th), r * math.Sin(th), h} }
	f := func(rho, th float64) [2][3]float64 {
		h := math.Sqrt(1 - rho*rho)
		return [2][3]float64{pt(rho, th, h), pt(math.Sqrt(1-h*h/4), -2*th, h/2)}
	}
	det := func(a, b, c [3]float64) float64 {
		return a[0]*(b[1]*c[2]-b[2]*c[1]) - a[1]*(b[0]*c[2]-b[2]*c[0]) + a[2]*(b[0]*c[1]-b[1]*c[0])
	}
	const h = 1e-5
	for _, x := range [][2]float64{{0, 1}, {0.3, 2}, {-0.6, 0.4}, {0.9, 5}} {
		s := 0.0
		m, a, b := f(x[0], x[1]), f(x[0]+h, x[1]), f(x[0]-h, x[1])
		c, d := f(x[0], x[1]+h), f(x[0], x[1]-h)
		for i := 0; i < 2; i++ {
			var u, v [3]float64
			for k := 0; k < 3; k++ {
				u[k], v[k] = (a[i][k]-b[i][k])/(2*h), (c[i][k]-d[i][k])/(2*h)
			}
			s += det(m[i], u, v)
		}
		near(t, "klein", s, 0, 1e-8)
		p, q := f(-x[0], x[1]+math.Pi), m
		for i := 0; i < 2; i++ {
			for k := 0; k < 3; k++ {
				near(t, "glue", p[i][k], q[i][k], 1e-12)
			}
		}
	}
}

func TestLoops(t *testing.T) {
	r := complex(1/math.Sqrt(math.Pi), 0)
	eight := func(s float64) complex128 {
		return complex(math.Cos(tau*s), math.Cos(tau*s)*math.Sin(tau*s))
	}
	cases := []struct {
		name string
		f    func(float64) complex128
		area float64
		ind  int
	}{
		{"circle of T(1,1)", func(s float64) complex128 { return r * e(s) }, 1, 2},
		{"three times clockwise", func(s float64) complex128 { return e(-3 * s) }, -3 * math.Pi, -6},
		{"figure eight", eight, 0, 0},
		{"stretched eight", func(s float64) complex128 {
			z := eight(s)
			return complex(math.Exp(real(z)), imag(z))
		}, 0.853, 0},
	}
	for _, c := range cases {
		a, k := AreaAndIndex(Curve(c.f, 20000))
		near(t, c.name, a, c.area, 5e-4)
		if k != c.ind {
			t.Errorf("%s: index %d", c.name, k)
		}
	}
	lobe := 0.0
	const n = 20000
	for k := 0; k < n; k++ {
		a, b := eight(-0.25+0.5*float64(k)/n), eight(-0.25+0.5*float64(k+1)/n)
		lobe += imag(cmplx.Conj(a)*b) / 2
	}
	near(t, "right lobe", lobe, 2.0/3, 1e-6)
}

func TestTorusFrames(t *testing.T) {
	for _, m := range [][2]int{{1, 0}, {0, 1}, {1, -1}, {2, 3}} {
		k := IndexOfFrames(func(s float64) [2][2]complex128 {
			return [2][2]complex128{{1i * e(float64(m[0])*s), 0}, {0, 1i * e(float64(m[1])*s)}}
		}, 1000)
		if k != 2*(m[0]+m[1]) {
			t.Errorf("%v: index %d", m, k)
		}
	}
}

func TestPendulumImage(t *testing.T) {
	const n = 4000
	z, w := make([]complex128, n), make([]complex128, n)
	lo, hi := math.Inf(1), 0.0
	for k := range z {
		c := 1 + e(float64(k)/n)
		z[k], w[k] = Flow(c, 0, 10, 1000), Flow(c, 0.1, 10, 1000)
	}
	for k := range z {
		s := cmplx.Abs(z[(k+1)%n]-z[k]) * n / tau
		lo, hi = math.Min(lo, s), math.Max(hi, s)
	}
	a, i := AreaAndIndex(z)
	b, j := AreaAndIndex(w)
	t.Logf("area %.4f index %d; friction: area %.4f index %d; stretch %.3f to %.3f", a, i, b, j, lo, hi)
	near(t, "area", a, math.Pi, 1e-3)
	near(t, "area with friction", b, math.Pi*math.Exp(-1), 1e-3)
	if i != 2 || j != 2 {
		t.Error("index")
	}
}

func TestMidpoint(t *testing.T) {
	const eps, h = 0.008, 1e-5
	for _, x := range [][2]float64{{0.1, 0.2}, {0.7, 0.4}, {0.5, 0.9}} {
		a, b := Midpoint(Three, eps, x[0]+h, x[1])
		c, d := Midpoint(Three, eps, x[0]-h, x[1])
		p, q := Midpoint(Three, eps, x[0], x[1]+h)
		r, s := Midpoint(Three, eps, x[0], x[1]-h)
		near(t, "determinant", ((a-c)*(q-s)-(b-d)*(p-r))/(4*h*h), 1, 1e-6)
	}
	fixed := [][2]float64{{0, 0}, {1.0 / 3, 1.0 / 3}, {2.0 / 3, 2.0 / 3}, {0.5, 0}, {0, 0.5}, {0.5, 0.5}}
	values := []float64{3, -1.5, -1.5, -1, -1, -1}
	for i, x := range fixed {
		Q, P := Midpoint(Three, eps, x[0], x[1])
		near(t, "fixed point", math.Hypot(Q-x[0], P-x[1]), 0, 1e-12)
		v, _, _ := Three(x[0], x[1])
		near(t, "value", v, values[i], 1e-12)
	}
	// Away from the six points the map moves each point.
	const n = 150
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			q, p := float64(i)/n, float64(j)/n
			far := true
			for _, x := range fixed {
				d := math.Hypot(math.Remainder(q-x[0], 1), math.Remainder(p-x[1], 1))
				far = far && d > 0.02
			}
			Q, P := Midpoint(Three, eps, q, p)
			if far && math.Hypot(Q-q, P-p) < 1e-3 {
				t.Errorf("no motion at %g %g", q, p)
			}
		}
	}
	// The shear and the rotation in the coordinates of the midpoint.
	near(t, "rotation", imag(cmplx.Exp(0.2i)*(1+2i))-2, 2*math.Tan(0.1)*real((cmplx.Exp(0.2i)+1)*(1+2i)/2), 1e-12)
}

func TestNeighborhood(t *testing.T) {
	const a = 1.5
	f := func(x []float64) complex128 {
		return complex(math.Sqrt((a+x[1])/math.Pi), 0) * e(-x[0])
	}
	const h = 1e-5
	for _, x := range [][2]float64{{0.2, 0}, {0.6, -1}, {0.9, 2}} {
		u := (f([]float64{x[0] + h, x[1]}) - f([]float64{x[0] - h, x[1]})) / (2 * h)
		v := (f([]float64{x[0], x[1] + h}) - f([]float64{x[0], x[1] - h})) / (2 * h)
		near(t, "dt ^ dp", imag(cmplx.Conj(u)*v), 1, 1e-6)
	}
}
