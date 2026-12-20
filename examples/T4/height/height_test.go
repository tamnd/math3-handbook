package height

import (
	"math"
	"math/big"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/T4/ellcurve"
)

func TestHeightOfRationals(t *testing.T) {
	for _, c := range []struct {
		r    *big.Rat
		want float64
	}{{big.NewRat(-3, 2), math.Log(3)}, {big.NewRat(129, 100), math.Log(129)}, {big.NewRat(0, 1), 0}} {
		if got := Height(c.r); math.Abs(got-c.want) > 1e-12 {
			t.Errorf("h(%s) = %g, want %g", c.r.RatString(), got, c.want)
		}
	}
	big2 := new(big.Int).Lsh(big.NewInt(3), 5000)
	if got, want := LogAbs(big2), math.Log(3)+5000*math.Ln2; math.Abs(got-want) > 1e-9 {
		t.Errorf("log of 3 * 2^5000 = %g, want %g", got, want)
	}
}

// The plan's test: h(5P) = log 4 for P = (0, 0) on y^2 + y = x^3 - x.
func TestNaiveHeight37a(t *testing.T) {
	E := ellcurve.NewQ(0, 0, 1, -1, 0)
	P := E.PointInt(0, 0)
	ms, err := E.Multiples(P, 8)
	if err != nil {
		t.Fatal(err)
	}
	want := []float64{0, 0, 0, math.Log(2), math.Log(4), math.Log(6), math.Log(9), math.Log(25)}
	for i, Q := range ms {
		if got := Naive(Q); math.Abs(got-want[i]) > 1e-12 {
			t.Errorf("h(%dP) = %g, want %g", i+1, got, want[i])
		}
	}
	if Naive(E.O()) != 0 {
		t.Error("h(O) is not 0")
	}
}

func TestResultant(t *testing.T) {
	for _, c := range []struct {
		a    [5]int64
		want int64
	}{{[5]int64{0, 0, 1, -1, 0}, 1369}, {[5]int64{0, 0, 0, 0, -2}, 2985984}, {[5]int64{0, 0, 0, -1, 0}, 4096}} {
		E := ellcurve.NewQ(c.a[0], c.a[1], c.a[2], c.a[3], c.a[4])
		f, err := Duplication(E)
		if err != nil {
			t.Fatal(err)
		}
		D := E.Discriminant().Num()
		if got := f.Resultant(); got.Int64() != c.want || got.Cmp(new(big.Int).Mul(D, D)) != 0 {
			t.Errorf("%v: R = %s, want %d = Delta^2", c.a, got, c.want)
		}
	}
}

func TestDoubleXAgreesWithGroupLaw(t *testing.T) {
	E := ellcurve.NewQ(0, 0, 1, -1, 0)
	f, _ := Duplication(E)
	R := f.Resultant()
	P := E.PointInt(0, 0)
	ms, _ := E.Multiples(P, 9)
	for i, Q := range ms {
		X2, Z2 := f.DoubleX(Q.X.Num(), Q.X.Denom(), R)
		D, err := E.Double(Q)
		if err != nil {
			t.Fatal(err)
		}
		if new(big.Rat).SetFrac(X2, Z2).Cmp(D.X) != 0 || Z2.Cmp(D.X.Denom()) != 0 {
			t.Errorf("x(2 * %dP): %s/%s, want %s", i+1, X2, Z2, D.X.RatString())
		}
	}
}

// The canonical height of (0, 0) on y^2 + y = x^3 - x is 0.0511114082...
func TestCanonical37a(t *testing.T) {
	E := ellcurve.NewQ(0, 0, 1, -1, 0)
	hs, err := Canonical(E, E.PointInt(0, 0), 12)
	if err != nil {
		t.Fatal(err)
	}
	if math.Abs(hs[4]-0.0511) > 5e-5 || math.Abs(hs[12]-0.0511114082) > 1e-9 {
		t.Errorf("h(2^n P)/4^n = %v", hs)
	}
	T := ellcurve.NewQ(0, 0, 0, -1, 0) // y^2 = x^3 - x: all points have order <= 2
	hs, _ = Canonical(T, T.PointInt(1, 0), 3)
	if slices.Max(hs) != 0 {
		t.Errorf("a point of order 2 has heights %v", hs)
	}
}

func TestAlphaImage(t *testing.T) {
	for _, c := range []struct {
		a, b       int64
		cand, want []int64
	}{
		{0, -1, []int64{-1, 1}, []int64{-1, 1}},               // y^2 = x^3 - x
		{0, 4, []int64{-2, -1, 1, 2}, []int64{1, 2}},          // y^2 = x^3 + 4x
		{0, -2, []int64{-2, -1, 1, 2}, []int64{-2, -1, 1, 2}}, // y^2 = x^3 - 2x
		{0, 8, []int64{-2, -1, 1, 2}, []int64{1, 2}},          // y^2 = x^3 + 8x
	} {
		E := ellcurve.NewQ(0, c.a, 0, c.b, 0)
		img, err := Image(E, 20)
		if err != nil {
			t.Fatal(err)
		}
		if !slices.Equal(Candidates(c.b), c.cand) || !slices.Equal(img, c.want) {
			t.Errorf("b = %d: candidates %v, image %v", c.b, Candidates(c.b), img)
		}
	}
	E := ellcurve.NewQ(0, 0, 0, -2, 0)
	if d, _ := Alpha(E, E.PointInt(-1, 1)); d != -1 {
		t.Errorf("alpha(-1, 1) = %d, want -1", d)
	}
	if d, _ := Alpha(E, E.PointInt(0, 0)); d != -2 {
		t.Errorf("alpha(T) = %d, want -2", d)
	}
}
