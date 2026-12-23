package functors

import (
	"fmt"
	"testing"
)

func TestSubspaces(t *testing.T) {
	for _, c := range []struct{ p, r, n, want int }{
		{2, 2, 4, 35}, {3, 2, 4, 130}, {5, 2, 4, 806}, {2, 1, 3, 7}, {2, 0, 3, 1}, {2, 3, 3, 1}, {2, 2, 5, 155},
	} {
		seen := map[string]bool{}
		for m := range Subspaces(c.p, c.r, c.n) {
			seen[fmt.Sprint(span(c.p, c.n, m))] = true
		}
		if len(seen) != c.want || GrassmannianFormula(c.r, c.n, c.p) != c.want {
			t.Errorf("Gr(%d, %d) over F_%d: %d subspaces, want %d", c.r, c.n, c.p, len(seen), c.want)
		}
	}
}

// span returns the set of all combinations of the rows, as marks in a list of the p^n vectors.
func span(p, n int, rows [][]int) []bool {
	set := make([]bool, pow(p, n))
	c := make([]int, len(rows))
	var digits []*int
	for i := range c {
		digits = append(digits, &c[i])
	}
	for more := true; more; more = next(digits, p) {
		code := 0
		for j := range n {
			x := 0
			for i := range rows {
				x += c[i] * rows[i][j]
			}
			code = code*p + x%p
		}
		set[code] = true
	}
	return set
}

// The pieces of Gr(2, 4) over F_p have p^4, p^3, p^2, p^2, p and 1 points.
func TestPieces(t *testing.T) {
	const p = 3
	got := map[string]int{}
	for m := range Subspaces(p, 2, 4) {
		var piv []int
		for _, row := range m {
			for j, x := range row {
				if x != 0 {
					piv = append(piv, j)
					break
				}
			}
		}
		got[fmt.Sprint(piv)]++
	}
	want := map[string]int{"[0 1]": 81, "[0 2]": 27, "[1 2]": 9, "[0 3]": 9, "[1 3]": 3, "[2 3]": 1}
	if fmt.Sprint(got) != fmt.Sprint(want) {
		t.Errorf("pieces %v, want %v", got, want)
	}
}

func TestUnits(t *testing.T) {
	for m, want := range map[int]int{2: 6, 3: 48, 4: 96, 6: 288, 8: 1536} {
		if got := Units(2, m); got != want {
			t.Errorf("GL_2(Z/%d): %d, want %d", m, got, want)
		}
	}
	for n, top := range map[int]int{1: 30, 2: 12, 3: 4} {
		for m := 2; m <= top; m++ {
			if a, b := Units(n, m), UnitsFormula(n, m); a != b {
				t.Errorf("GL_%d(Z/%d): %d, formula %d", n, m, a, b)
			}
		}
	}
}

func TestSummands(t *testing.T) {
	if got := Summands(2, 4, 4); got != 560 {
		t.Errorf("Gr(2, 4) over Z/4: %d, want 560", got)
	}
	for _, c := range []struct{ r, n, top int }{{1, 2, 12}, {1, 3, 12}, {2, 3, 6}, {2, 4, 4}} {
		for m := 2; m <= c.top; m++ {
			if a, b := Summands(c.r, c.n, m), GrassmannianFormula(c.r, c.n, m); a != b {
				t.Errorf("Gr(%d, %d) over Z/%d: %d, formula %d", c.r, c.n, m, a, b)
			}
		}
	}
}
