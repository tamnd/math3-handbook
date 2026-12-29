package sources

import (
	"math"
	"math/big"
	"testing"
)

func near(t *testing.T, name string, got, want, tol float64) {
	t.Helper()
	if math.Abs(got-want) > tol {
		t.Errorf("%s = %.6f, want %.6f within %g", name, got, want, tol)
	}
}

func TestMeanLife(t *testing.T) {
	near(t, "5568/ln 2", MeanLife(), 8033, 0.5)
}

func TestAge(t *testing.T) {
	a, s := Age(0.87, 0.0025)
	near(t, "age at F=0.87", a, 1119, 0.5)
	near(t, "error at F=0.87", s, 23.1, 0.05)
	a, _ = Age(0.75, 0)
	near(t, "age at F=0.75", a, 2311, 0.5)
	near(t, "fraction at 1119", Fraction(1118.7), 0.87, 0.0001)
	near(t, "half-life", Fraction(LibbyHalfLife), 0.5, 1e-12)
}

func TestTwoDates(t *testing.T) {
	c := Combine([]float64{1000, 1100}, []float64{20, 40})
	near(t, "mean", c.Mean, 1020, 1e-9)
	near(t, "error", c.Err, 17.9, 0.05)
	near(t, "T", c.T, 5, 1e-9)
	near(t, "T by the two-date formula", c.T, 100*100/(400+1600.0), 1e-9)
}

func TestChiSquarePoints(t *testing.T) {
	near(t, "1 df", ChiSquare5(1), 3.84, 0.005)
	near(t, "3 df", ChiSquare5(3), 7.81, 0.005)
	near(t, "4 df", ChiSquare5(4), 9.49, 0.005)
}

func TestBakhshali(t *testing.T) {
	b := Bakhshali
	c := Combine(b.Age, b.Err)
	near(t, "five folios mean", c.Mean, 1106.7, 0.05)
	near(t, "five folios error", c.Err, 10.6, 0.05)
	near(t, "five folios T", c.T, 11.45, 0.005)
	if c.DF != 4 || c.T <= ChiSquare5(4) {
		t.Errorf("five folios should fail the test")
	}
	var a4, s4 []float64
	for i, f := range b.Folio {
		if f != 16 {
			a4 = append(a4, b.Age[i])
			s4 = append(s4, b.Err[i])
		}
	}
	c4 := Combine(a4, s4)
	near(t, "four folios mean", c4.Mean, 1122.9, 0.05)
	near(t, "four folios error", c4.Err, 12.0, 0.05)
	near(t, "four folios T", c4.T, 2.88, 0.005)
	if c4.DF != 3 || c4.T >= ChiSquare5(3) {
		t.Errorf("four folios should pass the test")
	}
	t.Logf("five: %.2f +- %.2f, T = %.3f; four: %.2f +- %.2f, T = %.3f", c.Mean, c.Err, c.T, c4.Mean, c4.Err, c4.T)
}

func TestCopies(t *testing.T) {
	near(t, "0.99^10", SurvivalOfCopies(0.01, 10), 0.904, 0.0005)
}

// Robson (2001), Table 3: the values (b, d, l) in decimal notation.
var table3 = [][3]int64{
	{119, 169, 120}, {3367, 4825, 3456}, {4601, 6649, 4800}, {12709, 18541, 13500},
	{65, 97, 72}, {319, 481, 360}, {2291, 3541, 2700}, {799, 1249, 960}, {481, 769, 600},
	{4961, 8161, 6480}, {45, 75, 60}, {1679, 2929, 2400}, {161, 289, 240}, {1771, 3229, 2700},
	{28, 53, 45},
}

func TestTriples(t *testing.T) {
	for i, r := range Tablet {
		b, d, l := Triple(ParseSexagesimal(r.X))
		k := int64(1)
		if r.N == 11 {
			k = 15
		}
		w := table3[i]
		if b.Int64()*k != w[0] || d.Int64()*k != w[1] || l.Int64()*k != w[2] {
			t.Errorf("row %d: %v %v %v times %d, want %v", r.N, b, d, l, k, w)
		}
		bb := new(big.Int).Mul(b, b)
		ll := new(big.Int).Mul(l, l)
		dd := new(big.Int).Mul(d, d)
		if new(big.Int).Add(bb, ll).Cmp(dd) != 0 {
			t.Errorf("row %d is not a right triangle", r.N)
		}
	}
}

func TestRowNine(t *testing.T) {
	if 769*769-481*481 != 600*600 {
		t.Error("769^2 - 481^2 should be 600^2")
	}
	v := int64(769*769 - 541*541)
	if v != 298680 {
		t.Errorf("769^2 - 541^2 = %d", v)
	}
	r := int64(math.Sqrt(float64(v)))
	for s := r - 2; s <= r+2; s++ {
		if s*s == v {
			t.Error("298680 should not be a square")
		}
	}
}

func TestRowEleven(t *testing.T) {
	x := ParseSexagesimal("2")
	s := new(big.Rat).Add(x, new(big.Rat).Inv(x))
	s.Quo(s, big.NewRat(2, 1))
	u := new(big.Rat).Sub(x, new(big.Rat).Inv(x))
	u.Quo(u, big.NewRat(2, 1))
	if s.Cmp(big.NewRat(5, 4)) != 0 || u.Cmp(big.NewRat(3, 4)) != 0 {
		t.Errorf("row 11: %v %v", s, u)
	}
	if Places(FractionPlaces(u, 5)) != "45" || Places(FractionPlaces(s, 5)) != "15" {
		t.Error("row 11 places")
	}
}

// corrected is the tablet with Robson's Table 2 corrections.
func corrected() []Row {
	c := append([]Row(nil), Tablet...)
	c[1].I, c[1].III = "56 56 58 14 50 06 15", "1 20 25"
	c[7].I = "41 33 45 14 03 45"
	c[8].II = "8 01"
	c[12].I, c[12].II = "27 00 03 45", "2 41"
	c[14].II = "28"
	return c
}

func TestCorrectedTabletAgrees(t *testing.T) {
	if d := Recompute(corrected()); len(d) != 0 {
		t.Errorf("corrected tablet: %v", d)
	}
}

// Robson (2001), Table 2: the seven errors, as row and column.
var table2 = map[[2]string]string{
	{"2", "I"}:          "56 56 58 14 50 06 15",
	{"8", "I"}:          "41 33 45 14 03 45",
	{"13", "I"}:         "27 00 03 45",
	{"9", "II"}:         "8 01",
	{"13", "II"}:        "2 41",
	{"15", "II or III"}: "28, 1 46",
	{"2", "III"}:        "1 20 25",
}

func TestSevenErrors(t *testing.T) {
	d := Recompute(Tablet)
	if len(d) != len(table2) {
		t.Fatalf("found %d disagreements, want %d: %v", len(d), len(table2), d)
	}
	for _, e := range d {
		key := [2]string{itoa(e.Row), e.Column}
		want, ok := table2[key]
		if !ok || want != e.Computed {
			t.Errorf("row %d column %s: computed %q, want %q", e.Row, e.Column, e.Computed, want)
		}
		t.Logf("row %2d, column %-9s tablet %-22s computed %s", e.Row, e.Column, e.Tablet, e.Computed)
	}
}

func itoa(n int) string {
	return big.NewInt(int64(n)).String()
}

func TestRowThirteenSquare(t *testing.T) {
	v := ParseSexagesimal("7 12 01")
	if v.Cmp(big.NewRat(161*161, 1)) != 0 {
		t.Errorf("7 12 01 = %v, want 161^2", v)
	}
}

func TestRegular(t *testing.T) {
	if !Regular(big.NewRat(15, 1)) || Regular(big.NewRat(541, 481)) || !Regular(big.NewRat(1, 2)) {
		t.Error("Regular")
	}
}
