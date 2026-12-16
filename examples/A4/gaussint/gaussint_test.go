package gaussint

import (
	"math/rand/v2"
	"testing"
)

func randInt(r *rand.Rand, m int64) Int {
	return Int{r.Int64N(2*m+1) - m, r.Int64N(2*m+1) - m}
}

// Division with remainder: a = q b + r with N(r) <= N(b)/2.
func TestDivMod(t *testing.T) {
	r := rand.New(rand.NewPCG(1, 2))
	for range 20000 {
		a, b := randInt(r, 1000), randInt(r, 50)
		if b.IsZero() {
			continue
		}
		q, rem := DivMod(a, b)
		if q.Mul(b).Add(rem) != a || 2*rem.Norm() > b.Norm() {
			t.Fatalf("DivMod(%v, %v) = %v, %v", a, b, q, rem)
		}
	}
}

// The example of the chapter: the gcd of 11 + 3i and 1 + 8i is 2 + i, and
// the steps have remainders 2 - 4i and -1 + 2i.
func TestEuclidExample(t *testing.T) {
	a, b := New(11, 3), New(1, 8)
	q, r := DivMod(a, b)
	if q != New(1, -1) || r != New(2, -4) {
		t.Fatalf("first step: %v, %v", q, r)
	}
	q, r = DivMod(b, r)
	if q != New(-1, 1) || r != New(-1, 2) {
		t.Fatalf("second step: %v, %v", q, r)
	}
	d, s, u := ExtGCD(a, b)
	if d != New(2, 1) || s.Mul(a).Add(u.Mul(b)) != d {
		t.Fatalf("ExtGCD = %v, %v, %v", d, s, u)
	}
	if d := GCD(New(4, 7), New(2, -1)); d != One {
		t.Fatalf("gcd(4 + 7i, 2 - i) = %v", d)
	}
}

// Bezout: s a + t b = d, and d divides a and b, and d is normal.
func TestExtGCD(t *testing.T) {
	r := rand.New(rand.NewPCG(3, 4))
	for range 5000 {
		a, b := randInt(r, 500), randInt(r, 500)
		d, s, u := ExtGCD(a, b)
		if s.Mul(a).Add(u.Mul(b)) != d || d != d.Normal() {
			t.Fatalf("ExtGCD(%v, %v) = %v, %v, %v", a, b, d, s, u)
		}
		if !Divides(d, a) || !Divides(d, b) {
			t.Fatalf("%v does not divide %v and %v", d, a, b)
		}
		// a common factor c makes the gcd a multiple of c
		c := randInt(r, 20)
		if !c.IsZero() && !Divides(c, GCD(a.Mul(c), b.Mul(c))) {
			t.Fatalf("gcd of %v c and %v c with c = %v", a, b, c)
		}
	}
}

// IsPrime agrees with the definition of an irreducible element: a nonzero
// nonunit with no divisor d with 1 < N(d) < N(z).
func TestIsPrimeByDefinition(t *testing.T) {
	const m = 30
	for a := int64(-m); a <= m; a++ {
		for b := int64(-m); b <= m; b++ {
			z := New(a, b)
			if z.IsZero() || z.IsUnit() {
				if IsPrime(z) {
					t.Fatalf("%v is a unit or zero", z)
				}
				continue
			}
			irreducible := true
			for c := int64(-m); c <= m && irreducible; c++ {
				for e := int64(-m); e <= m; e++ {
					d := New(c, e)
					if n := d.Norm(); n > 1 && n < z.Norm() && Divides(d, z) {
						irreducible = false
						break
					}
				}
			}
			if IsPrime(z) != irreducible {
				t.Fatalf("IsPrime(%v) = %v", z, IsPrime(z))
			}
		}
	}
}

// A prime p of Z splits when p = 1 mod 4, ramifies when p = 2 and stays
// prime when p = 3 mod 4; so p is a sum of two squares exactly when p = 2 or
// p = 1 mod 4.
func TestSplitPrimes(t *testing.T) {
	for p := int64(2); p < 5000; p++ {
		if !isPrime64(p) {
			continue
		}
		if p%4 == 3 {
			if !IsPrime(New(p, 0)) {
				t.Fatalf("%d is not a Gaussian prime", p)
			}
			for a := int64(0); a*a <= p; a++ {
				for b := int64(0); a*a+b*b <= p; b++ {
					if a*a+b*b == p {
						t.Fatalf("%d = %d^2 + %d^2", p, a, b)
					}
				}
			}
			continue
		}
		pi := SplitPrime(p)
		a, b := TwoSquares(p)
		if pi.Norm() != p || a*a+b*b != p || !IsPrime(pi) || IsPrime(New(p, 0)) {
			t.Fatalf("p = %d: pi = %v, %d^2 + %d^2", p, pi, a, b)
		}
		if p > 2 && pi.IsAssociate(pi.Conj()) {
			t.Fatalf("p = %d: pi and its conjugate are associates", p)
		}
		if p == 2 && !pi.IsAssociate(pi.Conj()) {
			t.Fatal("1 + i and 1 - i are associates")
		}
	}
}

// The product of the factors gives back the number, and each factor is a
// normal Gaussian prime; for all z with |a|, |b| <= 60 and for random z of
// norm up to about 10^6.
func TestFactor(t *testing.T) {
	check := func(z Int) {
		u, fs := FactorInt(z)
		if !u.IsUnit() || Product(u, fs) != z {
			t.Fatalf("FactorInt(%v) = %v, %v", z, u, fs)
		}
		for _, f := range fs {
			if !IsPrime(f.P) || f.P != f.P.Normal() || f.E < 1 {
				t.Fatalf("FactorInt(%v): bad factor %v", z, f)
			}
		}
	}
	for a := int64(-60); a <= 60; a++ {
		for b := int64(-60); b <= 60; b++ {
			if a != 0 || b != 0 {
				check(New(a, b))
			}
		}
	}
	r := rand.New(rand.NewPCG(5, 6))
	for range 3000 {
		if z := randInt(r, 700); !z.IsZero() {
			check(z)
		}
	}
	u, fs := FactorInt(New(6, 0)) // 6 = -i (1 + i)^2 3
	if u != New(0, -1) || len(fs) != 2 || fs[0] != (Factor{New(1, 1), 2}) || fs[1] != (Factor{New(3, 0), 1}) {
		t.Fatalf("FactorInt(6) = %v, %v", u, fs)
	}
}

// The Gaussian primes of norm at most 400, as in the figure of the chapter.
func TestPrimes(t *testing.T) {
	ps := Primes(400)
	seen := map[Int]bool{}
	for _, z := range ps {
		if !IsPrime(z) || z.Norm() > 400 || seen[z] {
			t.Fatalf("Primes(400) holds %v", z)
		}
		seen[z] = true
	}
	n := 0
	for a := int64(-20); a <= 20; a++ {
		for b := int64(-20); b <= 20; b++ {
			if z := New(a, b); z.Norm() <= 400 && IsPrime(z) {
				n++
			}
		}
	}
	if n != len(ps) {
		t.Fatalf("Primes(400) has %d elements, the search finds %d", len(ps), n)
	}
	t.Logf("%d Gaussian primes of norm at most 400", n)
}

func TestString(t *testing.T) {
	for _, c := range []struct {
		z Int
		s string
	}{{New(3, 2), "3 + 2i"}, {New(2, -1), "2 - i"}, {New(0, -1), "-i"}, {New(-4, 0), "-4"}, {New(0, 7), "7i"}} {
		if c.z.String() != c.s {
			t.Fatalf("%v.String() = %q", c.z, c.z.String())
		}
	}
	if New(3, 2).Normal() != New(3, 2) || New(-2, 3).Normal() != New(3, 2) {
		t.Fatal("Normal")
	}
}

func TestPrimesAbove(t *testing.T) {
	for p := int64(2); p < 2000; p++ {
		if !isPrime64(p) {
			continue
		}
		prod := One
		for _, pi := range PrimesAbove(p) {
			if !IsPrime(pi) || !Divides(pi, New(p, 0)) {
				t.Fatalf("p = %d: %v", p, pi)
			}
			prod = prod.Mul(pi)
		}
		if p != 2 && !prod.IsAssociate(New(p, 0)) {
			t.Fatalf("p = %d: the product of the primes above p is %v", p, prod)
		}
	}
}
