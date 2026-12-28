package derham

import (
	"math/big"
	"math/rand/v2"
	"testing"
)

// check compares the class with the wanted coordinates.
func check(t *testing.T, name string, got []*big.Rat, want ...string) {
	t.Helper()
	if len(got) != len(want) {
		t.Fatalf("%s: %d coordinates, want %d", name, len(got), len(want))
	}
	for i, w := range want {
		if got[i].RatString() != w {
			t.Errorf("%s: coordinate %d is %s, want %s", name, i, got[i].RatString(), w)
		}
	}
}

// TestGenusTwo has the numbers of the text and of the exercises for y^2 = x^5 + 1.
func TestGenusTwo(t *testing.T) {
	f := []int64{1, 0, 0, 0, 0, 1}
	check(t, "x^3", Reduce(f, 2, 1, 3), "0", "0", "0", "1")
	check(t, "x^4", Reduce(f, 2, 1, 4), "0", "0", "0", "0")
	check(t, "x^5", Reduce(f, 2, 1, 5), "-2/7", "0", "0", "0")
	check(t, "x^6", Reduce(f, 2, 1, 6), "0", "-4/9", "0", "0")
	check(t, "x^8", Reduce(f, 2, 1, 8), "0", "0", "0", "-8/13")
	check(t, "x^9", Reduce(f, 2, 1, 9), "0", "0", "0", "0")
	check(t, "x^13", Reduce(f, 2, 1, 13), "0", "0", "0", "144/299")
}

// TestGenusThree has the classes for y^2 = x^7 - x + 1 in the exercise on pole orders.
func TestGenusThree(t *testing.T) {
	f := []int64{1, -1, 0, 0, 0, 0, 0, 1}
	check(t, "x^6", Reduce(f, 2, 1, 6), "1/7", "0", "0", "0", "0", "0")
	check(t, "x^7", Reduce(f, 2, 1, 7), "-2/9", "1/3", "0", "0", "0", "0")
	check(t, "x^12", Reduce(f, 2, 1, 12), "13/133", "0", "0", "0", "0", "-12/19")
	for n := 6; n <= 12; n++ {
		// Every denominator divides the product of the numbers 2i - 5 with 6 <= i <= n.
		product := big.NewInt(1)
		for i := 6; i <= n; i++ {
			product.Mul(product, big.NewInt(int64(2*i-5)))
		}
		for _, c := range Reduce(f, 2, 1, n) {
			if new(big.Int).Rem(product, c.Denom()).Sign() != 0 {
				t.Errorf("x^%d: denominator %s", n, c.Denom())
			}
		}
	}
}

// TestExact checks that the differentials of x^m y^(r-j) have the class 0, for random curves.
func TestExact(t *testing.T) {
	g := rand.New(rand.NewPCG(14, 10))
	for range 200 {
		e, r := 2+g.IntN(5), 2+g.IntN(4)
		j, m := 1+g.IntN(r-1), g.IntN(8)
		f := make([]int64, e+1)
		for i := range f {
			f[i] = int64(g.IntN(11) - 5)
		}
		f[e] = 1 + int64(g.IntN(3))
		// The form m x^(m-1) f + (r-j)/r x^m f', term by term.
		sum := make([]*big.Rat, e-1)
		for i := range sum {
			sum[i] = new(big.Rat)
		}
		add := func(c *big.Rat, n int) {
			if c.Sign() == 0 {
				return
			}
			for i, v := range Reduce(f, r, j, n) {
				sum[i].Add(sum[i], new(big.Rat).Mul(c, v))
			}
		}
		for i := range f {
			add(big.NewRat(int64(m)*f[i], 1), m+i-1)
			add(big.NewRat(int64((r-j)*i)*f[i], int64(r)), m+i-1)
		}
		for i, v := range sum {
			if v.Sign() != 0 {
				t.Fatalf("f = %v, r = %d, j = %d, m = %d: coordinate %d is %s", f, r, j, m, i, v)
			}
		}
	}
}

// TestDimension compares with the genus: y^2 = f with odd degree 2g + 1 has 2g classes, and y^3 = x^4 + 1 has 6.
func TestDimension(t *testing.T) {
	for g := 1; g < 6; g++ {
		if d := Dimension(2*g+1, 2); d != 2*g {
			t.Errorf("genus %d: %d", g, d)
		}
	}
	if d := Dimension(4, 3); d != 6 {
		t.Errorf("y^3 = x^4 + 1: %d", d)
	}
}

// TestSurface compares the Hodge numbers with the table of the text, and with a count of monomials for the surface
// x_0^s + ... + x_3^s = 0: the classes of type (1,1) are one for the hyperplane and one for each monomial of degree
// 2s - 4 with all exponents at most s - 2.
func TestSurface(t *testing.T) {
	h02 := []int{0, 0, 0, 1, 4, 10, 20}
	h11 := []int{1, 2, 7, 20, 45, 86, 147}
	total := []int{1, 2, 7, 22, 53, 106, 187}
	for s := 1; s <= 7; s++ {
		p, m := Surface(s)
		count := 1
		for a := 0; a <= s-2; a++ {
			for b := 0; b <= s-2; b++ {
				for c := 0; c <= s-2; c++ {
					if d := 2*s - 4 - a - b - c; d >= 0 && d <= s-2 {
						count++
					}
				}
			}
		}
		if p != h02[s-1] || m != h11[s-1] || m != count || m != s*(2*s*s-6*s+7)/3 || 2*p+m != total[s-1] {
			t.Errorf("degree %d: %d, %d, count %d", s, p, m, count)
		}
	}
}
