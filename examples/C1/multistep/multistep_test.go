package multistep

import (
	"math"
	"math/big"
	"math/cmplx"
	"testing"

	"github.com/tamnd/math3-handbook/examples/C1/ode"
)

// y' = y cos t, y(0) = 1, with the solution exp(sin t).
func fcos(t float64, y []float64) []float64 { return []float64{y[0] * math.Cos(t)} }
func jcos(t float64, y []float64) [][]float64 {
	return [][]float64{{math.Cos(t)}}
}

func rats(s ...string) []*big.Rat {
	var r []*big.Rat
	for _, v := range s {
		x, _ := new(big.Rat).SetString(v)
		r = append(r, x)
	}
	return r
}

func same(t *testing.T, name string, got, want []*big.Rat) {
	t.Helper()
	if len(got) != len(want) {
		t.Fatalf("%s: length %d, want %d", name, len(got), len(want))
	}
	for i := range got {
		if got[i].Cmp(want[i]) != 0 {
			t.Errorf("%s[%d] = %s, want %s", name, i, got[i].RatString(), want[i].RatString())
		}
	}
}

func TestAdamsCoefficients(t *testing.T) {
	same(t, "AB1", AdamsBashforth(1).Beta, rats("1", "0"))
	same(t, "AB2", AdamsBashforth(2).Beta, rats("-1/2", "3/2", "0"))
	same(t, "AB3", AdamsBashforth(3).Beta, rats("5/12", "-16/12", "23/12", "0"))
	same(t, "AB4", AdamsBashforth(4).Beta, rats("-9/24", "37/24", "-59/24", "55/24", "0"))
	same(t, "AM1", AdamsMoulton(1).Beta, rats("0", "1"))
	same(t, "AM2", AdamsMoulton(2).Beta, rats("1/2", "1/2"))
	same(t, "AM3", AdamsMoulton(3).Beta, rats("-1/12", "8/12", "5/12"))
	same(t, "AM4", AdamsMoulton(4).Beta, rats("1/24", "-5/24", "19/24", "9/24"))
	same(t, "AB3 alpha", AdamsBashforth(3).Alpha, rats("0", "0", "-1", "1"))
	same(t, "BDF2 alpha", BDF(2).Alpha, rats("1/3", "-4/3", "1"))
	same(t, "BDF2 beta", BDF(2).Beta, rats("0", "0", "2/3"))
	same(t, "BDF3 alpha", BDF(3).Alpha, rats("-2/11", "9/11", "-18/11", "1"))
	same(t, "BDF3 beta", BDF(3).Beta, rats("0", "0", "0", "6/11"))
}

func TestOrderAndErrorConstant(t *testing.T) {
	milne := New("Milne-Simpson", []string{"-1", "0", "1"}, []string{"1/3", "4/3", "1/3"})
	unstable := New("unstable", []string{"-5", "4", "1"}, []string{"2", "4", "0"})
	cases := []struct {
		m Method
		p int
		c string // C_{p+1} / sigma(1)
	}{
		{AdamsBashforth(1), 1, "1/2"}, {AdamsBashforth(2), 2, "5/12"}, {AdamsBashforth(3), 3, "3/8"},
		{AdamsBashforth(4), 4, "251/720"}, {AdamsMoulton(1), 1, "-1/2"}, {AdamsMoulton(2), 2, "-1/12"},
		{AdamsMoulton(3), 3, "-1/24"}, {AdamsMoulton(4), 4, "-19/720"}, {BDF(2), 2, "-1/3"}, {BDF(3), 3, "-1/4"},
		{BDF(4), 4, "-1/5"}, {milne, 4, "-1/180"}, {unstable, 3, "1/36"},
	}
	for _, c := range cases {
		p, _ := Order(c.m)
		want, _ := new(big.Rat).SetString(c.c)
		if got := ErrorConstant(c.m); p != c.p || got.Cmp(want) != 0 {
			t.Errorf("%s: order %d, error constant %s; want %d, %s", c.m.Name, p, got.RatString(), c.p, c.c)
		}
	}
}

func TestRootCondition(t *testing.T) {
	milne := New("Milne-Simpson", []string{"-1", "0", "1"}, []string{"1/3", "4/3", "1/3"})
	unstable := New("unstable", []string{"-5", "4", "1"}, []string{"2", "4", "0"})
	double := New("double", []string{"1", "-2", "1"}, []string{"0", "0", "0"})
	for _, m := range []Method{AdamsBashforth(4), AdamsMoulton(4), milne} {
		if !RootCondition(m) {
			t.Errorf("%s should satisfy the root condition", m.Name)
		}
	}
	for _, m := range []Method{unstable, double} {
		if RootCondition(m) {
			t.Errorf("%s should fail the root condition", m.Name)
		}
	}
	for k := 1; k <= 7; k++ {
		if got := RootCondition(BDF(k)); got != (k <= 6) {
			t.Errorf("BDF%d: root condition %v", k, got)
		}
	}
	z := Roots(unstable)
	if cmplx.Abs(z[0]-1) > 1e-12 && cmplx.Abs(z[1]-1) > 1e-12 || cmplx.Abs(z[0]+5)*cmplx.Abs(z[1]+5) > 1e-12 {
		t.Errorf("roots of the unstable method: %v", z)
	}
}

// errAt returns the error at t = 1 of the method m on y' = y cos t with n steps.
func errAt(m Method, jac ode.Jac, n int) float64 {
	h := 1 / float64(n)
	ys := Run(m, fcos, jac, 0, Start(fcos, 0, []float64{1}, h, m.K()), h, n)
	return math.Abs(ys[n][0] - math.Exp(math.Sin(1)))
}

func TestMeasuredOrders(t *testing.T) {
	for _, m := range []Method{AdamsBashforth(1), AdamsBashforth(2), AdamsBashforth(3), AdamsBashforth(4),
		AdamsMoulton(2), AdamsMoulton(3), AdamsMoulton(4), BDF(2), BDF(3), BDF(4)} {
		for _, jac := range []ode.Jac{nil, jcos} {
			if m.Explicit() && jac != nil {
				continue
			}
			p, _ := Order(m)
			q := math.Log2(errAt(m, jac, 80) / errAt(m, jac, 160))
			if math.Abs(q-float64(p)) > 0.15 {
				t.Errorf("%s (jac %v): measured order %.3f, want %d", m.Name, jac != nil, q, p)
			}
		}
	}
}

func TestUnstableBlowsUp(t *testing.T) {
	unstable := New("unstable", []string{"-5", "4", "1"}, []string{"2", "4", "0"})
	f := func(t float64, y []float64) []float64 { return []float64{y[0]} }
	e := func(n int) float64 {
		h := 1 / float64(n)
		ys := Run(unstable, f, nil, 0, Start(f, 0, []float64{1}, h, 2), h, n)
		return math.Abs(ys[n][0] - math.E)
	}
	e10, e20, e40 := e(10), e(20), e(40)
	if !(e10 < e20 && e20 < e40 && e40 > 1e10) {
		t.Errorf("errors %g, %g, %g should grow without bound", e10, e20, e40)
	}
}

func TestPECE(t *testing.T) {
	for p := 1; p <= 4; p++ {
		e := func(n int) float64 {
			h := 1 / float64(n)
			ys, _ := PECE(p, fcos, 0, Start(fcos, 0, []float64{1}, h, p), h, n)
			return math.Abs(ys[n][0] - math.Exp(math.Sin(1)))
		}
		if q := math.Log2(e(80) / e(160)); math.Abs(q-float64(p)) > 0.15 {
			t.Errorf("PECE%d: measured order %.3f", p, q)
		}
	}
	// Milne's estimate against the true local error of one PECE step from exact values, for p = 2.
	h, t0 := 0.01, 0.5
	start := [][]float64{{math.Exp(math.Sin(t0))}, {math.Exp(math.Sin(t0 + h))}}
	ys, est := PECE(2, fcos, t0, start, h, 2)
	local := math.Abs(ys[2][0] - math.Exp(math.Sin(t0+2*h)))
	if r := est[0] / local; r < 0.7 || r > 1.4 {
		t.Errorf("Milne's estimate %g against the local error %g", est[0], local)
	}
}
