package zpoly

import (
	"math/big"
	"math/rand"
	"testing"
)

func TestArithmetic(t *testing.T) {
	f := New(1, 2)     // 2x + 1
	g := New(-1, 0, 1) // x^2 - 1
	if got := f.Mul(g); !got.Equal(New(-1, -2, 1, 2)) {
		t.Fatalf("(2x + 1)(x^2 - 1) = %v", got)
	}
	if got := f.Add(g).Sub(g); !got.Equal(f) {
		t.Fatalf("f + g - g = %v", got)
	}
	if got := f.Mul(g).Deg(); got != f.Deg()+g.Deg() {
		t.Fatalf("deg fg = %d", got)
	}
	if got := New(1, -2, 0, 6).String(); got != "6x^3 - 2x + 1" {
		t.Fatalf("String = %q", got)
	}
	if got := New(0, -1).String(); got != "-x" {
		t.Fatalf("String = %q", got)
	}
	if got := g.Eval(big.NewInt(3)); got.Int64() != 8 {
		t.Fatalf("g(3) = %v", got)
	}
	if !Zero().IsZero() || Zero().Deg() != -1 || X().Deg() != 1 {
		t.Fatal("zero or x")
	}
}

// The division of fig:pring-long-division: x^4 + 3x + 1 by x^2 - x + 2.
func TestDivModMonic(t *testing.T) {
	f := New(1, 3, 0, 0, 1)
	g := New(2, -1, 1)
	q, r, err := DivModMonic(f, g)
	if err != nil {
		t.Fatal(err)
	}
	if !q.Equal(New(-1, 1, 1)) || !r.Equal(New(3)) {
		t.Fatalf("q = %v, r = %v", q, r)
	}
	if _, _, err := DivModMonic(f, New(1, 2)); err != ErrNotMonic {
		t.Fatalf("division by 2x + 1: err = %v", err)
	}
	// A divisor with leading coefficient -1 is allowed.
	q, r, err = DivModMonic(f, g.Neg())
	if err != nil || !q.Equal(New(1, -1, -1)) || !r.Equal(New(3)) {
		t.Fatalf("by -g: q = %v, r = %v, err = %v", q, r, err)
	}
	rng := rand.New(rand.NewSource(5))
	for range 500 {
		f := random(rng, rng.Intn(8), 50)
		g := random(rng, rng.Intn(5), 50).Add(Monomial(1, 5))
		q, r, err := DivModMonic(f, g)
		if err != nil || !q.Mul(g).Add(r).Equal(f) || r.Deg() >= g.Deg() {
			t.Fatalf("f = %v, g = %v: q = %v, r = %v", f, g, q, r)
		}
	}
}

func TestContent(t *testing.T) {
	f := New(6, 18, 12) // 12x^2 + 18x + 6
	if c := Content(f); c.Int64() != 6 {
		t.Fatalf("content = %v", c)
	}
	if p := PrimitivePart(f); !p.Equal(New(1, 3, 2)) {
		t.Fatalf("primitive part = %v", p)
	}
	g := New(4, 0, -6) // -6x^2 + 4
	if c := Content(g); c.Int64() != -2 {
		t.Fatalf("content = %v", c)
	}
	if p := PrimitivePart(g); !p.Equal(New(-2, 0, 3)) || !IsPrimitive(p) {
		t.Fatalf("primitive part = %v", p)
	}
	if IsPrimitive(f) || Content(Zero()).Sign() != 0 {
		t.Fatal("IsPrimitive or zero")
	}
}

// random returns a polynomial of degree at most n with coefficients in
// [-b, b].
func random(rng *rand.Rand, n int, b int64) Poly {
	c := make([]int64, n+1)
	for i := range c {
		c[i] = rng.Int63n(2*b+1) - b
	}
	return New(c...)
}

// randomPrimitive returns a primitive polynomial of degree 1 to 6.
func randomPrimitive(rng *rand.Rand) Poly {
	for {
		f := random(rng, 1+rng.Intn(6), 30)
		if f.Deg() >= 1 && IsPrimitive(f) {
			return f
		}
	}
}

// Gauss's lemma on 1000 random pairs of primitive polynomials, and the
// content of a product on 1000 random pairs.
func TestGaussLemma(t *testing.T) {
	rng := rand.New(rand.NewSource(1801))
	for range 1000 {
		f, g := randomPrimitive(rng), randomPrimitive(rng)
		if !IsPrimitive(f.Mul(g)) {
			t.Fatalf("(%v)(%v) is not primitive", f, g)
		}
	}
	for range 1000 {
		f := random(rng, 1+rng.Intn(5), 40).Scale(big.NewInt(rng.Int63n(12) + 1))
		g := random(rng, 1+rng.Intn(5), 40).Scale(big.NewInt(rng.Int63n(12) + 1))
		if f.IsZero() || g.IsZero() {
			continue
		}
		want := new(big.Int).Mul(Content(f), Content(g))
		if got := Content(f.Mul(g)); got.Cmp(want) != 0 {
			t.Fatalf("cont((%v)(%v)) = %v, want %v", f, g, got, want)
		}
	}
}

func rats(rs []*big.Rat) string {
	s := ""
	for _, r := range rs {
		s += r.RatString() + " "
	}
	return s
}

// The polynomial of fig:pring-rational-roots, and products of known linear
// factors.
func TestRationalRoots(t *testing.T) {
	f := New(1, -2, -5, 6) // 6x^3 - 5x^2 - 2x + 1
	if got := rats(RationalRoots(f)); got != "-1/2 1/3 1 " {
		t.Fatalf("roots of %v: %s", f, got)
	}
	if got := rats(RationalRoots(New(0, 0, -2, 1))); got != "0 2 " { // x^3 - 2x^2
		t.Fatalf("roots of x^3 - 2x^2: %s", got)
	}
	if got := RationalRoots(New(-2, 0, 1)); len(got) != 0 { // x^2 - 2
		t.Fatalf("x^2 - 2 has the rational roots %s", rats(got))
	}
	rng := rand.New(rand.NewSource(17))
	for range 300 {
		want := map[string]bool{}
		f := New(rng.Int63n(5) + 1)
		for range 1 + rng.Intn(4) {
			r := big.NewRat(rng.Int63n(19)-9, rng.Int63n(6)+1)
			want[r.RatString()] = true
			f = f.Mul(Linear(r))
		}
		f = f.Mul(New(1, 0, 1)) // x^2 + 1 adds no rational root
		got := RationalRoots(f)
		if len(got) != len(want) {
			t.Fatalf("roots of %v: %s", f, rats(got))
		}
		for _, r := range got {
			if !want[r.RatString()] {
				t.Fatalf("roots of %v: %s", f, rats(got))
			}
		}
	}
}

func TestReduce(t *testing.T) {
	f := New(1, -2, -5, 6) // 6x^3 - 5x^2 - 2x + 1
	if got := f.Reduce(5); got.String() != New(1, 3, 0, 1).Reduce(5).String() {
		t.Fatalf("reduction mod 5: %v", got)
	}
	if got := f.Reduce(3).Deg(); got != 2 {
		t.Fatalf("deg of the reduction mod 3 = %d", got)
	}
}
