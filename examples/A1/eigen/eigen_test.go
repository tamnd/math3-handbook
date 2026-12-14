package eigen

import (
	"math"
	"testing"
)

func near(a, b, tol float64) bool { return math.Abs(a-b) <= tol }

// The examples of Section 8.2.
func TestCharPoly(t *testing.T) {
	a := Matrix{{4, 1}, {2, 3}}
	if got := CharPoly2(a); got != [3]float64{1, -7, 10} {
		t.Errorf("CharPoly2(A) = %v, want 1 -7 10", got)
	}
	b := Matrix{{2, 1, 0}, {1, 3, 1}, {0, 1, 2}}
	p := CharPoly3(b)
	if p != [4]float64{1, -7, 14, -8} {
		t.Errorf("CharPoly3(B) = %v, want 1 -7 14 -8", p)
	}
	for _, r := range []float64{1, 2, 4} {
		if v := Eval(p[:], r); v != 0 {
			t.Errorf("p_B(%v) = %v, want 0", r, v)
		}
	}
	if v := Eval(p[:], 0); v != -8 {
		t.Errorf("p_B(0) = %v, want -8", v)
	}
	// Section 8.3: B = J + I has p = (t-1)^2 (t-4) = t^3 - 6t^2 + 9t - 4.
	j := Matrix{{2, 1, 1}, {1, 2, 1}, {1, 1, 2}}
	if got := CharPoly3(j); got != [4]float64{1, -6, 9, -4} {
		t.Errorf("CharPoly3 = %v, want 1 -6 9 -4", got)
	}
	// Section 8.6: tr 2, det 5.
	if got := CharPoly2(Matrix{{3, -2}, {4, -1}}); got != [3]float64{1, -2, 5} {
		t.Errorf("CharPoly2 = %v, want 1 -2 5", got)
	}
}

// The table of Section 8.8: the power method on A from x0 = (1, 0).
func TestPower(t *testing.T) {
	a := Matrix{{4, 1}, {2, 3}}
	want := []struct{ ratio, rq float64 }{
		{0, 4}, {0.5, 5}, {0.777778, 5.076923}, {0.906977, 5.041543},
		{0.962085, 5.018197}, {0.984718, 5.007521}, {0.993869, 5.003047},
	}
	for k, w := range want {
		x, r := Power(a, []float64{1, 0}, k)
		if !near(x[1]/x[0], w.ratio, 1e-6) || !near(r, w.rq, 1e-6) {
			t.Errorf("k=%d: ratio %v, rayleigh %v, want %v %v", k, x[1]/x[0], r, w.ratio, w.rq)
		}
	}
	x, r := Power(a, []float64{1, 0}, 40)
	if !near(x[0], 1, 1e-12) || !near(x[1], 1, 1e-12) || !near(r, 5, 1e-12) {
		t.Errorf("Power 40 steps = %v %v, want (1, 1) and 5", x, r)
	}
	// The error 1 - x2/x1 shrinks by the factor 2/5 at each step.
	for k := 2; k < 12; k++ {
		x1, _ := Power(a, []float64{1, 0}, k)
		x2, _ := Power(a, []float64{1, 0}, k+1)
		q := (1 - x2[1]/x2[0]) / (1 - x1[1]/x1[0])
		if !near(q, 0.4, 0.4*math.Pow(0.4, float64(k))+1e-9) {
			t.Errorf("k=%d: error ratio %v, want about 0.4", k, q)
		}
	}
	// Section 8.2: the 3 by 3 matrix B has the largest eigenvalue 4.
	b := Matrix{{2, 1, 0}, {1, 3, 1}, {0, 1, 2}}
	if _, r := Power(b, []float64{1, 0, 0}, 60); !near(r, 4, 1e-12) {
		t.Errorf("Power(B) = %v, want 4", r)
	}
}

// The inverse iteration table of Section 8.8, with the shift 1.5.
func TestInverse(t *testing.T) {
	a := Matrix{{4, 1}, {2, 3}}
	want := []struct{ x0, rq float64 }{
		{1, 4}, {0.75, 1.92}, {0.53125, 1.977152}, {0.504386, 1.996534}, {0.500625, 1.999501},
	}
	for k, w := range want {
		x, r, err := Inverse(a, 1.5, []float64{1, 0}, k)
		if err != nil {
			t.Fatal(err)
		}
		if !near(x[0], w.x0, 1e-6) || !near(r, w.rq, 1e-6) {
			t.Errorf("k=%d: x %v, rayleigh %v, want %v %v", k, x, r, w.x0, w.rq)
		}
	}
	if _, _, err := Inverse(a, 2, []float64{1, 0}, 1); err == nil {
		t.Errorf("Inverse with the shift 2 = an eigenvalue: no error")
	}
}

// Section 8.7: Binet's formula, rounded in float64 with math.Pow, is exact up to k = 75
// and first wrong at k = 76 (Python's pow is first wrong at k = 71).
func TestBinet(t *testing.T) {
	s := math.Sqrt(5)
	phi := (1 + s) / 2
	var f0, f1 uint64 = 0, 1
	first := -1
	for k := 0; k <= 90; k++ {
		if uint64(math.Round(math.Pow(phi, float64(k))/s)) != f0 && first < 0 {
			first = k
		}
		f0, f1 = f1, f0+f1
	}
	if first != 76 {
		t.Errorf("first wrong k = %d, want 76", first)
	}
}
