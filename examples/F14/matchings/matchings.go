// Package matchings computes with planar matchings, the subject of Chapter 6
// of F14. A matching joins points on the upper and the lower edge of a
// rectangle in pairs. A product ab means first b, then a, so the picture of b
// stands above the picture of a. A closed circle has the value δ.
package matchings

import (
	"fmt"
	"slices"
)

// Matching joins Up points above and Down points below. The points have the
// numbers 0, …, Up-1 from left to right above and then Up, …, Up+Down-1 from
// left to right below. Pair[p] is the partner of the point p.
type Matching struct {
	Up, Down int
	Pair     []int
}

// New joins the given pairs of points and panics if this is no matching.
func New(up, down int, pairs ...[2]int) Matching {
	m := Matching{up, down, slices.Repeat([]int{-1}, up+down)}
	for _, p := range pairs {
		m.join(p[0], p[1])
	}
	if slices.Contains(m.Pair, -1) {
		panic("matchings: a point has no partner")
	}
	return m
}

func (m Matching) join(p, q int) {
	if p == q || m.Pair[p] >= 0 || m.Pair[q] >= 0 {
		panic(fmt.Sprintf("matchings: cannot join %d and %d", p, q))
	}
	m.Pair[p], m.Pair[q] = q, p
}

// One returns the identity of n.
func One(n int) Matching {
	m := Matching{n, n, make([]int, 2*n)}
	for i := range n {
		m.Pair[i], m.Pair[n+i] = n+i, i
	}
	return m
}

// E returns the matching e_i from n to n, for 1 ≤ i < n.
func E(n, i int) Matching {
	m := One(n)
	for _, p := range []int{i - 1, n + i - 1} {
		m.Pair[p], m.Pair[p+1] = p+1, p
	}
	return m
}

// Key returns a text that determines the matching.
func (m Matching) Key() string { return fmt.Sprint(m.Up, m.Down, m.Pair) }

// Planar reports if the curves can be drawn without a crossing.
func (m Matching) Planar() bool {
	// Go round the rectangle: the upper points, then the lower ones backwards.
	place := func(p int) int {
		if p < m.Up {
			return p
		}
		return 2*m.Up + m.Down - 1 - p
	}
	for p, q := range m.Pair {
		for r, s := range m.Pair {
			a, b, c, d := place(p), place(q), place(r), place(s)
			if a < c && c < b && b < d {
				return false
			}
		}
	}
	return true
}

// Mul returns the matching a∘b, with b above a, and the number of closed
// circles. The lower points of b are glued to the upper points of a.
func Mul(a, b Matching) (Matching, int) {
	if b.Down != a.Up {
		panic("matchings: the ends do not fit")
	}
	mid := b.Down
	seen := make([]bool, mid)
	// region mul
	// follow starts at an outer point and returns the other end of its strand.
	follow := func(p int, above bool) int {
		for {
			if above {
				if p = b.Pair[p]; p < b.Up {
					return p
				}
				p -= b.Up // now a middle point
			} else {
				if p = a.Pair[p]; p >= mid {
					return b.Up + p - mid
				}
			}
			seen[p] = true
			if above = !above; above {
				p += b.Up
			}
		}
	}
	// endregion
	c := Matching{b.Up, a.Down, make([]int, b.Up+a.Down)}
	for p := range c.Pair {
		if p < b.Up {
			c.Pair[p] = follow(p, true)
		} else {
			c.Pair[p] = follow(p-b.Up+mid, false)
		}
	}
	circles := 0
	for p := range mid {
		if seen[p] {
			continue
		}
		circles++
		for q := p; !seen[q]; {
			r := a.Pair[q]
			seen[q], seen[r] = true, true
			q = b.Pair[b.Up+r] - b.Up
		}
	}
	return c, circles
}

// Word is a word in e_1, …, e_{n-1}. The last letter is applied first.
type Word []int

// Value returns the matching of a word and the number of its circles.
func (w Word) Value(n int) (Matching, int) {
	m, circles := One(n), 0
	for _, i := range w {
		var c int
		m, c = Mul(m, E(n, i))
		circles += c
	}
	return m, circles
}

// block returns the word e_i e_{i-1} … e_j.
func block(i, j int) Word {
	var w Word
	for ; i >= j; i-- {
		w = append(w, i)
	}
	return w
}

// NormalWords returns all normal words for n: products of blocks e_i … e_j in
// which both the first letters i and the last letters j increase.
func NormalWords(n int) []Word {
	var out []Word
	var grow func(w Word, i, j int)
	grow = func(w Word, i, j int) {
		out = append(out, w)
		for i2 := i + 1; i2 < n; i2++ {
			for j2 := j + 1; j2 <= i2; j2++ {
				grow(slices.Concat(w, block(i2, j2)), i2, j2)
			}
		}
	}
	grow(Word{}, 0, 0)
	return out
}

// Read reads the normal word of a planar matching from n to n in its picture.
func Read(m Matching) Word {
	n := m.Up
	t := n // the greatest place whose strand is not straight
	for t > 0 && m.Pair[t-1] == n+t-1 {
		t--
	}
	if t == 0 {
		return Word{}
	}
	j := t - 1 // the greatest place with an arc to its right neighbour
	for m.Pair[j-1] != j {
		j--
	}
	// Remove the arc and bend the last of the t lower points up.
	points := make([]int, 0, 2*t-2)
	for p := range t {
		if p != j-1 && p != j {
			points = append(points, p)
		}
	}
	points = append(points, n+t-1)
	for p := range t - 1 {
		points = append(points, n+p)
	}
	d := Matching{t - 1, t - 1, make([]int, 2*t-2)}
	for k, p := range points {
		d.Pair[k] = slices.Index(points, m.Pair[p])
	}
	return append(Read(d), block(t-1, j)...)
}

// All returns the planar matchings from n to n.
func All(n int) []Matching {
	var out []Matching
	for _, w := range NormalWords(n) {
		m, _ := w.Value(n)
		out = append(out, m)
	}
	return out
}

// Loops returns the number of circles when each upper point of a matching from
// n to n is joined to the lower point below it. The trace is δ to this power.
func Loops(m Matching) int {
	n := m.Up
	seen := make([]bool, 2*n)
	loops := 0
	for p := range n {
		if seen[p] {
			continue
		}
		loops++
		for q := p; !seen[q]; {
			r := m.Pair[q]
			seen[q], seen[r] = true, true
			q = (r + n) % (2 * n)
		}
	}
	return loops
}
