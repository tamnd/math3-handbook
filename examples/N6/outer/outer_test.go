package outer

import (
	"math"
	"math/big"
	"testing"
)

var square = Box{-1, -1, 1, 1}

// The counts drawn in fig:omeas-dyadic-disc.
func TestDiscSmall(t *testing.T) {
	want := [][2]int{{4, 16}, {32, 60}, {164, 224}}
	for k := 1; k <= 3; k++ {
		in, out := DyadicCounts(Disc{0, 0, 1}, square, k)
		if in != want[k-1][0] || out != want[k-1][1] {
			t.Fatalf("k=%d: got %d, %d want %v", k, in, out, want[k-1])
		}
	}
}

// The inner areas rise, the outer areas fall, and both close in on pi.
func TestDiscSqueeze(t *testing.T) {
	plo, phi := 0.0, 5.0
	for k := 1; k <= 10; k++ {
		lo, hi := Areas(Disc{0, 0, 1}, square, k)
		if lo < plo || hi > phi || lo > math.Pi || hi < math.Pi {
			t.Fatalf("k=%d: %v %v", k, lo, hi)
		}
		t.Logf("disc k=%2d inner %.6f outer %.6f gap %.6f", k, lo, hi, hi-lo)
		plo, phi = lo, hi
	}
	if _, hi := Areas(Disc{0, 0, 1}, square, 10); hi-math.Pi > 0.01 {
		t.Fatalf("outer area at k=10 is %v", hi)
	}
}

// S x [0, 1] has no inner squares, and its outer areas fall towards 1/2.
func TestFatCantor(t *testing.T) {
	unit := Box{0, 0, 1, 1}
	prev := 2.0
	for k := 1; k <= 10; k++ {
		in, _ := DyadicCounts(FatCantorStrip{}, unit, k)
		lo, hi := Areas(FatCantorStrip{}, unit, k)
		if in != 0 || lo != 0 || hi < 0.5 || hi > prev {
			t.Fatalf("k=%d: inner %d outer area %v", k, in, hi)
		}
		t.Logf("fat Cantor k=%2d outer %.6f", k, hi)
		prev = hi
	}
	if prev > 0.57 {
		t.Fatalf("outer area at k=10 is %v", prev)
	}
}

func TestFatMeets(t *testing.T) {
	s := FatCantorStrip{}
	cases := []struct {
		x0, x1 float64
		want   bool
	}{
		{0.4, 0.6, false},  // inside the first gap (3/8, 5/8)
		{0.3, 0.375, true}, // ends at 3/8, which is in S
		{0.16, 0.2, false}, // inside the stage 2 gap (5/32, 7/32)
		{0.0, 0.01, true},
	}
	for _, c := range cases {
		if got := s.Meets(Box{c.x0, 0, c.x1, 1}); got != c.want {
			t.Fatalf("[%v, %v]: got %v", c.x0, c.x1, got)
		}
	}
}

func r(s string) *big.Rat {
	q, ok := new(big.Rat).SetString(s)
	if !ok {
		panic(s)
	}
	return q
}

// F = x/2 on [0, 1), 3/4 on [1, 2), 3/4 + (x - 2)/4 on [2, 3), 1 after.
func example(t *testing.T) Stieltjes {
	f, err := NewStieltjes([]Knot{
		{r("0"), r("0"), r("0")},
		{r("1"), r("1/2"), r("3/4")},
		{r("2"), r("3/4"), r("3/4")},
		{r("3"), r("1"), r("1")},
	})
	if err != nil {
		t.Fatal(err)
	}
	return f
}

func TestStieltjesAt(t *testing.T) {
	f := example(t)
	for x, want := range map[string]string{
		"-1": "0", "1/2": "1/4", "1": "3/4", "3/2": "3/4", "5/2": "7/8", "3": "1", "7": "1",
	} {
		if got := f.At(r(x)); got.Cmp(r(want)) != 0 {
			t.Fatalf("F(%s) = %s want %s", x, got.RatString(), want)
		}
	}
	if got := f.Atom(r("1")); got.Cmp(r("1/4")) != 0 {
		t.Fatalf("atom at 1 is %s", got.RatString())
	}
}

// The example in the text: (1/2, 3/2] and (0, 1] overlap in (1/2, 1], which
// holds the atom at 1. The union is (0, 3/2], of measure 3/4, not 5/4.
func TestStieltjesMeasure(t *testing.T) {
	f := example(t)
	got := f.Measure([]Interval{{r("1/2"), r("3/2")}, {r("0"), r("1")}})
	if got.Cmp(r("3/4")) != 0 {
		t.Fatalf("got %s", got.RatString())
	}
	got = f.Measure([]Interval{{r("1/2"), r("1")}, {r("1"), r("5/2")}, {r("2"), r("2")}})
	if got.Cmp(r("5/8")) != 0 {
		t.Fatalf("got %s", got.RatString())
	}
	if got := f.Measure([]Interval{{r("-5"), r("10")}}); got.Cmp(r("1")) != 0 {
		t.Fatalf("total mass %s", got.RatString())
	}
}

// F(x) = floor(x) on [-1, 5]: the measure of (a, b] counts the integers in it.
func TestFloor(t *testing.T) {
	var ks []Knot
	for i := 0; i <= 5; i++ {
		ks = append(ks, Knot{big.NewRat(int64(i), 1), big.NewRat(int64(i-1), 1), big.NewRat(int64(i), 1)})
	}
	f, err := NewStieltjes(ks)
	if err != nil {
		t.Fatal(err)
	}
	if got := f.Measure([]Interval{{r("1/2"), r("3")}}); got.Cmp(r("3")) != 0 {
		t.Fatalf("got %s", got.RatString())
	}
	if _, err := NewStieltjes([]Knot{{r("0"), r("1"), r("0")}}); err == nil {
		t.Fatal("a downward jump was accepted")
	}
}
