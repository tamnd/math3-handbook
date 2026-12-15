package weierstrass

import (
	"math"
	"testing"
)

// Takagi's function at dyadic points: T(1/2) = T(1/4) = 1/2, and the slope
// of the chord from 0 to 2^-n is n, as in N1, Chapter 14.
func TestTakagiValues(t *testing.T) {
	for _, c := range []struct {
		x    Dyadic
		want float64
	}{{Dyadic{1, 1}, 0.5}, {Dyadic{1, 2}, 0.5}, {Dyadic{3, 3}, 0.625}, {Dyadic{0, 0}, 0}, {Dyadic{7, 0}, 0}} {
		got, err := Takagi(c.x)
		if err != nil || got != c.want {
			t.Errorf("T(%v) = %v, want %v", c.x.Float(), got, c.want)
		}
	}
	for n := uint(1); n <= 40; n++ {
		v, _ := Takagi(Dyadic{1, n})
		if d := math.Ldexp(v, int(n)); d != float64(n) {
			t.Errorf("slope at scale 2^-%d is %v", n, d)
		}
	}
}

// W(0) = 1/(1 - a), and W(1) = -1/(1 - a) when b is odd. The sums lie within
// the tail bound of these values.
func TestWeierstrassEnds(t *testing.T) {
	a, tol := 0.5, 1e-12
	w0, tail, err := Weierstrass(a, 3, Dyadic{0, 0}, tol)
	if err != nil || tail > tol || math.Abs(w0-2) > tail+1e-15 {
		t.Errorf("W(0) = %v, tail %v, err %v", w0, tail, err)
	}
	w1, tail, _ := Weierstrass(a, 13, Dyadic{1, 0}, tol)
	if math.Abs(w1+2) > tail+1e-15 {
		t.Errorf("W(1) = %v", w1)
	}
}

// W(x) = cos(pi x) + a W(bx), checked at dyadic points within the tails.
func TestWeierstrassFunctionalEquation(t *testing.T) {
	a, b, tol := 0.5, int64(3), 1e-13
	for _, x := range []Dyadic{{1, 2}, {5, 4}, {12345, 20}, {-77, 9}} {
		w, e1, _ := Weierstrass(a, b, x, tol)
		wb, e2, _ := Weierstrass(a, b, Dyadic{x.J * b, x.M}, tol)
		if d := math.Abs(w - math.Cos(math.Pi*x.Float()) - a*wb); d > e1+a*e2+1e-14 {
			t.Errorf("x = %v: defect %v", x.Float(), d)
		}
	}
	if _, _, err := Weierstrass(1, 3, Dyadic{0, 0}, tol); err == nil {
		t.Error("a = 1 accepted")
	}
}

// For f(x) = x^2 at x = 1/2 the largest quotient at scale k is 1 + 2^-k.
func TestQuotientSmooth(t *testing.T) {
	sq := func(x Dyadic) (float64, float64, error) {
		v := x.Float()
		return v * v, 0, nil
	}
	for k := uint(0); k <= 20; k++ {
		q, _, _ := MaxQuotient(sq, Dyadic{1, 1}, k)
		if math.Abs(q-(1+math.Ldexp(1, -int(k)))) > 1e-9 {
			t.Errorf("k = %d: q = %v", k, q)
		}
	}
}

// At a point near 1/3 the quotients of Weierstrass's function with a = 1/2
// and b = 3 grow like 2^(sk) with s near 1 - log 2 / log 3 = 0.369, while
// those of Takagi's function stay below 1.8 at the same scales.
func TestQuotientGrowth(t *testing.T) {
	x := Dyadic{int64(math.Round(math.Ldexp(1, 46) / 3)), 46}
	qs, es, err := Quotients(WeierstrassFunc(0.5, 3, 1e-13), x, 4, 40)
	if err != nil {
		t.Fatal(err)
	}
	for i := range qs {
		if es[i] > 1e-3*qs[i] {
			t.Errorf("k = %d: error %v of %v", i+4, es[i], qs[i])
		}
	}
	s := Slope(qs, 4)
	if s < 0.32 || s > 0.42 {
		t.Errorf("slope %v", s)
	}
	t.Logf("Weierstrass near 1/3: slope %.3f, Q_4 = %.1f, Q_40 = %.0f", s, qs[0], qs[len(qs)-1])
	ts, _, _ := Quotients(TakagiFunc(), x, 4, 40)
	for i, q := range ts {
		if q > 1.8 {
			t.Errorf("Takagi near 1/3, k = %d: %v", i+4, q)
		}
	}
}

// At 0 the quotients of Takagi's function grow like k: the chord to 2^-(k+1)
// alone has the slope k + 1.
func TestTakagiAtZero(t *testing.T) {
	qs, _, _ := Quotients(TakagiFunc(), Dyadic{0, 0}, 0, 40)
	for k, q := range qs {
		if q < float64(k+1) || q > float64(k+3) {
			t.Errorf("k = %d: %v", k, q)
		}
	}
}
