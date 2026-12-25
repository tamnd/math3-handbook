package cyclotomic

import (
	"math/big"
	"slices"
	"testing"
)

func primes(from, to int64) []int64 {
	var ps []int64
	for p := from; p <= to; p++ {
		if p > 1 && big.NewInt(p).ProbablyPrime(20) {
			ps = append(ps, p)
		}
	}
	return ps
}

// bernoulli returns B_0, ..., B_n as exact fractions.
func bernoulli(n int64) []*big.Rat {
	b := []*big.Rat{big.NewRat(1, 1)}
	for k := int64(1); k <= n; k++ {
		sum := new(big.Rat)
		for j := int64(0); j < k; j++ {
			c := new(big.Rat).SetInt(new(big.Int).Binomial(k+1, j))
			sum.Add(sum, c.Mul(c, b[j]))
		}
		b = append(b, sum.Mul(sum, big.NewRat(-1, k+1)))
	}
	return b
}

func TestBernoulli(t *testing.T) {
	b := bernoulli(110)
	want := map[int]string{1: "-1/2", 2: "1/6", 3: "0/1", 4: "-1/30", 6: "1/42", 8: "-1/30",
		10: "5/66", 12: "-691/2730", 14: "7/6", 16: "-3617/510", 18: "43867/798", 20: "-174611/330"}
	for k, w := range want {
		if b[k].String() != w {
			t.Errorf("B_%d = %s, want %s", k, b[k], w)
		}
	}
	if s := b[32].Num().String(); s != "-7709321041217" || 37*683*305065927 != 7709321041217 {
		t.Errorf("numerator of B_32 is %s", s)
	}
	for _, p := range []int64{5, 7, 37, 59, 67, 101, 103} { // exact against modulo p
		for k, x := range BernoulliMod(p) {
			num := new(big.Int).Mod(b[k].Num(), big.NewInt(p)).Int64()
			den := new(big.Int).Mod(b[k].Denom(), big.NewInt(p)).Int64()
			if (x*den-num)%p != 0 {
				t.Errorf("B_%d modulo %d is wrong", k, p)
			}
		}
	}
	if x := BernoulliMod(7); x[2] != 6 || x[4] != 3 {
		t.Errorf("B_2, B_4 modulo 7 are %d, %d", x[2], x[4])
	}
}

func TestIrregular(t *testing.T) {
	want := map[int64][]int64{37: {32}, 59: {44}, 67: {58}, 101: {68}, 103: {24}, 131: {22}, 149: {130}, 157: {62, 110}}
	for _, p := range primes(3, 200) {
		if got := Irregular(p); !slices.Equal(got, want[p]) {
			t.Errorf("p = %d: %v, want %v", p, got, want[p])
		}
	}
	if n := len(primes(3, 200)); n != 45 {
		t.Errorf("%d odd primes below 200", n)
	}
	if n := len(primes(3, 100)); n != 24 {
		t.Errorf("%d odd primes below 100", n)
	}
	ps, irregular := primes(5, 1000), 0
	count := map[int][]int64{}
	for _, p := range ps {
		if ks := Irregular(p); len(ks) > 0 {
			irregular++
			count[len(ks)] = append(count[len(ks)], p)
		}
	}
	if len(ps) != 166 || irregular != 64 {
		t.Errorf("%d irregular among %d", irregular, len(ps))
	}
	if len(count[1]) != 50 || !slices.Equal(count[3], []int64{491, 617, 647}) ||
		!slices.Equal(count[2], []int64{157, 353, 379, 467, 547, 587, 631, 673, 691, 809, 929}) {
		t.Errorf("numbers of indices: %v", count)
	}
	if got := Irregular(691); !slices.Equal(got, []int64{12, 200}) {
		t.Errorf("691: %v", got)
	}
	if got := Irregular(3617); !slices.Contains(got, 16) {
		t.Errorf("3617: %v", got)
	}
}

func TestJacobi(t *testing.T) {
	for _, c := range [][4]int64{{7, 1, 1, 6}, {13, -5, 1, 6}, {19, 7, 1, 24}, {31, 4, 2, 33}, {37, -11, 1, 24}, {61, 1, 3, 60}} {
		n, A, B := CubicCount(c[0])
		if A != c[1] || max(B, -B) != c[2] || n != c[3] {
			t.Errorf("p = %d: points %d, A = %d, B = %d", c[0], n, A, B)
		}
	}
	if a, b := Jacobi(7); a != -1 || b != -3 {
		t.Errorf("J for 7 is %d + %d omega", a, b)
	}
	var twoIsCube []int64
	for _, p := range primes(2, 600) {
		if p%3 != 1 {
			if n := PointsByList(p); n != p {
				t.Errorf("p = %d: %d points", p, n)
			}
			continue
		}
		a, b := Jacobi(p)
		n, A, B := CubicCount(p)
		if a*a-a*b+b*b != p || b%3 != 0 || 4*p != A*A+27*B*B || (A-1)%3 != 0 || n != PointsByList(p) {
			t.Errorf("p = %d fails", p)
		}
		cube := false
		for x := int64(1); x < p; x++ {
			cube = cube || x*x%p*x%p == 2
		}
		if cube != (A%2 == 0) {
			t.Errorf("p = %d: 2 is a cube: %v, A = %d", p, cube, A)
		}
		if cube && p < 150 {
			twoIsCube = append(twoIsCube, p)
		}
	}
	if !slices.Equal(twoIsCube, []int64{31, 43, 109, 127}) {
		t.Errorf("2 is a cube modulo %v", twoIsCube)
	}
}

func TestDiscriminant(t *testing.T) {
	want := map[int64]int64{1: 1, 2: 1, 3: -3, 4: -4, 5: 125, 6: -3, 7: -16807, 8: 256, 9: -19683, 12: 144,
		15: 1265625, 16: 16777216, 20: 4000000}
	for n, w := range want {
		if d, ok := Discriminant(n); !ok || d != w {
			t.Errorf("n = %d: %d, want %d", n, d, w)
		}
	}
}

func TestSplitting(t *testing.T) {
	for _, c := range [][5]int64{{2, 12, 2, 2, 1}, {3, 12, 2, 2, 1}, {5, 12, 1, 2, 2}, {3, 15, 2, 4, 1}, {5, 15, 4, 2, 1},
		{2, 15, 1, 4, 2}, {2, 28, 2, 3, 2}, {2, 23, 1, 11, 2}, {2, 7, 1, 3, 2}, {2, 5, 1, 4, 1}, {11, 5, 1, 1, 4},
		{2, 20, 2, 4, 1}, {3, 20, 1, 4, 2}, {5, 20, 4, 1, 2}, {7, 20, 1, 4, 2}, {7, 5, 1, 4, 1}} {
		if e, f, g := Splitting(c[0], c[1]); e != c[2] || f != c[3] || g != c[4] {
			t.Errorf("p = %d, n = %d: %d %d %d", c[0], c[1], e, f, g)
		}
	}
	for n := int64(1); n < 60; n++ {
		for _, p := range primes(2, 60) {
			if e, f, g := Splitting(p, n); e*f*g != EulerPhi(n) {
				t.Errorf("p = %d, n = %d: efg is wrong", p, n)
			}
		}
	}
}

// TestPowers checks the congruences for the exponents 3, 5 and 7.
func TestPowers(t *testing.T) {
	power := func(a, n, m int64) int64 {
		x := int64(1)
		for ; n > 0; n-- {
			x = x * a % m
		}
		return x
	}
	solvable := func(p, m int64) bool { // x^p + y^p = z^p modulo m, all prime to m
		ps := map[int64]bool{}
		for a := int64(1); a < m; a++ {
			if gcd(a, m) == 1 {
				ps[power(a, p, m)] = true
			}
		}
		for a := range ps {
			for b := range ps {
				if ps[(a+b)%m] {
					return true
				}
			}
		}
		return false
	}
	for _, c := range []struct {
		p, m int64
		want bool
	}{{3, 9, false}, {5, 25, false}, {7, 49, true}, {5, 11, false}, {7, 29, false}} {
		if solvable(c.p, c.m) != c.want {
			t.Errorf("exponent %d modulo %d", c.p, c.m)
		}
	}
	if (1+power(2, 7, 49))%49 != 31 || power(3, 7, 49) != 31 {
		t.Error("1 + 2^7 and 3^7 modulo 49")
	}
	if 17*17*17+37*37*37 != 6*21*21*21 {
		t.Error("17^3 + 37^3")
	}
}

// TestNorms checks (x^5 + y^5)/(x + y) = N(x + zeta_5 y).
func TestNorms(t *testing.T) {
	for _, c := range [][3]int64{{2, 1, 11}, {3, 2, 55}, {3, 1, 61}, {4, 1, 205}} {
		x, y := c[0], c[1]
		if n := (x*x*x*x*x + y*y*y*y*y) / (x + y); n != c[2] {
			t.Errorf("norm of %d + %d zeta is %d", x, y, n)
		}
	}
}
