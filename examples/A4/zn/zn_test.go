package zn

import "testing"

func gcd(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

func phi(n int) int {
	c := 0
	for a := 1; a <= n; a++ {
		if gcd(a, n) == 1 {
			c++
		}
	}
	return c
}

// rad returns the product of the distinct primes that divide n.
func rad(n int) int {
	r := 1
	for p := 2; p*p <= n; p++ {
		if n%p == 0 {
			r *= p
			for n%p == 0 {
				n /= p
			}
		}
	}
	if n > 1 {
		r *= n
	}
	return r
}

func omega(n int) int {
	c := 0
	for p := 2; p*p <= n; p++ {
		if n%p == 0 {
			c++
			for n%p == 0 {
				n /= p
			}
		}
	}
	if n > 1 {
		c++
	}
	return c
}

func divisors(n int) int {
	c := 0
	for d := 1; d <= n; d++ {
		if n%d == 0 {
			c++
		}
	}
	return c
}

func TestChapterCounts(t *testing.T) {
	if c := New(12).Count(); c.Units != 4 {
		t.Errorf("Z/12 has %d units, want 4", c.Units)
	}
	if c := New(72).Count(); c.Nilpotents != 12 {
		t.Errorf("Z/72 has %d nilpotents, want 12", c.Nilpotents)
	}
	if c := New(30).Count(); c.Idempotents != 8 {
		t.Errorf("Z/30 has %d idempotents, want 8", c.Idempotents)
	}
	// The opening figure: Z/12 has 4 units, 7 zero divisors and 0.
	if c := New(12).Count(); c.ZeroDivisors != 7 {
		t.Errorf("Z/12 has %d zero divisors, want 7", c.ZeroDivisors)
	}
	// Exercise: Z/18 has 6 units and 11 zero divisors.
	if c := New(18).Count(); c.Units != 6 || c.ZeroDivisors != 11 {
		t.Errorf("Z/18 counts = %+v, want 6 units and 11 zero divisors", c)
	}
}

func TestUnitOrZeroDivisor(t *testing.T) {
	// prop:rng-zn-unit-or-zero-divisor, and the formulas for the counts.
	for n := 2; n <= 100; n++ {
		r := New(n)
		for _, k := range r.Classify() {
			if k.Elem != 0 && k.Unit == k.ZeroDivisor {
				t.Fatalf("Z/%d: %d is a unit %v, a zero divisor %v", n, k.Elem, k.Unit, k.ZeroDivisor)
			}
			if k.Unit && r.Mul(k.Elem, k.Inverse) != 1 {
				t.Fatalf("Z/%d: %d * %d != 1", n, k.Elem, k.Inverse)
			}
			if k.Unit != (gcd(k.Elem, n) == 1) {
				t.Fatalf("Z/%d: %d unit %v, gcd %d", n, k.Elem, k.Unit, gcd(k.Elem, n))
			}
			if k.Nilpotent != (k.Elem%rad(n) == 0) {
				t.Fatalf("Z/%d: %d nilpotent %v, rad %d", n, k.Elem, k.Nilpotent, rad(n))
			}
		}
		c := r.Count()
		if c.Units != phi(n) || c.ZeroDivisors != n-1-phi(n) {
			t.Errorf("Z/%d: %+v, phi = %d", n, c, phi(n))
		}
		if c.Nilpotents != n/rad(n) {
			t.Errorf("Z/%d: %d nilpotents, want %d", n, c.Nilpotents, n/rad(n))
		}
		if c.Idempotents != 1<<omega(n) {
			t.Errorf("Z/%d: %d idempotents, want %d", n, c.Idempotents, 1<<omega(n))
		}
	}
}

func TestZeroRing(t *testing.T) {
	c := New(1).Count()
	if c.Units != 1 || c.ZeroDivisors != 0 || c.Nilpotents != 1 || c.Idempotents != 1 {
		t.Errorf("Z/1 counts = %+v", c)
	}
}

func TestInverse(t *testing.T) {
	r := New(26)
	if inv, ok := r.Inverse(7); !ok || inv != 15 {
		t.Errorf("1/7 in Z/26 = %d, %v; want 15", inv, ok)
	}
	if _, ok := r.Inverse(13); ok {
		t.Error("13 is a unit in Z/26")
	}
	if inv, ok := r.Inverse(-1); !ok || inv != 25 {
		t.Errorf("1/(-1) in Z/26 = %d, %v; want 25", inv, ok)
	}
	if g, s, u := ExtGCD(240, 46); g != 2 || s*240+u*46 != 2 {
		t.Errorf("ExtGCD(240, 46) = %d, %d, %d", g, s, u)
	}
}

func TestIdeals(t *testing.T) {
	for n := 1; n <= 100; n++ {
		r := New(n)
		ids := r.Ideals()
		if len(ids) != divisors(n) {
			t.Fatalf("Z/%d has %d ideals, want %d", n, len(ids), divisors(n))
		}
		for _, id := range ids {
			if len(id.Elems) != n/id.D {
				t.Fatalf("Z/%d: the ideal (%d) has %d elements", n, id.D, len(id.Elems))
			}
		}
		// Each principal ideal (a) is the ideal of gcd(a, n).
		for a := 0; a < n; a++ {
			g := gcd(a, n)
			if g == 0 {
				g = n
			}
			if got := r.Generated(a); len(got) != n/g {
				t.Fatalf("Z/%d: (%d) has %d elements, want %d", n, a, len(got), n/g)
			}
		}
	}
	if got := len(New(24).Ideals()); got != 8 {
		t.Errorf("Z/24 has %d ideals, want 8", got)
	}
}
