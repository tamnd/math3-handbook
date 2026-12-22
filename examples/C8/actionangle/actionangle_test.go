package actionangle

import (
	"math"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.IsNaN(got) || math.Abs(got-want) > tol {
		t.Errorf("%s = %.12g, want %.12g within %g", name, got, want, tol)
	}
}

// TestK checks the example of the pendulum with the amplitude pi/2.
func TestK(t *testing.T) {
	k, n := K(math.Sqrt(0.5))
	near(t, "K(1/sqrt 2)", k, 1.854075, 5e-7)
	near(t, "4K(1/sqrt 2)", 4*k, 7.416299, 5e-7)
	if n > 5 {
		t.Errorf("K took %d steps, want at most 5", n)
	}
	am, gm := 1.0, math.Sqrt(0.5)
	for _, want := range []float64{1.570796, 1.840302, 1.854049, 1.854075} {
		near(t, "pi/(2a)", math.Pi/(2*am), want, 5e-7)
		am, gm = (am+gm)/2, math.Sqrt(am*gm)
	}
	k, _ = K(0)
	near(t, "K(0)", k, math.Pi/2, 1e-15)
	// The table of the means.
	a, b := 1.0, math.Sqrt(0.5)
	want := [][2]float64{{1, 0.7071067812}, {0.8535533906, 0.8408964153}, {0.8472249029, 0.8472012667}, {0.8472130848, 0.8472130848}}
	for i, w := range want {
		near(t, "a", a, w[0], 5e-11)
		near(t, "b", b, w[1], 5e-11)
		if i == 2 {
			near(t, "pi/2a", math.Pi/(2*a), 1.854049, 5e-7)
		}
		a, b = (a+b)/2, math.Sqrt(a*b)
	}
	// The defining integral, for several moduli.
	for _, x := range []float64{0.1, 0.5, 0.9, 0.99} {
		sum, n := 0.0, 4000
		for j := 0; j < n; j++ {
			s := math.Sin((float64(j) + 0.5) * math.Pi / float64(n))
			sum += 1 / math.Sqrt(1-x*x*s*s)
		}
		k, _ := K(x)
		near(t, "K", k, sum/float64(n)*math.Pi/2, 1e-12)
	}
}

// TestOscillator checks I = E/nu for p^2/2 + nu^2 q^2/2.
func TestOscillator(t *testing.T) {
	for _, nu := range []float64{0.5, 1, math.Sqrt2, 3} {
		for _, e := range []float64{0.1, 1, 7} {
			a := math.Sqrt(2*e) / nu
			u := func(q float64) float64 { return nu * nu * q * q / 2 }
			near(t, "I", Action(u, 1, e, -a, a, 32), e/nu, 1e-12)
			near(t, "T", Period(u, 1, e, -a, a, 32), 2*math.Pi/nu, 1e-10)
		}
	}
}

// TestPendulum checks the table of actions and periods, and T = 2 pi dI/dE.
func TestPendulum(t *testing.T) {
	u := func(q float64) float64 { return -math.Cos(q) }
	act := func(e float64) float64 { return PendulumAction(e, 64) }
	for _, r := range [][3]float64{{-0.9, 0.100637, 6.364014}, {-0.5, 0.517316, 6.743001}, {0, 1.078705, 7.416299}, {0.5, 1.711048, 8.626063}, {0.9, 2.330173, 11.633349}} {
		e, amp := r[0], math.Acos(-r[0])
		near(t, "I", act(e), r[1], 5e-7)
		per := Period(u, 1, e, -amp, amp, 64)
		near(t, "T by quadrature", per, r[2], 5e-7)
		k, _ := K(math.Sqrt((1 + e) / 2))
		near(t, "T by K", 4*k, per, 1e-11)
		near(t, "2 pi dI/dE", PeriodFromAction(act, e, 1e-4), r[2], 5e-7)
		near(t, "I with 16 nodes", PendulumAction(e, 16), act(e), 1e-11)
		// I = (8/pi) times the integral of x^2 cos^2 u/sqrt(1 - x^2 sin^2 u).
		x2, sum, n := (1+e)/2, 0.0, 400
		for j := 0; j < n; j++ {
			s, c := math.Sincos((float64(j) + 0.5) * math.Pi / 2 / float64(n))
			sum += x2 * c * c / math.Sqrt(1-x2*s*s)
		}
		near(t, "I by the modulus", 4*sum/float64(n), act(e), 1e-11)
	}
}

// TestSeparatrix checks the area 16, the action 8/pi and the jump to 4/pi.
func TestSeparatrix(t *testing.T) {
	i := PendulumAction(1, 2000)
	near(t, "area", 2*math.Pi*i, 16, 1e-5)
	near(t, "8/pi", 8/math.Pi, 2.546479, 5e-7)
	near(t, "I(1)", i, 2.546479, 1e-6)
	near(t, "rotation", PendulumAction(1+1e-10, 20000), 4/math.Pi, 1e-7)
	near(t, "4/pi", 4/math.Pi, 1.273240, 5e-7)
	// Rotations: T = 2 x K(x) with x = sqrt(2/(1+E)).
	x := math.Sqrt(2 / 2.5)
	k, _ := K(x)
	act := func(e float64) float64 { return PendulumAction(e, 200) }
	near(t, "I(1.5)", act(1.5), 1.677610, 5e-7)
	near(t, "T(1.5)", 2*x*k, 4.037812, 5e-7)
	near(t, "2 pi dI/dE", PeriodFromAction(act, 1.5, 1e-4), 2*x*k, 1e-6)
}

// TestCentral checks the radial action of the running orbit and of the
// rosette, and the two frequencies of the rosette.
func TestCentral(t *testing.T) {
	kep := func(r float64) float64 { return -1/r + 0.72/(r*r) }
	near(t, "I_r, running orbit", Action(kep, 1, -0.28, 1, 18.0/7, 40), 0.136306, 5e-7)
	near(t, "formula", 1/math.Sqrt(0.56)-1.2, 0.136306, 5e-7)
	near(t, "Lambda", 1/math.Sqrt(0.56), 1.336306, 5e-7)
	near(t, "nu", math.Pow(0.56, 1.5), 0.419066, 5e-7)

	ros := func(r float64) float64 { return -1/r - 0.05/(r*r) + 0.72/(r*r) }
	ir := Action(ros, 1, -0.33, 1, 67.0/33, 40)
	near(t, "I_r, rosette", ir, 0.073331, 5e-7)
	near(t, "formula", 1/math.Sqrt(0.66)-math.Sqrt(1.34), ir, 1e-12)
	per := Period(ros, 1, -0.33, 1, 67.0/33, 40)
	near(t, "T_r", per, 11.718283, 5e-7)
	near(t, "nu_r", 2*math.Pi/per, 0.536187, 5e-7)
	ratio := math.Sqrt(72.0 / 67)
	near(t, "ratio", ratio, 1.036642, 5e-7)
	near(t, "nu_theta", ratio*2*math.Pi/per, 0.555834, 5e-7)
	// The frequencies from H = -1/(2 (I_r + sqrt(M^2 - 0.1))^2).
	h := func(i, m float64) float64 { g := i + math.Sqrt(m*m-0.1); return -1 / (2 * g * g) }
	const d = 1e-5
	near(t, "dH/dI_r", (h(ir+d, 1.2)-h(ir-d, 1.2))/(2*d), 2*math.Pi/per, 1e-8)
	near(t, "dH/dM", (h(ir, 1.2+d)-h(ir, 1.2-d))/(2*d), ratio*2*math.Pi/per, 1e-8)
}

// TestStep checks the solution of the exercise on the period: the errors of
// the difference quotient with 64 nodes for three steps, at E = 0.
func TestStep(t *testing.T) {
	k, n := K(math.Sqrt(0.5))
	near(t, "K", k, 1.854075, 5e-7)
	near(t, "4K", 4*k, 7.416299, 5e-7)
	if n < 3 || n > 5 {
		t.Errorf("steps of the means: %d", n)
	}
	act := func(e float64) float64 { return PendulumAction(e, 64) }
	for _, r := range [][2]float64{{1e-2, 3.1e-5}, {1e-3, 3.1e-7}, {1e-4, 3.1e-9}} {
		err := PeriodFromAction(act, 0, r[0]) - 4*k
		near(t, "relative size of the error", err/r[1], 1, 0.016)
	}
}
