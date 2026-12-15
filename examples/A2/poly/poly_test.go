package poly

import (
	"math/big"
	"math/rand"
	"testing"
)

func TestDivModText(t *testing.T) {
	// x^4 + 1 = (x^2 - x)(x^2 + x + 1) + (x + 1)
	q, r := DivMod(New(1, 0, 0, 0, 1), New(1, 1, 1))
	if !Equal(q, New(0, -1, 1)) || !Equal(r, New(1, 1)) {
		t.Fatalf("q = %v, r = %v", q, r)
	}
}

func TestGCDText(t *testing.T) {
	// gcd(x^3 - 1, x^2 - 1) = x - 1 = 1 (x^3 - 1) - x (x^2 - 1)
	a, b := New(-1, 0, 0, 1), New(-1, 0, 1)
	g, s, u := ExtGCD(a, b)
	if !Equal(g, New(-1, 1)) || !Equal(s, New(1)) || !Equal(u, New(0, -1)) {
		t.Fatalf("g = %v, s = %v, t = %v", g, s, u)
	}
	// the Euclid example of the figure: degrees 6, 5, 4, 3, 2, 1, 0
	got := Remainders(New(1, 0, 0, 0, 0, 0, 1), New(1, 1, 0, 2, 0, 1))
	t.Logf("degrees %v", got)
}

func TestBezoutPrimary(t *testing.T) {
	// (x - 2)^2 - (x - 1)(x - 3) = 1
	p, q := Mul(New(-2, 1), New(-2, 1)), New(-3, 1)
	g, s, u := ExtGCD(p, q)
	if !Equal(g, New(1)) || !Equal(s, New(1)) || !Equal(u, New(1, -1)) {
		t.Fatalf("g = %v, s = %v, t = %v", g, s, u)
	}
}

func TestPowerRemainder(t *testing.T) {
	// x^100 = q (x - 1)^2 + 100x - 99
	xs := make([]int64, 101)
	xs[100] = 1
	_, r := DivMod(New(xs...), New(1, -2, 1))
	if !Equal(r, New(-99, 100)) {
		t.Fatalf("r = %v", r)
	}
}

func randPoly(rng *rand.Rand, d int) Poly {
	c := make([]int64, d+1)
	for i := range c {
		c[i] = int64(rng.Intn(7) - 3)
	}
	c[d] = int64(1 + rng.Intn(3))
	return New(c...)
}

func TestRandom(t *testing.T) {
	rng := rand.New(rand.NewSource(5))
	for trial := 0; trial < 200; trial++ {
		a := randPoly(rng, rng.Intn(7))
		b := randPoly(rng, rng.Intn(5))
		q, r := DivMod(a, b)
		if !Equal(Add(Mul(q, b), r), a) || r.Degree() >= b.Degree() {
			t.Fatalf("divmod fails for %v by %v", a, b)
		}
		c := randPoly(rng, rng.Intn(3))
		g, s, u := ExtGCD(Mul(a, c), Mul(b, c))
		if !Equal(Add(Mul(s, Mul(a, c)), Mul(u, Mul(b, c))), g) {
			t.Fatalf("Bezout fails")
		}
		if _, r := DivMod(g, Monic(c)); !r.IsZero() {
			t.Fatalf("the common factor %v does not divide the gcd %v", c, g)
		}
		for _, f := range []Poly{a, b} {
			if _, r := DivMod(Mul(f, c), g); !r.IsZero() {
				t.Fatalf("the gcd does not divide")
			}
		}
		l := LCM(a, b)
		if _, r := DivMod(l, a); !r.IsZero() {
			t.Fatalf("lcm")
		}
	}
}

func TestString(t *testing.T) {
	p := FromRats([]*big.Rat{big.NewRat(1, 2), big.NewRat(-2, 1), big.NewRat(0, 1), big.NewRat(1, 1)})
	if s := p.String(); s != "x^3 - 2x + 1/2" {
		t.Fatalf("String = %q", s)
	}
	if v := New(-1, 0, 1).Eval(big.NewRat(3, 1)); v.Cmp(big.NewRat(8, 1)) != 0 {
		t.Fatalf("Eval = %v", v)
	}
}
