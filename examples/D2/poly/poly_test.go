package poly

import (
	"math/big"
	"math/rand"
	"testing"
)

func TestString(t *testing.T) {
	cases := []struct {
		p    Poly
		want string
	}{
		{New(), "0"},
		{New(0, 2, 3, 1), "x^3 + 3x^2 + 2x"},
		{New(1, -1), "-x + 1"},
		{New(-5), "-5"},
		{Monomial(1, 4), "x^4"},
		{New(1, 0, -2, 0, 0), "-2x^2 + 1"},
	}
	for _, c := range cases {
		if got := c.p.String(); got != c.want {
			t.Errorf("String = %q, want %q", got, c.want)
		}
	}
}

func TestRisingFactorial(t *testing.T) {
	// x (x + 1) (x + 2) (x + 3) = x^4 + 6x^3 + 11x^2 + 6x, row 4 of c(n, k).
	p := Prod(New(0, 1), New(1, 1), New(2, 1), New(3, 1))
	if !Equal(p, New(0, 6, 11, 6, 1)) {
		t.Errorf("rising factorial = %v", p)
	}
	if p.Deg() != 4 || New().Deg() != -1 {
		t.Errorf("degrees")
	}
}

func random(r *rand.Rand, n int) Poly {
	c := make([]int64, n)
	for i := range c {
		c[i] = r.Int63n(41) - 20
	}
	return New(c...)
}

func TestRingLaws(t *testing.T) {
	r := rand.New(rand.NewSource(3))
	for trial := 0; trial < 200; trial++ {
		p, q, s := random(r, r.Intn(6)), random(r, r.Intn(6)), random(r, r.Intn(6))
		if !Equal(Mul(p, Add(q, s)), Add(Mul(p, q), Mul(p, s))) {
			t.Fatalf("distributive law fails for %v, %v, %v", p, q, s)
		}
		if !Equal(Mul(p, q), Mul(q, p)) {
			t.Fatalf("Mul is not commutative")
		}
		x := big.NewInt(r.Int63n(21) - 10)
		want := new(big.Int).Mul(p.Eval(x), q.Eval(x))
		if Mul(p, q).Eval(x).Cmp(want) != 0 {
			t.Fatalf("Eval of a product")
		}
	}
}

func TestDivMonic(t *testing.T) {
	r := rand.New(rand.NewSource(5))
	for trial := 0; trial < 200; trial++ {
		d := Add(random(r, r.Intn(4)), Monomial(1, 3)) // monic of degree 3
		p := random(r, r.Intn(9))
		q, rem := DivMonic(p, d)
		if rem.Deg() >= 3 || !Equal(Add(Mul(q, d), rem), p) {
			t.Fatalf("DivMonic(%v, %v) = %v, %v", p, d, q, rem)
		}
	}
	// 1 - x^3 = (1 - x)(1 + x + x^2), divided by the monic x^2 + x + 1.
	q, rem := DivMonic(New(1, 0, 0, -1), New(1, 1, 1))
	if !Equal(q, New(1, -1)) || rem.Deg() != -1 {
		t.Errorf("(1 - x^3) / (1 + x + x^2) = %v rem %v", q, rem)
	}
}
