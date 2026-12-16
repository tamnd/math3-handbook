package irreducible

import (
	"math/big"
	"math/rand"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A4/fpoly"
	"github.com/tamnd/math3-handbook/examples/A4/zpoly"
)

func primes(n int) []int {
	var ps []int
	for _, q := range primesUpTo(int64(n)) {
		ps = append(ps, int(q))
	}
	return ps
}

// The counts by search match Gauss's formula, and the first values over F_2
// are those of the figure a4-irrt-count.
func TestGaussCount(t *testing.T) {
	for _, c := range []struct{ p, n int }{{2, 10}, {3, 6}, {5, 4}, {7, 3}} {
		for n := 1; n <= c.n; n++ {
			if got, want := CountIrreducible(c.p, n), GaussCount(c.p, n); got != want {
				t.Errorf("p = %d, n = %d: search %d, formula %d", c.p, n, got, want)
			}
		}
	}
	want := []int{2, 1, 2, 3, 6, 9, 18, 30, 56, 99, 186, 335}
	for n := 1; n <= 12; n++ {
		if got := GaussCount(2, n); got != want[n-1] {
			t.Errorf("N_2(%d) = %d, want %d", n, got, want[n-1])
		}
	}
	if got := CountIrreducible(3, 3); got != 8 {
		t.Errorf("monic irreducible cubics over F_3: %d, want 8", got)
	}
}

// x^4 + 1 is irreducible over Q, by Eisenstein at 2 after the shift x -> x + 1,
// and it is reducible modulo every prime p <= 100 (prop:irrt-x4-plus-1).
func TestX4Plus1(t *testing.T) {
	f := zpoly.New(1, 0, 0, 0, 1)
	if !IsEisenstein(Shift(f, 1), 2) {
		t.Errorf("x^4 + 1 at x + 1: %v is not Eisenstein at 2", Shift(f, 1))
	}
	for _, p := range primes(100) {
		ds := FactorDegrees(f, p)
		if slices.Contains(ds, 4) || slices.Contains(ds, 3) {
			t.Errorf("x^4 + 1 modulo %d has the factor degrees %v", p, ds)
		}
		want := []int{2, 2}
		if p == 2 || p%8 == 1 {
			want = []int{1, 1, 1, 1}
		}
		if !slices.Equal(ds, want) {
			t.Errorf("x^4 + 1 modulo %d: degrees %v, want %v", p, ds, want)
		}
	}
}

// The examples of Sections 6.1 and 6.2 and of the exercises.
func TestModP(t *testing.T) {
	cases := []struct {
		name string
		f    zpoly.Poly
		p    int
		want []int
	}{
		{"x^5 - x - 1", zpoly.New(-1, -1, 0, 0, 0, 1), 2, []int{2, 3}},
		{"x^5 - x - 1", zpoly.New(-1, -1, 0, 0, 0, 1), 3, []int{5}},
		{"x^5 - x - 1", zpoly.New(-1, -1, 0, 0, 0, 1), 5, []int{5}},
		{"x^5 - x - 1", zpoly.New(-1, -1, 0, 0, 0, 1), 23, []int{1, 4}},
		{"x^5 - 5x + 12", zpoly.New(12, -5, 0, 0, 0, 1), 3, []int{1, 2, 2}},
		{"x^5 - 5x + 12", zpoly.New(12, -5, 0, 0, 0, 1), 7, []int{5}},
		{"x^3 - 2x + 7", zpoly.New(7, -2, 0, 1), 2, []int{1, 2}},
		{"x^3 - 2x + 7", zpoly.New(7, -2, 0, 1), 5, []int{3}},
		{"x^4 + x + 1", zpoly.New(1, 1, 0, 0, 1), 2, []int{4}},
		{"x^4 + x^2 + 1", zpoly.New(1, 0, 1, 0, 1), 2, []int{2, 2}},
		{"x^4 - 10x^2 + 1", zpoly.New(1, 0, -10, 0, 1), 3, []int{2, 2}},
	}
	for _, c := range cases {
		if got := FactorDegrees(c.f, c.p); !slices.Equal(got, c.want) {
			t.Errorf("%s modulo %d: degrees %v, want %v", c.name, c.p, got, c.want)
		}
	}
	// x^4 - 10x^2 + 1 is reducible modulo every prime up to 100 (an exercise).
	f := zpoly.New(1, 0, -10, 0, 1)
	for _, p := range primes(100) {
		if slices.Contains(FactorDegrees(f, p), 4) {
			t.Errorf("x^4 - 10x^2 + 1 is irreducible modulo %d", p)
		}
	}
	// x^p - x - 1 has no root in F_p and is irreducible there.
	for _, p := range []int{2, 3, 5, 7} {
		c := make([]int, p+1)
		c[0], c[1], c[p] = -1, -1, 1
		g := fpoly.New(p, c...)
		if !IsIrreducibleFp(g) {
			t.Errorf("x^%d - x - 1 is reducible over F_%d", p, p)
		}
	}
}

// Eisenstein's criterion, with and without a shift.
func TestEisenstein(t *testing.T) {
	if !IsEisenstein(zpoly.New(10, 15, 0, 0, 0, 3), 5) {
		t.Error("3x^5 + 15x + 10 is Eisenstein at 5")
	}
	if IsEisenstein(zpoly.New(10, 15, 0, 0, 0, 3), 3) {
		t.Error("3x^5 + 15x + 10 is not Eisenstein at 3")
	}
	if IsEisenstein(zpoly.New(4, 2, 1), 2) {
		t.Error("x^2 + 2x + 4 is not Eisenstein at 2, since 4 is divisible by 4")
	}
	for _, p := range primes(31) {
		phi := Cyclotomic(p)
		if IsEisenstein(phi, int64(p)) {
			t.Errorf("Phi_%d is Eisenstein without a shift", p)
		}
		q, a, ok := EisensteinSearch(phi, 3, 50)
		if !ok || a != 1 || q != int64(p) {
			t.Errorf("Phi_%d: search gives p = %d, a = %d, ok = %v", p, q, a, ok)
		}
	}
	// x^4 + 4 = (x^2 + 2x + 2)(x^2 - 2x + 2) is reducible, so no shift works.
	f := zpoly.New(4, 0, 0, 0, 1)
	if !f.Equal(zpoly.New(2, 2, 1).Mul(zpoly.New(2, -2, 1))) {
		t.Error("x^4 + 4 is not the product of its two quadratic factors")
	}
	if _, _, ok := EisensteinSearch(f, 10, 100); ok {
		t.Error("the search finds Eisenstein for the reducible x^4 + 4")
	}
	// Phi_9 = x^6 + x^3 + 1 needs the shift x -> x + 1, at the prime 3.
	if q, a, ok := EisensteinSearch(Cyclotomic(9), 3, 50); !ok || q != 3 || a != 1 {
		t.Errorf("Phi_9: p = %d, a = %d, ok = %v", q, a, ok)
	}
}

// The factors of FactorFp are monic and irreducible, and their product is
// the monic form of the polynomial. Trial division agrees with the test of
// Ben-Or in fpoly.
func TestFactorFp(t *testing.T) {
	rng := rand.New(rand.NewSource(6))
	for _, p := range []int{2, 3, 5, 7} {
		for k := 0; k < 200; k++ {
			n := 1 + rng.Intn(8)
			c := make([]int, n+1)
			for i := range c {
				c[i] = rng.Intn(p)
			}
			c[n] = 1 + rng.Intn(p-1)
			f := fpoly.New(p, c...)
			prod := fpoly.New(p, 1)
			for _, g := range FactorFp(f) {
				if g.Lead() != 1 || !IsIrreducibleFp(g) {
					t.Fatalf("FactorFp(%v) over F_%d has the factor %v", f, p, g)
				}
				prod = prod.Mul(g)
			}
			if !prod.Equal(f.Monic()) {
				t.Fatalf("FactorFp(%v) over F_%d: the product is %v", f, p, prod)
			}
		}
		for d := 1; d <= 5; d++ {
			for _, f := range Monics(p, d) {
				if IsIrreducibleFp(f) != fpoly.IsIrreducible(f) {
					t.Fatalf("%v over F_%d: trial division and Ben-Or disagree", f, p)
				}
			}
		}
	}
}

// Phi_105 has the coefficient -2 at x^7 and x^41; all Phi_n with n < 105
// have coefficients 0 and 1 and -1.
func TestCyclotomic(t *testing.T) {
	for n := 1; n < 105; n++ {
		for _, a := range Cyclotomic(n).Coeffs() {
			if a.CmpAbs(bigOne) > 0 {
				t.Fatalf("Phi_%d has the coefficient %v", n, a)
			}
		}
	}
	phi := Cyclotomic(105)
	if phi.Deg() != 48 {
		t.Errorf("deg Phi_105 = %d, want 48", phi.Deg())
	}
	for i := 0; i <= 48; i++ {
		a := phi.Coeff(i).Int64()
		if (i == 7 || i == 41) != (a == -2) {
			t.Errorf("Phi_105: coefficient %d at x^%d", a, i)
		}
	}
	// Shift x -> x + a by Horner agrees with evaluation.
	f := zpoly.New(3, -1, 4, 1, -5)
	g := Shift(f, 2)
	for x := int64(-3); x <= 3; x++ {
		if g.Eval(bigInt(x)).Cmp(f.Eval(bigInt(x+2))) != 0 {
			t.Errorf("Shift: g(%d) != f(%d)", x, x+2)
		}
	}
}

var bigOne = bigInt(1)

func bigInt(a int64) *big.Int { return big.NewInt(a) }

// TestCyclotomicModQ checks the factor degrees of Phi_n modulo a prime q
// that does not divide n: every factor has degree the order of q modulo n.
func TestCyclotomicModQ(t *testing.T) {
	for n := 1; n <= 30; n++ {
		phi := Cyclotomic(n)
		for _, q := range primes(50) {
			// Trial division tries q^k polynomials of degree k <= deg/2.
			work := 1
			for k := 0; 2*k <= phi.Deg() && work <= 1<<20; k++ {
				work *= q
			}
			if n%q == 0 || work > 1<<20 {
				continue
			}
			e, r := 1, q%n
			for r != 1%n {
				r = r * q % n
				e++
			}
			for _, d := range FactorDegrees(phi, q) {
				if d != e {
					t.Fatalf("Phi_%d mod %d: factor of degree %d, want %d", n, q, d, e)
				}
			}
		}
	}
	// Phi_8 = x^4 + 1: the order of an odd q modulo 8 is 1 or 2.
	if !slices.Equal(FactorDegrees(Cyclotomic(8), 3), []int{2, 2}) {
		t.Error("Phi_8 mod 3")
	}
	// Phi_5 modulo 2, 11 and 19: orders 4, 1 and 2.
	want := map[int][]int{2: {4}, 11: {1, 1, 1, 1}, 19: {2, 2}}
	for q, w := range want {
		if got := FactorDegrees(Cyclotomic(5), q); !slices.Equal(got, w) {
			t.Errorf("Phi_5 mod %d: %v, want %v", q, got, w)
		}
	}
}
