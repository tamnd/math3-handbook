package sources

import (
	"math"
	"math/big"
	"testing"
)

// The checks of the answers in exercises.md of Chapter 1 of F12.

func TestExerciseAges(t *testing.T) {
	a, _ := Age(0.75, 0)
	near(t, "age of F = 0.75", a, 2310.93, 0.01)
	tau := MeanLife()
	near(t, "fraction after tau years", Fraction(tau), 1/math.E, 1e-12)
	h, _ := Age(0.5, 0)
	near(t, "age of F = 1/2", h, 5568, 1e-9)
	_, s := Age(0.87, 0.0025)
	near(t, "error of the age", s, 23.08, 0.01)
	near(t, "sigma_F for 10 years", 10*0.87/tau, 0.001083, 1e-6)
	near(t, "5730/5568", 5730.0/5568.0, 1.029, 0.0005)
}

func TestExerciseTwoDates(t *testing.T) {
	ts, ss := []float64{1000, 1100}, []float64{20, 40}
	c := Combine(ts, ss)
	near(t, "mean", c.Mean, 1020, 1e-9)
	near(t, "error", c.Err, math.Sqrt(320), 1e-9)
	near(t, "T", c.T, 5, 1e-9)
	near(t, "T by the two-date formula", 100.0*100.0/(400+1600), 5, 1e-12)
	if c.T <= ChiSquare5(1) {
		t.Error("the two dates should fail the test")
	}
	// S(theta) = T + W (mean - theta)^2 at a few points.
	W := 1/400.0 + 1/1600.0
	for _, th := range []float64{900, 1020, 1077.5, 1300} {
		S := (1000-th)*(1000-th)/400 + (1100-th)*(1100-th)/1600
		near(t, "S(theta)", S, c.T+W*(c.Mean-th)*(c.Mean-th), 1e-9)
	}
	// T does not change under a shift of all dates.
	d := Combine([]float64{1000 - 1100, 1100 - 1100}, ss)
	near(t, "T after a shift", d.T, c.T, 1e-9)
}

func TestExerciseCopies(t *testing.T) {
	p := SurvivalOfCopies(0.01, 10)
	near(t, "survival", p, 0.904382, 1e-6)
	near(t, "expected wrong of 60", 60*(1-p), 5.737, 0.001)
	near(t, "both chains change", (1-p)*(1-p), 0.009143, 1e-6)
}

func TestExerciseRowNine(t *testing.T) {
	x := ParseSexagesimal("2;05")
	if x.Cmp(big.NewRat(25, 12)) != 0 {
		t.Fatalf("x = %v", x)
	}
	b, d, l := Triple(x)
	if b.Int64() != 481 || d.Int64() != 769 || l.Int64() != 600 {
		t.Errorf("triple %v %v %v", b, d, l)
	}
	for s, v := range map[string]int64{"9 01": 541, "8 01": 481, "12 49": 769, "10 00": 600} {
		if ParseSexagesimal(s).Cmp(big.NewRat(v, 1)) != 0 {
			t.Errorf("%s should be %d", s, v)
		}
	}
	if 546*546 >= 298680 || 547*547 <= 298680 {
		t.Error("298680 should lie between 546^2 and 547^2")
	}
}

func TestExerciseRowFive(t *testing.T) {
	row := Tablet[4]
	row.II = "1 06"
	d := Recompute([]Row{row})
	if len(d) != 1 || d[0].Column != "II" || d[0].Computed != "1 05" {
		t.Errorf("row 5 with 1 06: %v", d)
	}
	t.Logf("%v", d)
}

func TestExerciseBakhshaliT(t *testing.T) {
	ts, ss := Bakhshali.Age, Bakhshali.Err
	c := Combine(ts, ss)
	near(t, "mean", c.Mean, 1106.7192, 1e-4)
	near(t, "error", c.Err, 10.6080, 1e-4)
	near(t, "T", c.T, 11.4471, 1e-4)
	// The derivative of T in t_j, against a difference quotient.
	var bound, boundS float64
	for j := range ts {
		w := 1 / (ss[j] * ss[j])
		g := 2 * w * (ts[j] - c.Mean)
		u := append([]float64(nil), ts...)
		u[j] += 1e-4
		dq := (Combine(u, ss).T - c.T) / 1e-4
		near(t, "dT/dt_j", dq, g, 1e-5)
		bound += 0.5 * math.Abs(g)
		gs := -2 * (ts[j] - c.Mean) * (ts[j] - c.Mean) / (ss[j] * ss[j] * ss[j])
		v := append([]float64(nil), ss...)
		v[j] += 1e-4
		near(t, "dT/dsigma_j", (Combine(ts, v).T-c.T)/1e-4, gs, 1e-4)
		boundS += 0.5 * math.Abs(gs)
	}
	t.Logf("first-order bound from the ages %.4f, from the errors %.4f", bound, boundS)
	near(t, "bound from the ages", bound, 0.263, 0.002)
	near(t, "bound from the errors", boundS, 0.50, 0.01)
	near(t, "tail of 11.447", ChiSquareTail(c.T, 4), 0.0220, 5e-5)
	near(t, "tail of 11.416", ChiSquareTail(11.416, 4), 0.0223, 5e-5)
	// The two terms of the second form of T.
	var sw, swt, swtt float64
	for i := range ts {
		w := 1 / (ss[i] * ss[i])
		sw += w
		swt += w * ts[i]
		swtt += w * ts[i] * ts[i]
	}
	t.Logf("second form: %.6f - %.6f", swtt, swt*swt/sw)
	near(t, "first term", swtt, 1.09e4, 0.01e4)
}
