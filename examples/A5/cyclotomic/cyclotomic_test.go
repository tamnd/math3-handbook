package cyclotomic

import (
	"math"
	"math/big"
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A4/irreducible"
	"github.com/tamnd/math3-handbook/examples/A4/zpoly"
)

// The table of the chapter: Phi_1 to Phi_12.
func TestTable(t *testing.T) {
	want := map[int]zpoly.Poly{
		1:  zpoly.New(-1, 1),
		2:  zpoly.New(1, 1),
		3:  zpoly.New(1, 1, 1),
		4:  zpoly.New(1, 0, 1),
		5:  zpoly.New(1, 1, 1, 1, 1),
		6:  zpoly.New(1, -1, 1),
		7:  zpoly.New(1, 1, 1, 1, 1, 1, 1),
		8:  zpoly.New(1, 0, 0, 0, 1),
		9:  zpoly.New(1, 0, 0, 1, 0, 0, 1),
		10: zpoly.New(1, -1, 1, -1, 1),
		11: zpoly.New(1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1),
		12: zpoly.New(1, 0, -1, 0, 1),
	}
	for n, f := range want {
		if !Phi(n).Equal(f) {
			t.Errorf("Phi_%d = %v, want %v", n, Phi(n), f)
		}
	}
}

// The product formula, the degree phi(n) and agreement with A4.
func TestProduct(t *testing.T) {
	for n := 1; n <= 60; n++ {
		p := zpoly.New(1)
		for d := 1; d <= n; d++ {
			if n%d == 0 {
				p = p.Mul(Phi(d))
			}
		}
		if !p.Equal(zpoly.Monomial(1, n).Sub(zpoly.New(1))) {
			t.Errorf("product over d | %d is not x^n - 1", n)
		}
		if Phi(n).Deg() != Totient(n) {
			t.Errorf("deg Phi_%d = %d, want %d", n, Phi(n).Deg(), Totient(n))
		}
		if !Phi(n).Equal(irreducible.Cyclotomic(n)) {
			t.Errorf("Phi_%d differs from A4", n)
		}
	}
}

// Phi_105 has the coefficient -2 at x^7 and x^41 and no other entry
// outside {-1, 0, 1}; every Phi_n with n < 105 has all its coefficients
// in {-1, 0, 1}.
func TestPhi105(t *testing.T) {
	f := Phi(105)
	var twos []int
	for i := 0; i <= f.Deg(); i++ {
		c := f.Coeff(i).Int64()
		if c < -2 || c > 1 {
			t.Errorf("Phi_105 has %d at x^%d", c, i)
		}
		if c == -2 {
			twos = append(twos, i)
		}
	}
	if !slices.Equal(twos, []int{7, 41}) {
		t.Errorf("-2 at %v, want [7 41]", twos)
	}
	for n := 1; n < 105; n++ {
		for _, c := range Phi(n).Coeffs() {
			if c.CmpAbs(big.NewInt(1)) > 0 {
				t.Errorf("Phi_%d has the coefficient %v", n, c)
			}
		}
	}
}

// Phi_n(1) is p for a prime power n = p^k and 1 for other n >= 2.
func TestValueAtOne(t *testing.T) {
	want := map[int]int64{2: 2, 3: 3, 4: 2, 5: 5, 6: 1, 8: 2, 9: 3, 10: 1, 12: 1, 15: 1, 16: 2, 25: 5, 30: 1}
	for n, v := range want {
		if got := Phi(n).Eval(big.NewInt(1)).Int64(); got != v {
			t.Errorf("Phi_%d(1) = %d, want %d", n, got, v)
		}
	}
	if Phi(7).Eval(big.NewInt(2)).Int64() != 127 || Phi(7).Eval(big.NewInt(3)).Int64() != 1093 {
		t.Error("Phi_7(2) or Phi_7(3)")
	}
}

// The periods of 17 and the quadratic period of 13.
func TestPeriods(t *testing.T) {
	cases := []struct {
		p, f int
		want []int64
	}{
		{17, 8, []int64{-4, 1, 1}},
		{17, 4, []int64{1, -1, -6, 1, 1}},
		{17, 2, []int64{1, -4, -10, 10, 15, -6, -7, 1, 1}},
		{13, 6, []int64{-3, 1, 1}},
		{7, 3, []int64{2, 1, 1}},
		{7, 2, []int64{-1, -2, 1, 1}},
		{5, 2, []int64{-1, 1, 1}},
	}
	for _, c := range cases {
		if got := PeriodPolynomial(c.p, c.f); !slices.Equal(got, c.want) {
			t.Errorf("periods of length %d for %d: %v, want %v", c.f, c.p, got, c.want)
		}
	}
	lam := Periods(17, 2)[0]
	if math.Abs(8*real(lam)-14.919555670469693) > 1e-12 || math.Abs(imag(lam)) > 1e-12 {
		t.Errorf("16 cos(2 pi/17) = %v", 8*real(lam))
	}
	xi := Periods(17, 4)
	eta0 := (-1 + math.Sqrt(17)) / 2
	if math.Abs(real(xi[0]+xi[2])-eta0) > 1e-12 || math.Abs(real(xi[0]*xi[2])+1) > 1e-12 {
		t.Error("xi0 + xi2 or xi0 xi2")
	}
	want := (-1 + math.Sqrt(17) + math.Sqrt(34-2*math.Sqrt(17))) / 4
	if math.Abs(real(xi[0])-want) > 1e-12 {
		t.Errorf("xi0 = %v, want %v", xi[0], want)
	}
}

// The predicted degrees match the factorization of A4 modulo q.
// small reports whether q^k <= 100000, so that factoring by trial division
// over the monic polynomials of degree up to k is quick.
func small(q, k int) bool {
	v := 1
	for range k {
		v *= q
		if v > 100000 {
			return false
		}
	}
	return true
}

func TestModQ(t *testing.T) {
	primes := []int{2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47}
	for n := 1; n <= 30; n++ {
		for _, q := range primes {
			if n%q == 0 || !small(q, Totient(n)/2) {
				continue // trial division would try too many divisors
			}
			if got := irreducible.FactorDegrees(Phi(n), q); !slices.Equal(got, ModQDegrees(n, q)) {
				t.Errorf("Phi_%d mod %d: %v, want %v", n, q, got, ModQDegrees(n, q))
			}
		}
	}
	orders := map[int]int{2: 3, 3: 6, 5: 6, 11: 3, 13: 2, 17: 6, 19: 6, 23: 3, 29: 1, 31: 6, 37: 3, 41: 2, 43: 1, 47: 6}
	for q, e := range orders {
		if MultOrder(q, 7) != e {
			t.Errorf("order of %d mod 7 = %d, want %d", q, MultOrder(q, 7), e)
		}
	}
}

// A prime factor q of Phi_n(a) with q not dividing n is 1 mod n.
func TestPrimeFactors(t *testing.T) {
	for n := 2; n <= 20; n++ {
		for a := int64(2); a <= 6; a++ {
			v := Phi(n).Eval(big.NewInt(a)).Int64()
			for q := int64(2); q*q <= v; q++ {
				for v%q == 0 {
					if int64(n)%q != 0 && q%int64(n) != 1 {
						t.Errorf("%d divides Phi_%d(%d)", q, n, a)
					}
					v /= q
				}
			}
			if v > 1 && int64(n)%v != 0 && v%int64(n) != 1 {
				t.Errorf("%d divides Phi_%d(%d)", v, n, a)
			}
		}
	}
	if Phi(7).Eval(big.NewInt(7)).Int64() != 29*4733 {
		t.Error("Phi_7(7)")
	}
}
