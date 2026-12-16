// Package urysohn runs the dyadic construction of the Urysohn lemma on a grid
// of pixels (G1, Chapter 7).
//
// The grid has the pixels (x, y) with 0 <= x < W and 0 <= y < H. Two pixels
// are neighbours when they differ by at most 1 in each coordinate. The
// closure of a set S is S with all the neighbours of its pixels. A set P is
// well inside a set Q when the closure of P lies in Q. This is the grid form
// of the condition cl(U_r) in U_s of the Urysohn lemma.
package urysohn

import "fmt"

// Grid is a W by H grid of pixels.
type Grid struct{ W, H int }

// Set is a set of pixels, indexed by y*W + x.
type Set []bool

// NewSet returns the set of the pixels (x, y) with in(x, y).
func (g Grid) NewSet(in func(x, y int) bool) Set {
	s := make(Set, g.W*g.H)
	for y := 0; y < g.H; y++ {
		for x := 0; x < g.W; x++ {
			s[y*g.W+x] = in(x, y)
		}
	}
	return s
}

// Complement returns the pixels that are not in s.
func (g Grid) Complement(s Set) Set {
	c := make(Set, len(s))
	for i, b := range s {
		c[i] = !b
	}
	return c
}

// Subset reports whether each pixel of a is in b.
func Subset(a, b Set) bool {
	for i := range a {
		if a[i] && !b[i] {
			return false
		}
	}
	return true
}

// Closure returns s with the neighbours of its pixels.
func (g Grid) Closure(s Set) Set {
	c := make(Set, len(s))
	for y := 0; y < g.H; y++ {
		for x := 0; x < g.W; x++ {
			if !s[y*g.W+x] {
				continue
			}
			for dy := -1; dy <= 1; dy++ {
				for dx := -1; dx <= 1; dx++ {
					u, v := x+dx, y+dy
					if u >= 0 && u < g.W && v >= 0 && v < g.H {
						c[v*g.W+u] = true
					}
				}
			}
		}
	}
	return c
}

// Dist returns, for each pixel, the least number of steps to a pixel of s,
// where a step goes to a neighbour. It is W + H at each pixel when s is
// empty.
func (g Grid) Dist(s Set) []int {
	d := make([]int, len(s))
	queue := []int{}
	for i := range s {
		d[i] = g.W + g.H
		if s[i] {
			d[i] = 0
			queue = append(queue, i)
		}
	}
	for len(queue) > 0 {
		i := queue[0]
		queue = queue[1:]
		x, y := i%g.W, i/g.W
		for dy := -1; dy <= 1; dy++ {
			for dx := -1; dx <= 1; dx++ {
				u, v := x+dx, y+dy
				if u < 0 || u >= g.W || v < 0 || v >= g.H {
					continue
				}
				j := v*g.W + u
				if d[j] > d[i]+1 {
					d[j] = d[i] + 1
					queue = append(queue, j)
				}
			}
		}
	}
	return d
}

// Between returns a set U with P well inside U and U well inside Q. It takes
// the pixels nearer to P than to the complement of Q, as the metric proof
// does. It returns false when the gap between P and the complement of Q is
// too narrow for such a set.
func (g Grid) Between(p, q Set) (Set, bool) {
	dp, dq := g.Dist(p), g.Dist(g.Complement(q))
	u := make(Set, len(p))
	for i := range u {
		u[i] = dp[i] < dq[i]
	}
	ok := Subset(g.Closure(p), u) && Subset(g.Closure(u), q)
	return u, ok
}

// Levels runs the dyadic construction to the given depth n for disjoint
// sets A and B. The set U[k] stands for the open set of the dyadic rational
// k/2^n. U[0] is the closure of A, U[2^n] is the complement of B, and each
// U[k] is well inside U[k+1]. The result gives each pixel the least k with
// the pixel in U[k], or 2^n when there is none, so that f = level/2^n is the
// Urysohn function.
func (g Grid) Levels(a, b Set, n int) ([]int, []Set, error) {
	m := 1 << n
	u := make([]Set, m+1)
	u[m] = g.Complement(b)
	u[0] = g.Closure(a)
	if !Subset(g.Closure(u[0]), u[m]) {
		return nil, nil, fmt.Errorf("A and B are too close")
	}
	var ok bool
	// region dyadic
	for k := 1; k <= n; k++ {
		step := m >> k // the new sets have odd multiples of step
		for i := step; i < m; i += 2 * step {
			u[i], ok = g.Between(u[i-step], u[i+step])
			if !ok {
				return nil, nil, fmt.Errorf("depth %d is too fine for the grid", k)
			}
		}
	}
	// endregion
	level := make([]int, g.W*g.H)
	for i := range level {
		level[i] = m
		for k := 0; k < m; k++ {
			if u[k][i] {
				level[i] = k
				break
			}
		}
	}
	return level, u, nil
}

// MaxJump returns the largest difference of level between two neighbours.
func (g Grid) MaxJump(level []int) int {
	jump := 0
	for y := 0; y < g.H; y++ {
		for x := 0; x < g.W; x++ {
			for _, d := range [][2]int{{1, 0}, {0, 1}, {1, 1}, {1, -1}} {
				u, v := x+d[0], y+d[1]
				if u >= g.W || v < 0 || v >= g.H {
					continue
				}
				diff := level[y*g.W+x] - level[v*g.W+u]
				if diff < 0 {
					diff = -diff
				}
				if diff > jump {
					jump = diff
				}
			}
		}
	}
	return jump
}
