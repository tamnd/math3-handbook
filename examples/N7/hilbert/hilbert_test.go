package hilbert

import (
	"math"
	"math/big"
	"testing"
)

func rat(a, b int64) *big.Rat { return big.NewRat(a, b) }

func equal(p []*big.Rat, q ...*big.Rat) bool {
	if len(p) != len(q) {
		return false
	}
	for i := range p {
		if p[i].Cmp(q[i]) != 0 {
			return false
		}
	}
	return true
}

func TestGramSchmidtOrthogonal(t *testing.T) {
	v := GramSchmidt(10)
	for i := range v {
		for j := range v {
			ip := Inner(v[i], v[j])
			if i != j && ip.Sign() != 0 {
				t.Errorf("<v_%d, v_%d> = %v, want 0", i, j, ip)
			}
		}
		if v[i][i].Cmp(rat(1, 1)) != 0 {
			t.Errorf("v_%d has the leading coefficient %v, want 1", i, v[i][i])
		}
	}
	// v_2 = x^2 - 1/3 is a multiple of 3x^2 - 1.
	if !equal(v[2], rat(-1, 3), rat(0, 1), rat(1, 1)) {
		t.Errorf("v_2 = %v", v[2])
	}
}

func TestLegendre(t *testing.T) {
	cases := map[int][]*big.Rat{
		2: {rat(-1, 2), rat(0, 1), rat(3, 2)},
		3: {rat(0, 1), rat(-3, 2), rat(0, 1), rat(5, 2)},
		4: {rat(3, 8), rat(0, 1), rat(-15, 4), rat(0, 1), rat(35, 8)},
		5: {rat(0, 1), rat(15, 8), rat(0, 1), rat(-35, 4), rat(0, 1), rat(63, 8)},
	}
	for n, want := range cases {
		if got := Legendre(n); !equal(got, want...) {
			t.Errorf("P_%d = %v", n, got)
		}
	}
	for n := 0; n <= 10; n++ {
		p := Legendre(n)
		if got := Inner(p, p); got.Cmp(rat(2, int64(2*n+1))) != 0 {
			t.Errorf("||P_%d||^2 = %v, want 2/%d", n, got, 2*n+1)
		}
	}
	// The leading coefficient of P_10 is 20!/(2^10 (10!)^2) = 46189/256.
	if got := Legendre(10)[10]; got.Cmp(rat(46189, 256)) != 0 {
		t.Errorf("the leading coefficient of P_10 is %v", got)
	}
}

func TestBestQuadratic(t *testing.T) {
	c := Best(MonomialGram(2), AbsMoments(2))
	if !equal(c, rat(3, 16), rat(0, 1), rat(15, 16)) {
		t.Fatalf("best quadratic of |x| = %v, want 3/16 + 15/16 x^2", c)
	}
	// The error: ||f||^2 - <b, c> = 2/3 - 21/32 = 1/96.
	e := rat(2, 3)
	for i, b := range AbsMoments(2) {
		e.Sub(e, new(big.Rat).Mul(b, c[i]))
	}
	if e.Cmp(rat(1, 96)) != 0 {
		t.Errorf("the squared error is %v, want 1/96", e)
	}
	// Degree 10: the squared error is 147/524288.
	c = Best(MonomialGram(10), AbsMoments(10))
	e = rat(2, 3)
	for i, b := range AbsMoments(10) {
		e.Sub(e, new(big.Rat).Mul(b, c[i]))
	}
	if e.Cmp(rat(147, 524288)) != 0 {
		t.Errorf("the squared error of degree 10 is %v, want 147/524288", e)
	}
}

func TestGalerkin(t *testing.T) {
	one := func(float64) float64 { return 1 }
	if c := Galerkin(1, one); math.Abs(c[0]-3.0/26) > 1e-15 {
		t.Errorf("one hat: %v, want 3/26", c[0])
	}
	if c := Galerkin(2, one); math.Abs(c[0]-6.0/59) > 1e-15 || math.Abs(c[1]-6.0/59) > 1e-15 {
		t.Errorf("two hats: %v, want 6/59 twice", c)
	}
	exact := 1 - 1/math.Cosh(0.5) // u(1/2) = 0.11318...
	prev := math.Inf(1)
	for _, n := range []int{1, 3, 7, 15, 31, 63, 127} {
		c := Galerkin(n, one)
		err := math.Abs(c[n/2] - exact)
		if err >= prev/3 {
			t.Errorf("n = %d: the error %v at 1/2 does not fall fast enough", n, err)
		}
		prev = err
	}
	if prev > 1e-6 {
		t.Errorf("the error at 1/2 with 127 hats is %v", prev)
	}
	// The nodal values with 4 hats, symmetric about 1/2.
	c := Galerkin(4, one)
	if math.Abs(c[0]-c[3]) > 1e-15 || math.Abs(c[1]-c[2]) > 1e-15 || math.Abs(c[0]-0.073197) > 1e-6 {
		t.Errorf("four hats: %v", c)
	}
}
