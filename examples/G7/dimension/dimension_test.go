package dimension

import "testing"

// ranks lists all m x n matrices over Z/p and counts those of rank at most r.
func ranks(m, n, r, p int) int {
	count := 0
	for code := range pow(p, m*n) {
		a := make([][]int, m)
		c := code
		for i := range a {
			a[i] = make([]int, n)
			for j := range a[i] {
				a[i][j] = c % p
				c /= p
			}
		}
		if Rank(a, p) <= r {
			count++
		}
	}
	return count
}

func TestRankCount(t *testing.T) {
	if got := RankCount(2, 3, 1, 2); got != 22 {
		t.Errorf("rank at most 1, q = 2: %d, want 22", got)
	}
	if got := RankCount(2, 3, 1, 3); got != 105 {
		t.Errorf("rank at most 1, q = 3: %d, want 105", got)
	}
	for _, c := range [][4]int{{2, 3, 1, 2}, {2, 3, 1, 3}, {2, 3, 1, 5}, {2, 3, 2, 3}, {3, 2, 1, 5}, {3, 3, 1, 2}, {3, 3, 2, 3}, {2, 2, 1, 7}} {
		m, n, r, p := c[0], c[1], c[2], c[3]
		if a, b := RankCount(m, n, r, p), ranks(m, n, r, p); a != b {
			t.Errorf("m, n, r, p = %v: formula %d, list %d", c, a, b)
		}
	}
	for q := 2; q < 10; q++ {
		if a, b := RankCount(2, 3, 1, q), q*q*q*q+q*q*q-q; a != b {
			t.Errorf("q = %d: %d, want %d", q, a, b)
		}
	}
}

func TestMonomial(t *testing.T) {
	const x, y, z, w = 1, 2, 4, 8
	tests := []struct {
		name string
		mons []uint
		n    int
		dim  int
		pts  [3]int // the numbers of points for q = 2, 3, 5
	}{
		{"axes of space", []uint{x | y, y | z, z | x}, 3, 1, [3]int{4, 7, 13}},
		{"plane and line", []uint{x | z, y | z}, 3, 2, [3]int{5, 11, 29}},
		{"two planes in 4-space", []uint{x | z, x | w, y | z, y | w}, 4, 2, [3]int{7, 17, 49}},
		{"x y z", []uint{x | y | z}, 3, 2, [3]int{7, 19, 61}},
		{"cycle", []uint{x | y, y | z, z | w, w | x}, 4, 2, [3]int{7, 17, 49}},
		{"path", []uint{x | y, y | z, z | w}, 4, 2, [3]int{8, 21, 65}},
		{"no equation", nil, 2, 2, [3]int{4, 9, 25}},
		{"constant 1", []uint{0}, 2, -1, [3]int{0, 0, 0}},
	}
	for _, c := range tests {
		if got := Monomial(c.mons, c.n); got != c.dim {
			t.Errorf("%s: dimension %d, want %d", c.name, got, c.dim)
		}
		for i, p := range []int{2, 3, 5} {
			got := MonomialPoints(c.mons, c.n, p)
			if got != c.pts[i] || got != list(c.mons, c.n, p) {
				t.Errorf("%s: %d points for q = %d, want %d, list %d", c.name, got, p, c.pts[i], list(c.mons, c.n, p))
			}
		}
	}
}

// TestPath checks the numbers in the solution of the exercise on x_1 x_2, x_2 x_3, ...
func TestPath(t *testing.T) {
	want := [][4]int{{1, 3, 5, 9}, {2, 5, 11, 29}, {2, 8, 21, 65}, {3, 13, 43, 181}, {3, 21, 85, 441}}
	for i, w := range want {
		n := i + 2
		var mons []uint
		for j := range n - 1 {
			mons = append(mons, 3<<j)
		}
		got := [4]int{Monomial(mons, n), list(mons, n, 2), list(mons, n, 3), list(mons, n, 5)}
		if got != w {
			t.Errorf("n = %d: %v, want %v", n, got, w)
		}
	}
}

// list goes through all points of n-space over Z/p and counts the zeros.
func list(mons []uint, n, p int) int {
	count := 0
	for code := range pow(p, n) {
		var s uint // the coordinates that are not 0
		for i, c := 0, code; i < n; i, c = i+1, c/p {
			if c%p != 0 {
				s |= 1 << i
			}
		}
		zero := true
		for _, m := range mons {
			zero = zero && m&^s != 0
		}
		if zero {
			count++
		}
	}
	return count
}
