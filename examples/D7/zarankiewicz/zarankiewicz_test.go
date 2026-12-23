package zarankiewicz

import (
	"math"
	"testing"
)

// free says if no two rows share two columns of ones.
func free(rows []uint32, n int) bool {
	for i, r := range rows {
		for _, s := range rows[:i] {
			c := 0
			for j := 0; j < n; j++ {
				if (r&s)>>uint(j)&1 == 1 {
					c++
				}
			}
			if c > 1 {
				return false
			}
		}
	}
	return true
}

func TestSearch(t *testing.T) {
	want := []int{0, 1, 3, 6, 9, 12, 16, 21, 24, 29, 34}
	for n := 1; n <= 10; n++ {
		s := Search{M: n, N: n}
		s.Run()
		bound := int(math.Floor(float64(n) / 2 * (1 + math.Sqrt(float64(4*n-3))) + 1e-9))
		t.Logf("n = %d: %d ones, bound %d, %d nodes, rows %b", n, s.Ones, bound, s.Nodes, s.Best)
		if s.Ones != want[n] || !free(s.Best, n) || s.Ones > bound {
			t.Errorf("n = %d: got %d, want %d", n, s.Ones, want[n])
		}
	}
}

// brute counts the ones of the best n by n matrix without any use of symmetry.
func brute(m, n int) int {
	best := 0
	rows := make([]uint32, 0, m)
	var rec func(ones int)
	rec = func(ones int) {
		if len(rows) == m {
			if ones > best {
				best = ones
			}
			return
		}
		for r := uint32(0); r < 1<<uint(n); r++ {
			rows = append(rows, r)
			c := 0
			for j := 0; j < n; j++ {
				c += int(r >> uint(j) & 1)
			}
			if free(rows, n) {
				rec(ones + c)
			}
			rows = rows[:len(rows)-1]
		}
	}
	rec(0)
	return best
}

func TestSearchBrute(t *testing.T) {
	for m := 1; m <= 4; m++ {
		for n := 1; n <= 4; n++ {
			s := Search{M: m, N: n}
			s.Run()
			if b := brute(m, n); b != s.Ones {
				t.Errorf("%d by %d: search %d, brute force %d", m, n, s.Ones, b)
			}
		}
	}
	// for n at least m(m-1)/2 the value is n + m(m-1)/2
	for m := 2; m <= 4; m++ {
		n := m*(m-1)/2 + 2
		s := Search{M: m, N: n}
		s.Run()
		if s.Ones != n+m*(m-1)/2 {
			t.Errorf("%d by %d: got %d", m, n, s.Ones)
		}
	}
}

func TestNormGraph(t *testing.T) {
	for _, p := range []int{3, 5, 7} {
		g := NormGraph(p)
		small := 0
		for v := 0; v < g.N; v++ {
			switch g.Degree(v) {
			case p*p - 2:
				small++
			case p*p - 1:
			default:
				t.Errorf("p = %d: vertex %d has degree %d", p, v, g.Degree(v))
			}
		}
		count := Triples(g)
		t.Logf("p = %d: %d vertices, %d edges, %d vertices of degree %d, triples %v", p, g.N, g.Edges(), small, p*p-2, count)
		if g.N != p*p*p-p*p || small != p*p-1 || 2*g.Edges() != (p*p-1)*(g.N-1) {
			t.Errorf("p = %d: wrong counts", p)
		}
		for c := range count {
			if c > 2 {
				t.Errorf("p = %d: three vertices have %d common neighbors", p, c)
			}
		}
	}
	if NormGraph(3).Edges() != 68 || NormGraph(7).Edges() != 7032 {
		t.Error("wrong numbers of edges")
	}
}

func TestLines(t *testing.T) {
	for _, c := range []struct{ k, p int }{{2, 2}, {2, 3}, {2, 5}, {2, 7}, {3, 2}, {3, 3}, {3, 5}, {4, 2}, {4, 3}, {5, 2}, {5, 3}} {
		g := Lines(c.k, c.p)
		q := g.N / 2
		if g.Edges() != q*c.p {
			t.Errorf("k = %d, p = %d: %d edges", c.k, c.p, g.Edges())
		}
		for v := 0; v < g.N; v++ {
			if g.Degree(v) != c.p {
				t.Errorf("k = %d, p = %d: vertex %d has degree %d", c.k, c.p, v, g.Degree(v))
			}
		}
		for j := 2; j <= c.k; j++ {
			cycle := Cycle(g, 2*j)
			if (cycle != nil) != (j == 4) {
				t.Errorf("k = %d, p = %d: cycle of length %d: %v", c.k, c.p, 2*j, cycle)
			}
		}
		if Cycle(g, 8) == nil {
			t.Errorf("k = %d, p = %d: no cycle of length 8", c.k, c.p)
		}
		t.Logf("k = %d, p = %d: %d vertices, %d edges, C_10 %v, C_12 %v", c.k, c.p, g.N, g.Edges(), Cycle(g, 10) != nil, Cycle(g, 12) != nil)
	}
}

// TestPathLengths checks the lemma on a cycle with a chord for all cycles with at most 9 vertices.
func TestPathLengths(t *testing.T) {
	for n := 4; n <= 9; n++ {
		for r := 2; r <= n-2; r++ {
			g := NewGraph(n)
			for v := 0; v < n; v++ {
				g.Join(v, (v+1)%n)
			}
			g.Join(0, r)
			for a := uint32(1); a < 1<<uint(n)-1; a++ {
				proper := true
				for u := 0; u < n; u++ {
					for v := 0; v < u; v++ {
						if g.Has(u, v) && a>>uint(u)&1 == a>>uint(v)&1 {
							proper = false
						}
					}
				}
				all := uint32(1)<<uint(n) - 2
				got := PathLengths(g, a)
				if (got == all) == proper {
					t.Errorf("cycle %d, chord 0 %d, part %b: lengths %b", n, r, a, got)
				}
			}
		}
	}
}
