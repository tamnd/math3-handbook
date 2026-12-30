package archimedes

import (
	"math"
	"math/big"
	"testing"
)

func near(x, y, tol float64) bool { return math.Abs(x-y) <= tol }

func TestDoubling(t *testing.T) {
	ps := Doubling(4)
	if len(ps) != 5 || ps[4].N != 96 {
		t.Fatalf("Doubling(4) has %d lines, last n = %d", len(ps), ps[len(ps)-1].N)
	}
	for _, p := range ps {
		o, i := Exact(p.N)
		if !near(p.Outer, o, 1e-12) || !near(p.Inner, i, 1e-12) {
			t.Errorf("n = %d: doubling %v, %v; exact %v, %v", p.N, p.Outer, p.Inner, o, i)
		}
		t.Logf("n = %2d  P = %.6f  p = %.6f", p.N, p.Outer, p.Inner)
	}
	// The values of Exercise 7, to six decimals.
	if math.Round(ps[4].Outer*1e6) != 3142715 || math.Round(ps[4].Inner*1e6) != 3141032 {
		t.Errorf("P_96 = %.7f, p_96 = %.7f", ps[4].Outer, ps[4].Inner)
	}
	// The exact values for n = 12 in the worked example.
	if !near(ps[1].Outer, 12*(2-math.Sqrt(3)), 1e-12) || !near(ps[1].Inner, 3*(math.Sqrt(6)-math.Sqrt(2)), 1e-12) {
		t.Error("n = 12 does not match 12(2 - sqrt 3) and 3(sqrt 6 - sqrt 2)")
	}
}

func TestSqrt3(t *testing.T) {
	// 265/153 < sqrt 3 < 1351/780, by squaring.
	if 265*265 >= 3*153*153 || 1351*1351 <= 3*780*780 {
		t.Error("the bounds of sqrt 3 fail")
	}
	if 3*153*153-265*265 != 2 || 1351*1351-3*780*780 != 1 {
		t.Error("the defects are not 2 and 1")
	}
}

func TestChains(t *testing.T) {
	if err := CheckOuter(Outer()); err != nil {
		t.Error(err)
	}
	if err := CheckInner(Inner()); err != nil {
		t.Error(err)
	}
	// Each bound lies on the right side of the exact value.
	for k := 0; k < 5; k++ {
		x := math.Pi / 6 / float64(int(1)<<k)
		oc, _ := Outer()[k].Cot.Float64()
		ic, _ := Inner()[k].Cot.Float64()
		ie, _ := Inner()[k].Csc.Float64()
		if oc > 1/math.Tan(x) || ic < 1/math.Tan(x) || ie < 1/math.Sin(x) {
			t.Errorf("line %d is on the wrong side", k)
		}
	}
	// The rescalings of the text are exact: 5924 3/4 : 780 = 1823 : 240 and 3661 9/11 : 240 = 1007 : 66.
	if big.NewRat(23699, 4*780).Cmp(big.NewRat(1823, 240)) != 0 || big.NewRat(40280, 11*240).Cmp(big.NewRat(1007, 66)) != 0 {
		t.Error("a rescaling is not exact")
	}
	// A wrong chain is caught.
	bad := Outer()
	bad[1] = Step{big.NewRat(572, 153), bad[1].Csc}
	if CheckOuter(bad) == nil {
		t.Error("CheckOuter accepts 572")
	}
}

func TestPiBounds(t *testing.T) {
	upper, lower := Bounds(4)
	if upper.Cmp(big.NewRat(14688*2, 9347)) != 0 || lower.Cmp(big.NewRat(6336*4, 8069)) != 0 {
		t.Errorf("bounds for 96 sides are %v and %v", upper, lower)
	}
	if upper.Cmp(big.NewRat(22, 7)) >= 0 || lower.Cmp(big.NewRat(223, 71)) <= 0 {
		t.Errorf("the bounds do not give 223/71 < pi < 22/7: %v, %v", lower, upper)
	}
	// The margins: 7 * 14688 = 102816 against 22 * 4673 1/2 = 102817, and 71 * 6336 = 449856 against
	// 223 * 2017 1/4 = 449846 3/4.
	if 7*14688 != 102816 || 22*9347 != 2*102817 || 71*6336 != 449856 || 223*8069 != 4*449846+3 {
		t.Error("the margins are wrong")
	}
	for k := 0; k < 5; k++ {
		u, l := Bounds(k)
		uf, _ := u.Float64()
		lf, _ := l.Float64()
		o, i := Exact(6 << k)
		if uf < o-1e-12 || lf > i+1e-12 {
			t.Errorf("k = %d: the rational bounds %v, %v do not enclose %v, %v", k, uf, lf, o, i)
		}
		t.Logf("n = %2d  upper %.6f  lower %.6f", 6<<k, uf, lf)
	}
}

func TestProp23(t *testing.T) {
	for _, a := range []*big.Rat{big.NewRat(1, 1), big.NewRat(7, 5), big.NewRat(3, 1)} {
		want := new(big.Rat).Mul(a, big.NewRat(4, 3))
		for n := 0; n <= 10; n++ {
			if got := Prop23(a, n); got.Cmp(want) != 0 {
				t.Errorf("Prop23(%v, %d) = %v, want %v", a, n, got, want)
			}
		}
	}
	// a + a/4 + a/16 + a/48 = 4a/3 for a = 48: 48 + 12 + 3 + 1 = 64.
	if Prop23(big.NewRat(48, 1), 2).Cmp(big.NewRat(64, 1)) != 0 {
		t.Error("48 + 12 + 3 + 1 is not 64")
	}
}

func TestParabola(t *testing.T) {
	one := big.NewRat(1, 1)
	m1 := big.NewRat(-1, 1)
	if Triangle(m1, one).Cmp(one) != 0 || Segment(m1, one).Cmp(big.NewRat(4, 3)) != 0 {
		t.Error("the segment under y = 1 is not 4/3 with triangle 1")
	}
	// The triangle on the chord from a to b is (b - a)^3/8, and the two of the next round make a quarter of it.
	a, b := big.NewRat(-2, 3), big.NewRat(5, 2)
	d := new(big.Rat).Sub(b, a)
	T := new(big.Rat).Quo(new(big.Rat).Mul(d, new(big.Rat).Mul(d, d)), big.NewRat(8, 1))
	if Triangle(a, b).Cmp(T) != 0 {
		t.Errorf("Triangle = %v, want %v", Triangle(a, b), T)
	}
	K := new(big.Rat).Mul(T, big.NewRat(4, 3))
	if Segment(a, b).Cmp(K) != 0 {
		t.Error("the segment is not 4/3 of the triangle")
	}
	for k := 0; k <= 8; k++ {
		// The polygon after k rounds is K - T/(3*4^k), as Proposition 23 says.
		gap := new(big.Rat).Quo(T, big.NewRat(3*int64(1)<<(2*k), 1))
		if got := Polygon(a, b, k); got.Cmp(new(big.Rat).Sub(K, gap)) != 0 {
			t.Errorf("round %d: polygon %v", k, got)
		}
	}
}

func TestSymptoms(t *testing.T) {
	deg := math.Pi / 180
	cases := []struct{ alpha, phi, s float64 }{
		{30 * deg, 30 * deg, 2},               // parabola, l = 2
		{math.Atan(0.75), math.Atan(0.75), 5}, // parabola of Exercise 11, l = 36/5
		{30 * deg, 50 * deg, 1},               // ellipse
		{30 * deg, 10 * deg, 1},               // hyperbola
	}
	for _, c := range cases {
		l, k := Symptom(c.alpha, c.phi, c.s)
		for _, x := range []float64{0.1, 0.5, 1, 2} {
			y2 := l*x + k*x*x
			if y2 < 0 {
				continue
			}
			if v := OnCone(c.alpha, c.phi, c.s, x, math.Sqrt(y2)); math.Abs(v) > 1e-9 {
				t.Errorf("alpha %v phi %v x %v: off the cone by %v", c.alpha, c.phi, x, v)
			}
		}
		if c.phi > c.alpha {
			// The diameter d = 2 s sin(alpha) cos(alpha)/sin(phi - alpha) ends on the other generator.
			d := 2 * c.s * math.Sin(c.alpha) * math.Cos(c.alpha) / math.Sin(c.phi-c.alpha)
			if !near(k, -l/d, 1e-12) || math.Abs(OnCone(c.alpha, c.phi, c.s, d, 0)) > 1e-9 {
				t.Errorf("ellipse: c = %v, -l/d = %v", k, -l/d)
			}
		}
	}
	l, k := Symptom(30*deg, 30*deg, 2)
	if !near(l, 2, 1e-12) || !near(k, 0, 1e-12) {
		t.Errorf("worked example: l = %v, c = %v", l, k)
	}
	l, _ = Symptom(math.Atan(0.75), math.Atan(0.75), 5)
	if !near(l, 7.2, 1e-12) {
		t.Errorf("Exercise 11: l = %v", l)
	}
	// With l = 2b^2/a and d = 2a the ellipse symptom is (x - a)^2/a^2 + y^2/b^2 = 1.
	A, B := 3.0, 2.0
	for _, x := range []float64{0.5, 1, 3, 5.5} {
		y2 := 2*B*B/A*x - B*B/(A*A)*x*x
		if !near((x-A)*(x-A)/(A*A)+y2/(B*B), 1, 1e-12) {
			t.Errorf("x = %v: not on the ellipse", x)
		}
	}
}

func TestSpiralAndNeusis(t *testing.T) {
	// Spiral r = a theta: the point at a third of the radius has a third of the angle.
	a := 0.7
	for _, th := range []float64{math.Pi / 2, math.Pi / 3, 2.5} {
		r := a * th / 3
		if !near(r/a, th/3, 1e-15) {
			t.Error("spiral")
		}
	}
	// Neusis of the Book of Lemmas, Proposition 8, in the unit circle. A is at the angle 3x from E = (-1, 0) side;
	// we pick the chord through A and C with BC = 1 and check angle AOE = 3 angle BCO.
	for _, x := range []float64{0.2, 0.4, 0.6, 0.9} {
		C := [2]float64{2 * math.Cos(x), 0}       // C on the positive x-axis, OB = BC = 1
		B := [2]float64{math.Cos(x), math.Sin(x)} // angle BOC = x
		// A is the second point of the line CB on the circle.
		dx, dy := B[0]-C[0], B[1]-C[1]
		// Solve |C + t(B - C)|^2 = 1; t = 1 is B, the other root is A.
		qa := dx*dx + dy*dy
		qb := 2 * (C[0]*dx + C[1]*dy)
		tA := (-qb / qa) - 1
		A := [2]float64{C[0] + tA*dx, C[1] + tA*dy}
		// E = (-1, 0) is the far point of the line CO on the circle.
		angAOE := math.Acos(-A[0]) // angle between OA and OE = (-1, 0)
		angBCO := math.Atan2(B[1], C[0]-B[0])
		if !near(angAOE, 3*angBCO, 1e-12) || !near(angBCO, x, 1e-12) {
			t.Errorf("x = %v: AOE = %v, 3 BCO = %v", x, angAOE, 3*angBCO)
		}
	}
}
