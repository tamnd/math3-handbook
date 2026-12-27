package bessel

import (
	"math"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if !(math.Abs(got-want) <= tol) {
		t.Errorf("%s: got %.17g, want %.17g, error %.2g", name, got, want, got-want)
	}
}

// J and Y against the library of Go for integer orders.
func TestInteger(t *testing.T) {
	seen := map[string]int{}
	worst := 0.0
	for n := 0; n <= 40; n++ {
		for x := 0.3; x < 60; x += 0.37 {
			v, name := J(float64(n), x)
			seen[name]++
			e := math.Abs(v - math.Jn(n, x))
			worst = math.Max(worst, e)
			if e > 5e-14 {
				t.Errorf("J_%d(%g) by %s: error %.2g", n, x, name, e)
			}
			if w := math.Yn(n, x); math.Abs(Y(float64(n), x)-w) > 1e-12*(1+math.Abs(w)) {
				t.Errorf("Y_%d(%g) = %g, want %g", n, x, Y(float64(n), x), w)
			}
		}
	}
	t.Logf("methods %v, largest error of J %.2g", seen, worst)
	if len(seen) != 3 {
		t.Error("not all methods were used")
	}
}

// Values with 17 digits from a computation with 30 digits.
func TestReal(t *testing.T) {
	for _, p := range [][3]float64{
		{0.5, 14, 0.21124069716285923},
		{0.3, 9.5, -0.096219410133785796},
		{0.3, 16, -0.11281080338851265},
		{1.7, 12.25, -0.19836554339647266},
		{2.5, 14.1, -0.21081511325694931},
		{-0.4, 0.2, 1.6587195638626012},
		{-0.4, 11, -0.037543204360785942},
		{-0.75, 40, -0.11392468528972473},
		{7.25, 13, -0.23448211287515881},
		{20.5, 20, 0.13675258411710699},
		{33.3, 45, 0.027498842279237623},
		{50, 60, -0.13798273148535212},
		{50, 0.5, 2.5905580660785431e-95},
	} {
		near(t, "J", j(p[0], p[1]), p[2], 5e-14)
	}
	near(t, "K_0(2)", K(0, 2), 0.11389387274953344, 1e-15)
	near(t, "K_1/2(3)", K(0.5, 3), math.Sqrt(math.Pi/6)*math.Exp(-3), 1e-16)
}

// J_{nu+1} Y_nu - J_nu Y_{nu+1} = 2/(pi x) and I_{nu+1} K_nu + I_nu K_{nu+1} = 1/x.
func TestWronskian(t *testing.T) {
	for i := range 20 {
		x := 0.5 + 1.7*float64(i)
		for _, nu := range []float64{0, 0.3, 1, 2.5, 7.4} {
			a, b := j(nu+1, x)*Y(nu, x), j(nu, x)*Y(nu+1, x)
			near(t, "Wronskian", (a-b)*math.Pi*x/2, 1, 1e-11)
			near(t, "I and K", (I(nu+1, x)*K(nu, x)+I(nu, x)*K(nu+1, x))*x, 1, 1e-13)
		}
	}
}

func TestZeros(t *testing.T) {
	near(t, "j_{0,1}", Zero(0, 1), 2.4048255576957728, 1e-14)
	near(t, "j_{1,1}", Zero(1, 1), 3.8317059702075123, 1e-14)
	near(t, "j_{0,1000}", Zero(0, 1000), 3140.8072952250786, 2e-12)
	near(t, "j_{40,3}", Zero(40, 3), 56.658313455430063, 2e-13)
	for k, want := range []float64{5.1356223018406826, 8.4172441403998649, 11.619841172149059, 14.795951782351261, 17.959819494987826} {
		near(t, "zero of J_2", Zero(2, k+1), want, 5e-14)
	}
}

// Newton's method with McMahon's start finds the zero with the right number
// for the orders -0.9, -0.8, ..., 15 and k <= 40: the zero number k increases
// with the order, by less than 0.5 from one order to the next, and for the
// order 1/2 it is k pi.
func TestNewtonStart(t *testing.T) {
	most := 0
	for k := 1; k <= 40; k++ {
		last := 0.0
		if k > 1 {
			last = Zero(1, k-1) // below the zero number k of the order -0.9
		}
		for i := -9; i <= 150; i++ {
			nu := float64(i) / 10
			x, steps := Newton(nu, McMahon(nu, k))
			near(t, "J at the zero", j(nu, x), 0, 1e-13)
			if i == 5 {
				near(t, "k pi", x, float64(k)*math.Pi, 1e-13)
			}
			if x <= last || x-last > 0.5 && i > -9 {
				t.Errorf("order %g, number %d: %g after %g", nu, k, x, last)
			}
			last = x
			most = max(most, steps)
		}
	}
	t.Logf("at most %d steps", most)
	x, _ := Newton(20, McMahon(20, 1))
	near(t, "the wrong zero", x, Zero(20, 5), 1e-12)
}

func TestCoefficients(t *testing.T) {
	c := Coefficients(func(r float64) float64 { return 1 - r*r }, 0, 3)
	for k, want := range []float64{1.1080222612186387, -0.13977750529838308, 0.04547647068959996} {
		near(t, "coefficient", c[k], want, 1e-13)
		z := Zero(0, k+1)
		near(t, "coefficient", c[k], 8/(z*z*z*j(1, z)), 1e-13)
	}
}

// J_10(1) by the recurrence in both directions, as in the text.
func TestTen(t *testing.T) {
	near(t, "downward from 12", Miller(10, 1, 12), 2.6306151e-10, 1e-17)
	near(t, "downward from 16", Miller(10, 1, 16), 2.6306151236874532e-10, 1e-24)
	a, b := j(0, 1), j(1, 1)
	for k := 1.0; k < 10; k++ {
		a, b = b, 2*k*b-a
	}
	if math.Abs(b) < 1e-9 {
		t.Errorf("upward: %g", b)
	}
	t.Logf("upward: %g", b)
}
