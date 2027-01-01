package regular

import (
	"math/big"
	"testing"
)

// The 2-regular and 3-regular graphs on n = 3, ..., 8 vertices.
func TestCounts(t *testing.T) {
	cases := []struct {
		n, k int
		want int64
	}{
		{3, 2, 1}, {4, 2, 3}, {5, 2, 12}, {6, 2, 70}, {7, 2, 465}, {8, 2, 3507},
		{4, 3, 1}, {6, 3, 70}, {8, 3, 19355},
		{3, 3, 0}, {5, 3, 0}, {7, 3, 0},
	}
	for _, c := range cases {
		got := Count(c.n, c.k)
		if got.Cmp(big.NewRat(c.want, 1)) != 0 {
			t.Errorf("Count(%d, %d) = %v, want %d", c.n, c.k, got, c.want)
		}
		if d := Direct(c.n, c.k); d.Int64() != c.want {
			t.Errorf("Direct(%d, %d) = %v, want %d", c.n, c.k, d, c.want)
		}
	}
}

// The 2-regular graphs satisfy a_n = (n-1) a_{n-1} + C(n-1, 2) a_{n-3}.
func TestRecursion(t *testing.T) {
	a := []int64{1, 0, 0}
	for n := 3; n <= 10; n++ {
		a = append(a, int64(n-1)*a[n-1]+int64((n-1)*(n-2)/2)*a[n-3])
		if d := Direct(n, 2); d.Int64() != a[n] {
			t.Errorf("a_%d = %d, direct count %v", n, a[n], d)
		}
	}
}

// G up to degree 4: G_2 = e_2 = (p_1^2 - p_2)/2.
func TestLowDegrees(t *testing.T) {
	g := G(4)
	if !g[1].IsZero() || !g[3].IsZero() {
		t.Errorf("odd parts of G are not 0")
	}
	if l, c := g[2].Terms(); len(l) != 2 || c[0].Cmp(big.NewRat(-1, 2)) != 0 || c[1].Cmp(big.NewRat(1, 2)) != 0 {
		t.Errorf("G_2 = %v %v", l, c)
	}
}
