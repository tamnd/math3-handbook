package riemannroch

import (
	"slices"
	"testing"
)

func TestGaps(t *testing.T) {
	for _, c := range []struct {
		gens, gaps []int
		weight     int
	}{
		{[]int{2, 5}, []int{1, 3}, 1},
		{[]int{2, 7}, []int{1, 3, 5}, 3},
		{[]int{3, 4}, []int{1, 2, 5}, 2},
		{[]int{3, 5, 7}, []int{1, 2, 4}, 1},
		{[]int{2, 3}, []int{1}, 0},
		{[]int{1}, nil, 0},
		{[]int{2, 1}, nil, 0},
		{[]int{4, 6, 9}, []int{1, 2, 3, 5, 7, 11}, 8},
	} {
		got := Gaps(c.gens)
		if !slices.Equal(got, c.gaps) || Weight(got) != c.weight {
			t.Errorf("%v: gaps %v, weight %d", c.gens, got, Weight(got))
		}
	}
}

// On y^2 = h(x) with deg h = 2g + 1 the gaps are 1, 3, ..., 2g - 1, and
// 2g + 2 points of this weight have the total weight g^3 - g.
func TestHyperelliptic(t *testing.T) {
	for g := 0; g <= 8; g++ {
		gaps := Gaps([]int{2, 2*g + 1})
		if len(gaps) != g {
			t.Fatalf("genus %d: %v", g, gaps)
		}
		for i, n := range gaps {
			if n != 2*i+1 {
				t.Errorf("genus %d: %v", g, gaps)
			}
		}
		if w := Weight(gaps); w != g*(g-1)/2 || (g >= 2 && (2*g+2)*w != g*g*g-g) {
			t.Errorf("genus %d: weight %d", g, w)
		}
	}
}

// The first column is compared with the number of the monomials x^i y^j with
// j <= 1 and 2i + (2g+1)j <= n, which form a basis of L(n oo).
func TestTable(t *testing.T) {
	for g := 0; g <= 6; g++ {
		for _, r := range Table(g, 4*g+3) {
			count := 0
			for j := 0; j <= 1 && g > 0; j++ {
				for i := 0; 2*i+(2*g+1)*j <= r.N; i++ {
					count++
				}
			}
			if g == 0 {
				count = r.N + 1
			}
			if r.LD != count || r.LD-r.LKD != r.RHS || r.RHS != r.N+1-g {
				t.Errorf("genus %d: %+v, %d monomials", g, r, count)
			}
		}
	}
}

// The rows of the table in Section 6.1 and the list of its excesses.
func TestPrinted(t *testing.T) {
	want := [][]int{{1, 2, 3, 4, 5, 6, 7}, {1, 1, 2, 3, 4, 5, 6}, {1, 1, 2, 2, 3, 4, 5}}
	for g, row := range want {
		for n, r := range Table(g, 6) {
			if r.LD != row[n] {
				t.Errorf("genus %d, n = %d: %d", g, n, r.LD)
			}
		}
	}
	for n, r := range Table(2, 6) {
		if r.LKD != []int{2, 1, 1, 0, 0, 0, 0}[n] {
			t.Errorf("n = %d: %d", n, r.LKD)
		}
	}
}
