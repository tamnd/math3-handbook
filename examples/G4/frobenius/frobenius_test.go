package frobenius

import (
	"math"
	"testing"

	"github.com/tamnd/math3-handbook/examples/G4/forms"
)

// Coordinates x, y, z on R^3 are the variables 0, 1, 2; the masks 1, 2, 4 are dx, dy, dz.
var (
	x, y, z = forms.Var(0), forms.Var(1), forms.Var(2)
	one     = forms.Const(1)
	zero    = forms.Poly{}
)

// The contact form dz - y dx has theta ∧ d theta = dx∧dy∧dz, so ker theta is not involutive; dz is involutive.
func TestContactForm(t *testing.T) {
	theta := forms.NewForm(3, 1).Plus(4, one).Plus(1, y.Scale(-1))
	want := forms.NewForm(3, 3).Plus(7, one)
	if got := ThetaDTheta(theta); !got.Equal(want) {
		t.Fatalf("theta ∧ d theta = %v, want %v", got, want)
	}
	if FormInvolutive(theta) {
		t.Fatal("the contact plane field passed the test")
	}
	if !FormInvolutive(forms.NewForm(3, 1).Plus(4, one)) {
		t.Fatal("ker dz failed the test")
	}
}

// The contact planes are spanned by X = d/dx + y d/dz and Y = d/dy; their bracket is -d/dz, outside the planes.
// The planes orthogonal to the radial field, spanned by (-y, x, 0) and (-z, 0, x), are involutive.
func TestFieldTest(t *testing.T) {
	X := PField{one, zero, y}
	Y := PField{zero, one, zero}
	B := Bracket(X, Y)
	if !(len(B[0]) == 0 && len(B[1]) == 0 && B[2].Equal(forms.Const(-1))) {
		t.Fatalf("[X, Y] = %v", B)
	}
	if FieldsInvolutive(X, Y) {
		t.Fatal("the contact fields passed the test")
	}
	R1 := PField{y.Scale(-1), x, zero}
	R2 := PField{z.Scale(-1), zero, x}
	if !FieldsInvolutive(R1, R2) {
		t.Fatal("the sphere fields failed the test")
	}
}

// The plane field du = y u dx + x u dy is involutive: theta = du - yu dx - xu dy has theta ∧ d theta = 0,
// which is the compatibility condition f_y + f_u g = g_x + g_u f of @prop:frb-total-equation.
func TestTotalEquationForm(t *testing.T) {
	u := z
	theta := forms.NewForm(3, 1).Plus(4, one).Plus(1, y.Mul(u).Scale(-1)).Plus(2, x.Mul(u).Scale(-1))
	if !FormInvolutive(theta) {
		t.Fatalf("theta ∧ d theta = %v", ThetaDTheta(theta))
	}
}

// The four parking moves end at t^2 [D, S] + O(t^3); gap/t^2 tends to the sideways field with an error O(t).
func TestPark(t *testing.T) {
	p := []float64{0.3, -0.2, 0.7}
	prev := math.Inf(1)
	for _, s := range []float64{0.1, 0.05, 0.025} {
		g, w := Park(p, s), Sideways(p)
		e := math.Hypot(g[0]/(s*s)-w[0], g[1]/(s*s)-w[1])
		if math.Abs(g[2]) > 1e-15 || e > 2*s || e > prev {
			t.Fatalf("t = %v: gap %v, error %v", s, g, e)
		}
		prev = e
	}
	g := Park([]float64{0, 0, 0}, 0.5)
	if math.Abs(g[0]-0.5*(1-math.Cos(0.5))) > 1e-15 || math.Abs(g[1]+0.5*math.Sin(0.5)) > 1e-15 {
		t.Fatalf("gap from 0: %v", g)
	}
}

// For the involutive field the two orders agree with e^{ab}; for the contact field z_x = y, z_y = 0 they differ
// by ab, the failure of the path to close.
func TestSurface(t *testing.T) {
	f := func(x, y, u float64) float64 { return y * u }
	g := func(x, y, u float64) float64 { return x * u }
	a, b := 1.0, 0.5
	u1, u2 := SolveXY(f, g, 1, a, b, 200), SolveYX(f, g, 1, a, b, 200)
	if math.Abs(u1-math.Exp(a*b)) > 1e-10 || math.Abs(u2-math.Exp(a*b)) > 1e-10 {
		t.Fatalf("u(1, 0.5) = %v and %v, want %v", u1, u2, math.Exp(a*b))
	}
	cf := func(x, y, u float64) float64 { return y }
	cg := func(x, y, u float64) float64 { return 0 }
	z1, z2 := SolveXY(cf, cg, 0, a, b, 200), SolveYX(cf, cg, 0, a, b, 200)
	if math.Abs(z1) > 1e-12 || math.Abs(z2-a*b) > 1e-12 {
		t.Fatalf("contact: %v and %v, want 0 and %v", z1, z2, a*b)
	}
}
