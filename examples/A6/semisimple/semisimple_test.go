package semisimple

import (
	"slices"
	"testing"

	"github.com/tamnd/math3-handbook/examples/A4/canonical"
	"github.com/tamnd/math3-handbook/examples/A4/smith"
)

func sum(a []int) int {
	s := 0
	for _, v := range a {
		s += v
	}
	return s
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

func gcd(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

// The opening of the chapter: Q[C_6] = Q x Q x Q(omega) x Q(omega), and the
// examples of Section 10.5.
func TestDimsExamples(t *testing.T) {
	cases := []struct {
		n, p int
		want []int
	}{
		{6, 0, []int{1, 1, 2, 2}},
		{4, 0, []int{1, 1, 2}},
		{12, 0, []int{1, 1, 2, 2, 2, 4}},
		{7, 2, []int{1, 3, 3}},
		{15, 2, []int{1, 2, 4, 4, 4}},
		{4, 3, []int{1, 1, 2}},
		{4, 5, []int{1, 1, 1, 1}},
		{3, 2, []int{1, 2}},
	}
	for _, c := range cases {
		got, ok := Dims(c.n, c.p)
		slices.Sort(got)
		if !ok || !slices.Equal(got, c.want) {
			t.Errorf("Dims(%d, %d) = %v, %v; want %v", c.n, c.p, got, ok, c.want)
		}
	}
	for _, c := range [][2]int{{2, 2}, {6, 3}, {9, 3}, {10, 5}, {4, 2}} {
		if _, ok := Dims(c[0], c[1]); ok {
			t.Errorf("Dims(%d, %d) is semisimple", c[0], c[1])
		}
	}
}

// Over Q the summands of Q[C_n] have the dimensions phi(d) for d | n, and
// they add up to n, for n <= 30.
func TestDimsRational(t *testing.T) {
	for n := 1; n <= 30; n++ {
		got, ok := Dims(n, 0)
		var want []int
		for d := 1; d <= n; d++ {
			if n%d == 0 {
				want = append(want, phi(d))
			}
		}
		if !ok || !slices.Equal(got, want) || sum(got) != n {
			t.Errorf("Dims(%d, 0) = %v; want %v", n, got, want)
		}
	}
}

// Over F_p with p not dividing n, Phi_d splits into phi(d)/e factors of
// degree e, the order of p modulo d (prop:irrt-cyclotomic-mod-q of A4).
// The search for factors is slow for p = 5, so n stops at 17 there.
func TestDimsModP(t *testing.T) {
	for _, p := range []int{2, 3, 5} {
		for n := 1; n <= 21-4*(p/5); n++ {
			if n%p == 0 {
				continue
			}
			got, _ := Dims(n, p)
			slices.Sort(got)
			var want []int
			for d := 1; d <= n; d++ {
				if n%d != 0 {
					continue
				}
				e, q := 1, p%d
				for d > 1 && q != 1 {
					q = q * p % d
					e++
				}
				for range phi(d) / e {
					want = append(want, e)
				}
			}
			slices.Sort(want)
			if !slices.Equal(got, want) {
				t.Errorf("Dims(%d, %d) = %v; want %v", n, p, got, want)
			}
		}
	}
}

func TestDeriv(t *testing.T) {
	if got := Deriv(smith.P(1, 1, 1, 1)); !(smith.QX{}).Equal(got, smith.P(1, 2, 3)) {
		t.Errorf("Deriv = %v", got)
	}
	if got := Deriv(smith.P(5)); got.Deg() != -1 {
		t.Errorf("Deriv of a constant = %v", got)
	}
}

// The examples of Section 10.4.
func TestOperators(t *testing.T) {
	qx := smith.QX{}
	cases := []struct {
		a    [][]int64
		m, r smith.Poly
		ok   bool
	}{
		{[][]int64{{2, 0}, {0, 3}}, smith.P(6, -5, 1), smith.P(6, -5, 1), true},
		{[][]int64{{2, 1}, {0, 2}}, smith.P(4, -4, 1), smith.P(-2, 1), false},
		{[][]int64{{0, -1}, {1, 0}}, smith.P(1, 0, 1), smith.P(1, 0, 1), true},
		{[][]int64{{2, 1, 0}, {0, 2, 0}, {0, 0, 5}}, smith.P(-20, 24, -9, 1), smith.P(10, -7, 1), false},
		{[][]int64{{2, 0, 0}, {0, 2, 0}, {0, 0, 3}}, smith.P(6, -5, 1), smith.P(6, -5, 1), true},
		{[][]int64{{0, 1, 0}, {0, 0, 1}, {1, 0, 0}}, smith.P(-1, 0, 0, 1), smith.P(-1, 0, 0, 1), true},
		{[][]int64{{0, 0}, {0, 0}}, smith.P(0, 1), smith.P(0, 1), true},
	}
	for _, c := range cases {
		m, r, ok := Test(canonical.FromInts(c.a))
		if !qx.Equal(m, c.m) || !qx.Equal(r, c.r) || ok != c.ok {
			t.Errorf("Test(%v) = %v, %v, %v; want %v, %v, %v", c.a, qx.String(m), qx.String(r), ok,
				qx.String(c.m), qx.String(c.r), c.ok)
		}
	}
}

// A matrix with A^n = I has a semisimple module over Q, so the companion
// matrix of x^n - 1 passes the test, and the matrix A + N with a nilpotent
// N that commutes with A and is not 0 fails it.
func TestCyclicCompanion(t *testing.T) {
	for n := 1; n <= 12; n++ {
		p := make([]int64, n+1)
		p[0], p[n] = -1, 1
		if _, _, ok := Test(canonical.Companion(smith.P(p...))); !ok {
			t.Errorf("the companion matrix of x^%d - 1 is not semisimple", n)
		}
	}
	// A = diag(C, C) with C the cyclic shift of Q^n, so A^n = I, and N has
	// the block I above the diagonal. Then N commutes with A, N^2 = 0, and
	// the minimal polynomial of A + N is (x^n - 1)^2.
	for n := 1; n <= 5; n++ {
		a := make([][]int64, 2*n)
		for i := range a {
			a[i] = make([]int64, 2*n)
		}
		for i := 0; i < n; i++ {
			a[(i+1)%n][i] = 1     // the shift in the first block
			a[n+(i+1)%n][n+i] = 1 // the shift in the second block
			a[i][n+i] = 1         // the block N
		}
		if _, _, ok := Test(canonical.FromInts(a)); ok {
			t.Errorf("A + N for n = %d passes the test", n)
		}
	}
}
