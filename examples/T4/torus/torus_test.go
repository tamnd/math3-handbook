package torus

import (
	"math"
	"math/cmplx"
	"strings"
	"testing"

	"github.com/tamnd/math3-handbook/examples/N5/elliptic"
)

var (
	c37a    = Curve{0, 0, 1, -1, 0} // y^2 + y = x^3 - x, conductor 37
	cSquare = Curve{0, 0, 0, -1, 0} // y^2 = x^3 - x
	cMinus2 = Curve{0, 0, 0, 0, -2} // y^2 = x^3 - 2
)

func near(t *testing.T, name string, got, want complex128, tol float64) {
	t.Helper()
	if cmplx.Abs(got-want) > tol*(1+cmplx.Abs(want)) {
		t.Errorf("%s = %v, want %v", name, got, want)
	}
}

func TestInvariants(t *testing.T) {
	g2, g3, disc := c37a.Invariants()
	if g2 != 4 || g3 != -1 || disc != 37 {
		t.Errorf("37a: g2, g3, disc = %v, %v, %v, want 4, -1, 37", g2, g3, disc)
	}
	g2, g3, disc = cMinus2.Invariants()
	if g2 != 0 || g3 != 8 || disc != -1728 {
		t.Errorf("x^3 - 2: g2, g3, disc = %v, %v, %v", g2, g3, disc)
	}
}

func TestRealPeriod37a(t *testing.T) {
	om, err := c37a.RealPeriod()
	if err != nil || math.Abs(om-5.986917292463919) > 1e-13 {
		t.Errorf("real period of 37a = %v, %v, want 5.98691729246392", om, err)
	}
	w1, w2, _ := c37a.Periods()
	near(t, "w1", w1, 2.9934586462319596, 1e-14)
	near(t, "w2", w2, 2.4513893819867901i, 1e-14)
}

func TestPeriodsBig(t *testing.T) {
	w1, _, w2im, err := PeriodsBig(0, 0, 1, -1, 0, 128)
	if err != nil {
		t.Fatal(err)
	}
	w1.Add(w1, w1)
	om := w1.Text('f', 25)
	if !strings.HasPrefix(om, "5.98691729246391925966") {
		t.Errorf("real period of 37a = %s", om)
	}
	if s := w2im.Text('f', 25); !strings.HasPrefix(s, "2.45138938198679006085") {
		t.Errorf("imaginary period of 37a = %s", s)
	}
	w1, w2re, w2im, _ := PeriodsBig(0, 0, 0, 0, -2, 128)
	if s := w1.Text('f', 25); !strings.HasPrefix(s, "2.16368174901375100947") {
		t.Errorf("w1 of y^2 = x^3 - 2 = %s", s)
	}
	if s := w2re.Text('f', 25); !strings.HasPrefix(s, "1.08184087450687550473") {
		t.Errorf("Re w2 of y^2 = x^3 - 2 = %s", s)
	}
	if s := w2im.Text('f', 25); !strings.HasPrefix(s, "1.87380336035065415374") {
		t.Errorf("Im w2 of y^2 = x^3 - 2 = %s", s)
	}
}

func TestSquareLattice(t *testing.T) {
	g2, g3 := LatticeInvariants(1, 1i)
	near(t, "g3(Z + Zi)", g3, 0, 1e-12)
	near(t, "g2(Z + Zi)", g2, 189.07272012923385, 1e-13)
	w1, w2, _ := cSquare.Periods()
	near(t, "w1 of x^3 - x", w1, 2.6220575542921198, 1e-14)
	near(t, "w2 of x^3 - x", w2, 2.6220575542921198i, 1e-14)
}

// The lattice found by the AGM has the invariants of the curve.
func TestRoundTrip(t *testing.T) {
	for _, c := range []Curve{c37a, cSquare, cMinus2, {1, -1, 1, -2, 3}, {0, 1, 0, 5, -7}} {
		g2, g3, _ := c.Invariants()
		w1, w2, err := c.Periods()
		if err != nil {
			t.Fatal(err)
		}
		G2, G3 := LatticeInvariants(w1, w2)
		near(t, "g2", G2, complex(g2, 0), 1e-11)
		near(t, "g3", G3, complex(g3, 0), 1e-11)
	}
}

// The q-series agree with the lattice sums of N5.
func TestAgainstN5(t *testing.T) {
	w1, w2, _ := c37a.Periods()
	g2, g3 := LatticeInvariants(w1, w2)
	L := elliptic.Lattice{W1: w1, W2: w2}
	g4, b4 := L.G(4, 300)
	g6, b6 := L.G(6, 300)
	if cmplx.Abs(60*g4-g2) > 60*b4 || cmplx.Abs(140*g6-g3) > 140*b6 {
		t.Errorf("lattice sums %v, %v, q-series %v, %v", 60*g4, 140*g6, g2, g3)
	}
	z := complex(0.4, 0.3)
	p, dp := Wp(z, w1, w2, g2, g3)
	q, dq, ep, ed, err := L.Wp(z, 300)
	if err != nil || cmplx.Abs(p-q) > ep+1e-12 || cmplx.Abs(dp-dq) > ed+1e-12 {
		t.Errorf("Wp = %v, %v, N5 gives %v, %v", p, dp, q, dq)
	}
}

func TestWp(t *testing.T) {
	w1, w2, _ := c37a.Periods()
	g2, g3 := complex(4, 0), complex(-1, 0)
	for _, z := range []complex128{0.3, 0.7 + 0.2i, 1.9 - 1.1i, 5 + 7i} {
		p, dp := Wp(z, w1, w2, g2, g3)
		near(t, "differential equation", dp*dp, 4*p*p*p-g2*p-g3, 1e-10)
	}
	// wp at the half periods gives the roots of 4x^3 - 4x + 1.
	for _, h := range []complex128{w1 / 2, (w1 + w2) / 2, w2 / 2} {
		p, _ := Wp(h, w1, w2, g2, g3)
		near(t, "4e^3 - 4e + 1", 4*p*p*p-4*p+1, 0, 1e-11)
	}
	p, _ := Wp(w1/2, w1, w2, g2, g3)
	near(t, "e1", p, 0.8375654352833230, 1e-14)
	// Periodicity and the shift by a half period.
	a, _ := Wp(0.3+0.1i, w1, w2, g2, g3)
	b, _ := Wp(0.3+0.1i+2*w1-3*w2, w1, w2, g2, g3)
	near(t, "periodicity", a, b, 1e-12)
}

func TestLog(t *testing.T) {
	// P = (0, 0) lies on the oval, 2P = (1, 0) on the branch.
	z, err := c37a.Log(0, 0)
	if err != nil {
		t.Fatal(err)
	}
	w1, w2, _ := c37a.Periods()
	near(t, "z(P)", z, w2/2+0.9295927152853957, 1e-13)
	z2, _ := c37a.Log(1, 0)
	near(t, "z(2P)", z2, 1.8591854305707913, 1e-13)
	// z(2P) = 2 z(P) mod the lattice.
	d := z2 - 2*z + w2
	near(t, "2 z(P) - z(2P)", d, 0, 1e-12)
	// Round trips through Point, on both components and both signs of y.
	for _, pt := range [][2]float64{{0, 0}, {0, -1}, {1, 0}, {1, -1}, {2, 2}, {-1, -1}, {6, 14}} {
		z, err := c37a.Log(pt[0], pt[1])
		if err != nil {
			t.Fatal(pt, err)
		}
		x, y, _ := c37a.Point(z)
		near(t, "x", x, complex(pt[0], 0), 1e-9)
		near(t, "y", y, complex(pt[1], 0), 1e-9)
	}
	// A rhombic lattice: one component.
	z, _ = cMinus2.Log(3, 5)
	x, y, _ := cMinus2.Point(z)
	near(t, "x on x^3 - 2", x, 3, 1e-9)
	near(t, "y on x^3 - 2", y, 5, 1e-9)
	if _, err := c37a.Log(0, 1); err != ErrNotOnCurve {
		t.Errorf("Log(0, 1) gave %v, want ErrNotOnCurve", err)
	}
	_ = w1
}
