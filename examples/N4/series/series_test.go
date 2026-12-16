package series

import (
	"math"
	"math/big"
	"testing"
)

// TestLegendre checks P_5 = (63 t^5 - 70 t^3 + 15 t)/8 exactly.
func TestLegendre(t *testing.T) {
	want := []*big.Rat{big.NewRat(0, 1), big.NewRat(15, 8), big.NewRat(0, 1),
		big.NewRat(-70, 8), big.NewRat(0, 1), big.NewRat(63, 8)}
	got := Legendre(5)
	for k := range want {
		if got[k].Cmp(want[k]) != 0 {
			t.Errorf("P_5 coefficient %d = %s, want %s", k, got[k], want[k])
		}
	}
	if Legendre(4)[0].Cmp(big.NewRat(3, 8)) != 0 {
		t.Errorf("P_4(0) = %s, want 3/8", Legendre(4)[0])
	}
}

// TestAiry sums the series of y” = t y with the initial values of Ai and Bi.
func TestAiry(t *testing.T) {
	q := []float64{0, -1}
	cases := []struct {
		a0, a1, t, want float64
	}{
		{0.355028053887817239, -0.258819403792806798, 1, 0.135292416312881416},
		{0.614926627446000736, 0.448288357353826357, 1, 1.20742359495287126},
		{0.355028053887817239, -0.258819403792806798, -2, 0.227407428201685575},
	}
	for _, c := range cases {
		got := Eval(Recurrence(nil, q, c.a0, c.a1, 60), c.t)
		if math.Abs(got-c.want) > 1e-14 {
			t.Errorf("y(%g) = %.16g, want %.16g", c.t, got, c.want)
		}
	}
}

// TestBesselJ compares with values from the series in 60-digit arithmetic.
func TestBesselJ(t *testing.T) {
	cases := []struct {
		n    int
		x    float64
		want float64
	}{
		{0, 1, 0.7651976865579666}, {1, 1, 0.4400505857449335}, {5, 1, 0.00024975773021123444},
		{0, 2, 0.22389077914123567}, {2, 2, 0.35283402861563773},
		{0, 5, -0.1775967713143383}, {1, 5, -0.32757913759146523}, {5, 5, 0.26114054612017007},
		{0, 10, -0.24593576445134835}, {1, 10, 0.04347274616886144}, {5, 10, -0.23406152818679363},
		{0, 20, 0.16702466434058316}, {1, 20, 0.06683312417585005}, {2, 20, -0.16034135192299814},
	}
	for _, c := range cases {
		got := BesselJ(c.n, c.x)
		if math.Abs(got-c.want) > 1e-14 {
			t.Errorf("J_%d(%g) = %.17g, want %.17g", c.n, c.x, got, c.want)
		}
	}
	// The first zero of J_0.
	if v := BesselJ(0, 2.404825557695773); math.Abs(v) > 1e-14 {
		t.Errorf("J_0(j_01) = %g", v)
	}
}
