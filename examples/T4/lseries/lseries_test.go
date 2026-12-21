package lseries

import (
	"math"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/T4/ecfp"
	"github.com/tamnd/math3-handbook/examples/T4/torus"
)

var (
	e11   = ecfp.Curve{A1: 0, A2: -1, A3: 1, A4: 0, A6: 0} // y^2 + y = x^3 - x^2, conductor 11
	e32   = ecfp.Curve{A4: -1}                             // y^2 = x^3 - x, conductor 32
	e37   = ecfp.Curve{A1: 0, A2: 0, A3: 1, A4: -1, A6: 0} // y^2 + y = x^3 - x, conductor 37
	e389  = ecfp.Curve{A1: 0, A2: 1, A3: 1, A4: -2, A6: 0} // rank 2
	e5077 = ecfp.Curve{A1: 0, A2: 0, A3: 1, A4: -7, A6: 6} // rank 3
)

func near(x, y, tol float64) bool { return math.Abs(x-y) <= tol }

// The traces of the curve of conductor 37 from Chapter 6, and a_2 = -2 for
// the curve of conductor 11.
func TestSmallTraces(t *testing.T) {
	want := map[int64]int64{2: -2, 3: -3, 5: -2, 7: -1, 11: -5, 13: -2, 37: -1}
	for p, a := range want {
		if got := Trace(e37, p); got != a {
			t.Errorf("37a: a_%d = %d, want %d", p, got, a)
		}
	}
	if a := Coefficients(e11, 2)[2]; a != -2 {
		t.Errorf("11a: a_2 = %d, want -2", a)
	}
	// at the bad primes: split (37a at 37: a = -1 means nonsplit), 11a split
	if a := Trace(e11, 11); a != 1 {
		t.Errorf("11a: a_11 = %d, want 1", a)
	}
	if a := Trace(e32, 2); a != 0 {
		t.Errorf("32a: a_2 = %d, want 0", a)
	}
}

// The method of baby and giant steps agrees with the count by Legendre
// symbols on every prime between 1000 and 4000.
func TestTraceBSGS(t *testing.T) {
	for _, c := range []ecfp.Curve{e11, e32, e37, e389, e5077, ecfp.Short(-36, 0)} {
		for _, p := range ecfp.Primes(4000) {
			if p < small || !c.Good(p) {
				continue
			}
			if got, want := Trace(c, p), c.Trace(p); got != want {
				t.Errorf("%v: a_%d = %d by BSGS, %d by counting", c, p, got, want)
			}
		}
	}
}

// The q-expansion q prod (1 - q^n)^2 (1 - q^{11n})^2 has the coefficients
// a_n of the curve of conductor 11 for n < 100.
func TestLevelEleven(t *testing.T) {
	const M = 100
	f := make([]int64, M) // the product, a power series in q
	f[0] = 1
	mulBy := func(k int) { // multiply by (1 - q^k)
		for i := M - 1; i >= k; i-- {
			f[i] -= f[i-k]
		}
	}
	for n := 1; n < M; n++ {
		mulBy(n)
		mulBy(n)
		if 11*n < M {
			mulBy(11 * n)
			mulBy(11 * n)
		}
	}
	a := Coefficients(e11, M)
	for n := 1; n < M; n++ {
		if f[n-1] != a[n] {
			t.Errorf("n = %d: coefficient %d, a_n = %d", n, f[n-1], a[n])
		}
	}
	want := []int64{1, -2, -1, 2, 1, 2, -2, 0, -2, -2}
	for i, w := range want {
		if f[i] != w {
			t.Errorf("coefficient of q^%d = %d, want %d", i+1, f[i], w)
		}
	}
}

// The functional equation holds for the right conductor and root number,
// and fails for a wrong one.
func TestConductors(t *testing.T) {
	cases := []struct {
		c ecfp.Curve
		N int64
		w int
	}{{e11, 11, 1}, {e32, 32, 1}, {e37, 37, -1}, {e389, 389, 1}, {e5077, 5077, -1}, {ecfp.Short(-36, 0), 576, -1}}
	for _, k := range cases {
		w, res := RootNumber(k.c, k.N)
		if w != k.w || res > 1e-10 {
			t.Errorf("%v, N = %d: w = %d, residual %g", k.c, k.N, w, res)
		}
		for _, M := range []int64{k.N / 2, 2 * k.N} {
			if _, res := RootNumber(k.c, M); res < 1e-3 {
				t.Errorf("%v: N = %d passes with residual %g", k.c, M, res)
			}
		}
	}
}

// The values at s = 1 and the analytic ranks 0, 1, 2, 3.
func TestLeading(t *testing.T) {
	if v := Leading(e11, 11, 0); !near(v, 0.2538418609, 1e-9) {
		t.Errorf("L(11a, 1) = %.10f", v)
	}
	if v := Leading(e37, 37, 1); !near(v, 0.3059997738, 1e-9) {
		t.Errorf("L'(37a, 1) = %.10f", v)
	}
	if v := Leading(e389, 389, 0); !near(v, 0, 1e-10) {
		t.Errorf("L(389a, 1) = %g", v)
	}
	if v := Leading(e389, 389, 2); !near(v, 0.7593165003, 1e-9) {
		t.Errorf("L''(389a, 1)/2 = %.10f", v)
	}
	if v := Leading(e5077, 5077, 1); !near(v, 0, 1e-10) {
		t.Errorf("L'(5077a, 1) = %g", v)
	}
	if v := Leading(e5077, 5077, 3); !near(v, 1.7318499001, 1e-9) {
		t.Errorf("L'''(5077a, 1)/6 = %.10f", v)
	}
	if v := Leading(e32, 32, 0); !near(v, 0.6555143886, 1e-9) {
		t.Errorf("L(32a, 1) = %.10f", v)
	}
	// Value at s = 1 agrees with Leading, and the slope of 37a is L'(1)
	if v := Value(e11, 11, 1, 1); !near(v, Leading(e11, 11, 0), 1e-9) {
		t.Errorf("Value(11a, 1) = %.10f", v)
	}
	h := 1e-4
	d := (Value(e37, 37, -1, 1+h) - Value(e37, 37, -1, 1-h)) / (2 * h)
	if !near(d, 0.3059997738, 1e-7) {
		t.Errorf("slope of L(37a, s) at 1 = %.10f", d)
	}
}

// The heights and regulators, and the check of the strong conjecture.
func TestRegulators(t *testing.T) {
	h, err := Height(e37, Pt(0, 0))
	if err != nil || !near(h, 0.0511114082, 1e-10) {
		t.Errorf("h(0, 0) on 37a = %.10f, %v", h, err)
	}
	R389, err := Regulator(e389, []Point{Pt(-1, 1), Pt(0, 0)})
	if err != nil || !near(R389, 0.1524601779, 1e-9) {
		t.Errorf("regulator of 389a = %.10f, %v", R389, err)
	}
	R5077, err := Regulator(e5077, []Point{Pt(2, 0), Pt(1, 0), Pt(0, 2)})
	if err != nil || !near(R5077, 0.4171435588, 1e-9) {
		t.Errorf("regulator of 5077a = %.10f, %v", R5077, err)
	}
	cases := []struct {
		c    ecfp.Curve
		N    int64
		r    int
		R, q float64 // regulator, and Sha * Tamagawa / torsion^2
	}{{e11, 11, 0, 1, 1.0 / 25}, {e37, 37, 1, h, 1}, {e389, 389, 2, R389, 1}, {e5077, 5077, 3, R5077, 1}}
	for _, k := range cases {
		Om, err := torus.Curve{A1: float64(k.c.A1), A2: float64(k.c.A2), A3: float64(k.c.A3), A4: float64(k.c.A4), A6: float64(k.c.A6)}.RealPeriod()
		if err != nil {
			t.Fatal(err)
		}
		L := Leading(k.c, k.N, k.r)
		if rhs := Om * k.R * k.q; !near(L, rhs, 1e-8) {
			t.Errorf("N = %d: L^(r)/r! = %.10f, Omega R q = %.10f (Omega = %.10f)", k.N, L, rhs, Om)
		}
	}
}

// The partial products of Birch and Swinnerton-Dyer at X = 10^2, 10^4 and
// 10^6, the data of the opening figure, and their growth with the rank.
func TestPartial(t *testing.T) {
	xs := []int64{100, 10000, 1000000}
	for _, k := range []struct {
		c    ecfp.Curve
		want []float64
	}{
		{e11, []float64{6.4878, 6.2358, 6.2661}},
		{e37, []float64{30.5726, 74.7460, 107.0462}},
		{e389, []float64{151.4326, 637.8856, 1148.6563}},
		{e5077, []float64{435.7424, 3096.4863, 11603.2080}},
	} {
		got := Partial(k.c, xs)
		for i := range xs {
			if !near(got[i], k.want[i], 1e-4) {
				t.Errorf("%v: product to %d = %.4f, want %.4f", k.c, xs[i], got[i], k.want[i])
			}
		}
	}
}

// The survey behind the histogram of ranks: with |a4|, |a6| <= 100
// it finds 192 classes of conductor below 1000, of ranks 0, 1 and 2.
func TestSurvey(t *testing.T) {
	cl, err := Survey(100, 1000)
	if err != nil {
		t.Fatal(err)
	}
	hist := map[int]int{}
	var two []int64
	for _, c := range cl {
		hist[c.Rank]++
		if c.Rank == 2 {
			two = append(two, c.N)
		}
	}
	if len(cl) != 192 || hist[0] != 75 || hist[1] != 106 || hist[2] != 11 {
		t.Errorf("%d classes, ranks %v", len(cl), hist)
	}
	want := []int64{389, 433, 563, 571, 643, 655, 707, 709, 817, 997, 997}
	if !slices.Equal(two, want) {
		t.Errorf("rank 2 conductors %v, want %v", two, want)
	}
	if cl[0].N != 11 || cl[0].Rank != 0 {
		t.Errorf("first class %+v", cl[0])
	}
}

// Euler products at s = 2 approach L(E, 2).
func TestEulerProduct(t *testing.T) {
	L2 := Value(e37, 37, -1, 2)
	P := EulerProduct(e37, 100000, 2)
	if !near(L2, P, 1e-4) {
		t.Errorf("L(37a, 2) = %.8f, Euler product to 10^5 = %.8f", L2, P)
	}
}
