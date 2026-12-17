package gf

import (
	"testing"

	"github.com/tamnd/math3-handbook/examples/A4/fpoly"
)

// The fields of the chapter: F_8, F_16, F_9 = F_3[i] and F_4.
var (
	f8  = fpoly.NewQuotient(fpoly.New(2, 1, 1, 0, 1))    // x^3 + x + 1
	f16 = fpoly.NewQuotient(fpoly.New(2, 1, 1, 0, 0, 1)) // x^4 + x + 1
	f9  = fpoly.NewQuotient(fpoly.New(3, 1, 0, 1))       // x^2 + 1, x is i
)

func TestFields(t *testing.T) {
	for _, q := range []fpoly.Quotient{f8, f16, f9} {
		if !q.IsField() || !Rabin(q.F) {
			t.Errorf("%v is not a field", q)
		}
	}
	// In F_8 the inverse of x^2 + 1 is x: x^3 + x = 1, since x^3 = x + 1.
	inv, _ := f8.Inv(fpoly.New(2, 1, 0, 1))
	if !inv.Equal(fpoly.X(2)) {
		t.Errorf("1/(x^2 + 1) in F_8 is %v, not x", inv)
	}
}

func TestGenerators(t *testing.T) {
	// x generates F_8^x and F_16^x; 1 + i generates F_9^x, with order 8.
	if !IsGenerator(f8, fpoly.X(2)) || !IsGenerator(f16, fpoly.X(2)) {
		t.Error("x does not generate F_8^x or F_16^x")
	}
	if g := fpoly.New(3, 1, 1); !IsGenerator(f9, g) || f9.Order(g) != 8 {
		t.Error("1 + i does not generate F_9^x")
	}
	if !f9.Pow(fpoly.New(3, 1, 1), 2).Equal(fpoly.New(3, 0, 2)) {
		t.Error("(1 + i)^2 is not 2i")
	}
	// the number of generators is phi(q - 1)
	for _, q := range []fpoly.Quotient{f8, f16, f9} {
		if Generators(q) != Phi(q.Size()-1) {
			t.Errorf("%v has %d generators, not phi = %d", q, Generators(q), Phi(q.Size()-1))
		}
	}
	if Phi(15) != 8 || Phi(31) != 30 || Phi(255) != 128 {
		t.Error("phi")
	}
	// 2 generates F_13^x, as the class of 2 in F_13[x]/(x)
	f13 := fpoly.NewQuotient(fpoly.New(13, 0, 1))
	if g := Generator(f13); g.Coeff(0) != 2 {
		t.Errorf("the first generator of F_13^x is %v, not 2", g)
	}
	// in F_16 the class x^5 has order 3: F_4^x = {1, x^5, x^10}
	if f16.Order(f16.Pow(fpoly.X(2), 5)) != 3 {
		t.Error("x^5 in F_16 does not have order 3")
	}
}

func TestRabinCounts(t *testing.T) {
	// 99 monic irreducibles of degree 10 over F_2, 48 of degree 5 over F_3
	if n := len(Irreducibles(2, 10)); n != 99 || CountIrreducible(2, 10) != 99 {
		t.Errorf("degree 10 over F_2: %d", n)
	}
	if (1024-32-4+2)/10 != 99 {
		t.Error("Gauss's formula for n = 10")
	}
	if n := len(Irreducibles(3, 5)); n != 48 || CountIrreducible(3, 5) != 48 {
		t.Errorf("degree 5 over F_3: %d", n)
	}
	// Rabin agrees with the test of A4 for every monic of degree <= 8 over F_2
	for d := 1; d <= 8; d++ {
		for _, f := range Monics(2, d) {
			if Rabin(f) != fpoly.IsIrreducible(f) {
				t.Errorf("Rabin and Ben-Or differ on %v", f)
			}
		}
	}
	// x^4 + 1 = (x + 1)^4 over F_2 fails the first condition: it does not divide x^16 - x
	if Rabin(fpoly.New(2, 1, 0, 0, 0, 1)) {
		t.Error("x^4 + 1 is reducible")
	}
}

// TestPrimitiveTable is the Compute exercise: the irreducible polynomials
// of degree n <= 8 over F_2, and those for which x generates the group of
// units, the primitive ones, phi(2^n - 1)/n of them.
func TestPrimitiveTable(t *testing.T) {
	irr := []int{2, 1, 2, 3, 6, 9, 18, 30}
	prim := []int{1, 1, 2, 2, 6, 6, 18, 16}
	for n := 1; n <= 8; n++ {
		fs := Irreducibles(2, n)
		c := 0
		for _, f := range fs {
			if IsGenerator(fpoly.NewQuotient(f), fpoly.X(2)) {
				c++
			}
		}
		if len(fs) != irr[n-1] || c != prim[n-1] || c != Phi((1<<n)-1)/n {
			t.Errorf("n = %d: %d irreducible, %d primitive", n, len(fs), c)
		}
	}
}

func TestFrobenius(t *testing.T) {
	x := fpoly.X(2)
	// the minimal polynomials of x^3, x^5 and x^7 in F_16
	cases := []struct {
		k int
		m fpoly.Poly
	}{
		{1, fpoly.New(2, 1, 1, 0, 0, 1)}, // x^4 + x + 1
		{3, fpoly.New(2, 1, 1, 1, 1, 1)}, // x^4 + x^3 + x^2 + x + 1
		{5, fpoly.New(2, 1, 1, 1)},       // x^2 + x + 1
		{7, fpoly.New(2, 1, 0, 0, 1, 1)}, // x^4 + x^3 + 1
	}
	for _, c := range cases {
		a := f16.Pow(x, c.k)
		if m := MinPoly(f16, a); !m.Equal(c.m) {
			t.Errorf("the minimal polynomial of x^%d is %v, not %v", c.k, m, c.m)
		}
	}
	// the orbit sizes of Frobenius on F_16: 1, 1, 2, 4, 4, 4
	seen := map[int]bool{}
	var sizes []int
	for i := range 16 {
		if seen[i] {
			continue
		}
		orb := Conjugates(f16, f16.Elem(i))
		for _, b := range orb {
			seen[f16.Index(b)] = true
		}
		sizes = append(sizes, len(orb))
	}
	count := map[int]int{}
	for _, s := range sizes {
		count[s]++
	}
	if count[1] != 2 || count[2] != 1 || count[4] != 3 || len(sizes) != 6 {
		t.Errorf("the orbits of Frobenius on F_16 have sizes %v", sizes)
	}
	// the product of the minimal polynomials is x^16 - x
	prod := fpoly.New(2, 1)
	for _, f := range append(append(Irreducibles(2, 1), Irreducibles(2, 2)...), Irreducibles(2, 4)...) {
		prod = prod.Mul(f)
	}
	if !prod.Equal(fpoly.Monomial(2, 1, 16).Sub(x)) {
		t.Errorf("the product is %v", prod)
	}
}

func TestSubfields(t *testing.T) {
	// F_4096 = F_2[x]/(f) for the first irreducible f of degree 12. The fixed
	// points of a -> a^(2^m) form the subfield of order 2^gcd(m, 12).
	q := fpoly.NewQuotient(Irreducibles(2, 12)[0])
	want := map[int]int{1: 2, 2: 4, 3: 8, 4: 16, 5: 2, 6: 64, 8: 16, 12: 4096}
	for m, n := range want {
		if c := FixedCount(q, m); c != n {
			t.Errorf("a^(2^%d) = a has %d solutions, not %d", m, c, n)
		}
	}
}

func TestLFSR(t *testing.T) {
	// the register of x^4 + x + 1 from 1000 runs through all 15 nonzero states
	f := fpoly.New(2, 1, 1, 0, 0, 1)
	if Period(f, []int{1, 0, 0, 0}) != 15 {
		t.Error("the period of x^4 + x + 1 is not 15")
	}
	if s := Step(f, []int{0, 0, 0, 1}); s[0] != 1 || s[1] != 1 || s[2] != 0 || s[3] != 0 {
		t.Errorf("the step from 0001 gives %v, not 1100", s)
	}
	// for each feedback polynomial of degree 4 with f(0) = 1, the period from
	// 1000 is the order of x modulo f
	want := map[string]int{
		"x^4 + x + 1": 15, "x^4 + x^3 + 1": 15, "x^4 + x^3 + x^2 + x + 1": 5,
		"x^4 + x^2 + 1": 6, "x^4 + 1": 4, "x^4 + x^3 + x + 1": 6,
		"x^4 + x^2 + x + 1": 7, "x^4 + x^3 + x^2 + 1": 7,
	}
	for _, g := range Monics(2, 4) {
		if g.Coeff(0) == 0 {
			continue
		}
		per := Period(g, []int{1, 0, 0, 0})
		ord := fpoly.NewQuotient(g).Order(fpoly.X(2))
		if per != ord || per != want[g.String()] {
			t.Errorf("%v: period %d, order %d", g, per, ord)
		}
	}
}

func TestAES(t *testing.T) {
	if InvByte(0x53) != 0xCA || MulByte(0x53, 0xCA) != 1 {
		t.Error("the inverse of 0x53 is not 0xCA")
	}
	if MulByte(0x57, 0x83) != 0xC1 { // the example of FIPS 197
		t.Error("0x57 times 0x83 is not 0xC1")
	}
	// MulByte agrees with the quotient ring of A4 on all pairs
	q := fpoly.NewQuotient(fpoly.New(2, 1, 1, 0, 1, 1, 0, 0, 0, 1))
	for a := range 256 {
		for b := range 256 {
			if int(MulByte(byte(a), byte(b))) != q.Index(q.Mul(q.Elem(a), q.Elem(b))) {
				t.Fatalf("%02x times %02x", a, b)
			}
		}
	}
	if !Rabin(q.F) || !IsGenerator(q, fpoly.New(2, 1, 1)) || IsGenerator(q, fpoly.X(2)) {
		t.Error("x + 1, not x, generates F_256^x")
	}
}

// TestExercises checks numbers in the exercises.
func TestExercises(t *testing.T) {
	// x^4 + 1 is reducible over F_p for every small prime p
	for _, p := range []int{2, 3, 5, 7, 11, 13, 17, 19, 23} {
		if fpoly.IsIrreducible(fpoly.New(p, 1, 0, 0, 0, 1)) {
			t.Errorf("x^4 + 1 is irreducible over F_%d", p)
		}
	}
	// F_32^x has 30 generators, as 31 is prime
	if f32 := fpoly.NewQuotient(Irreducibles(2, 5)[0]); Generators(f32) != 30 {
		t.Error("F_32")
	}
	// every element of F_9 is a sum of two squares
	sq := map[int]bool{}
	for _, a := range f9.Elements() {
		sq[f9.Index(f9.Mul(a, a))] = true
	}
	for _, c := range f9.Elements() {
		ok := false
		for s := range sq {
			if sq[f9.Index(f9.Sub(c, f9.Elem(s)))] {
				ok = true
			}
		}
		if !ok {
			t.Errorf("%v is not a sum of two squares in F_9", c)
		}
	}
}
