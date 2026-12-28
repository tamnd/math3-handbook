package cartier

import (
	"math"
	"slices"
	"testing"
)

// TestSevenCurves has the table of the text.
func TestSevenCurves(t *testing.T) {
	for _, r := range []struct{ p, a, b, c, n int }{
		{5, 1, 1, 2, 9}, {5, 0, 1, 0, 6}, {7, 1, 1, 3, 5}, {7, 1, 0, 0, 8},
		{11, 1, 1, 9, 14}, {13, 1, 1, 9, 18}, {13, 0, 1, 2, 12},
	} {
		f := []int{r.b, r.a, 0, 1}
		if c, n := Hasse(f, r.p), Points(f, r.p); c != r.c || n != r.n {
			t.Errorf("p = %d, a = %d, b = %d: c = %d, n = %d, want %d, %d", r.p, r.a, r.b, c, n, r.c, r.n)
		}
	}
	if c, n := Hasse([]int{0, -1, 0, 1}, 3), Points([]int{0, -1, 0, 1}, 3); c != 0 || n != 4 {
		t.Errorf("x^3 - x modulo 3: c = %d, n = %d", c, n)
	}
}

// TestPrimesBelow100 checks N = 1 - c modulo p for y^2 = x^3 + x + 1, and that c gives N for p > 16.
func TestPrimesBelow100(t *testing.T) {
	f := []int{1, 1, 0, 1}
	for p := 3; p < 100; p += 2 {
		if !prime(p) || p == 31 {
			continue
		}
		c, n := Hasse(f, p), Points(f, p)
		if (n-1+c)%p != 0 {
			t.Errorf("p = %d: c = %d, n = %d", p, c, n)
		}
		a := c
		if 2*a > p {
			a -= p
		}
		if p > 16 && (n != p+1-a || float64(a*a) > 4*float64(p)) {
			t.Errorf("p = %d: a = %d, n = %d", p, a, n)
		}
		t.Logf("p = %d, c = %d, a = %d, N = %d, bound %.2f", p, c, a, n, 2*math.Sqrt(float64(p)))
	}
}

func prime(n int) bool {
	for d := 2; d*d <= n; d++ {
		if n%d == 0 {
			return false
		}
	}
	return n > 1
}

// TestWitt compares W_2 of the field with p elements with the integers modulo p^2.
func TestWitt(t *testing.T) {
	for _, p := range []int{2, 3, 5, 7} {
		q := p * p
		w := make([]Witt, q)
		for m := 1; m < q; m++ {
			w[m] = Add(w[m-1], Witt{1, 0}, p)
		}
		for m := range q {
			for n := range q {
				if Add(w[m], w[n], p) != w[(m+n)%q] || Mul(w[m], w[n], p) != w[m*n%q] {
					t.Fatalf("p = %d: %d and %d", p, m, n)
				}
			}
		}
		if p == 3 && !slices.Equal(w, []Witt{{0, 0}, {1, 0}, {2, 1}, {0, 1}, {1, 1}, {2, 2}, {0, 2}, {1, 2}, {2, 0}}) {
			t.Errorf("p = 3: %v", w)
		}
	}
	if Add(Witt{1, 1}, Witt{1, 0}, 2) != (Witt{0, 0}) {
		t.Error("3 + 1 is not 0 modulo 4")
	}
	if Add(Witt{1, 1}, Witt{2, 2}, 3) != (Witt{0, 0}) || Mul(Witt{1, 1}, Witt{2, 2}, 3) != (Witt{2, 1}) {
		t.Error("4 + 5 or 4 * 5 modulo 9")
	}
}

// TestCartier has the forms of the text and of the exercises.
func TestCartier(t *testing.T) {
	for _, r := range []struct {
		f    []int
		p    int
		want []int
	}{
		{[]int{0, 1, 2, 0, 0, 0, 0, 1, 1}, 3, []int{2, 0, 1}},
		{[]int{1, 4, 6, 4, 1}, 5, []int{1}},
		{[]int{1, 4, 6, 4, 1}, 3, []int{0}},
		{[]int{0, 0, 0, 1, 0, 2, 0, 0, 0, 0, 0, 1}, 3, []int{0, 2, 0, 1}},
		{[]int{1, 4, 10, 16, 19, 16, 10, 4, 1}, 5, []int{4}},
	} {
		if g := Cartier(r.f, r.p); !slices.Equal(g, r.want) {
			t.Errorf("%v modulo %d: %v, want %v", r.f, r.p, g, r.want)
		}
	}
}
