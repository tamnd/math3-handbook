// Package uncross holds the program of D11, Chapter 4: the uncrossing process for red and blue points in the
// plane, no three on a line. A matching pairs red point i with blue point m[i]. While two segments of the matching
// cross, the process swaps their blue ends. Each swap lowers the total length, by the triangle inequality, so the
// process stops, and it stops at a matching with no crossing. The text quotes the part between the line
// "// region uncross" and the line "// endregion".
package uncross

import "math"

// Point is a point of the plane with integer coordinates.
type Point struct{ X, Y int }

// side is twice the signed area of the triangle a, b, c: positive when c is to the left of the line from a to b.
func side(a, b, c Point) int {
	return (b.X-a.X)*(c.Y-a.Y) - (b.Y-a.Y)*(c.X-a.X)
}

// Cross reports whether the segments pq and rs cross at a point inside both. With no three points on a line,
// this holds when r and s lie on opposite sides of the line pq, and p and q on opposite sides of the line rs.
func Cross(p, q, r, s Point) bool {
	return side(p, q, r)*side(p, q, s) < 0 && side(r, s, p)*side(r, s, q) < 0
}

// Length is the total length of the segments of the matching m.
func Length(red, blue []Point, m []int) float64 {
	t := 0.0
	for i, j := range m {
		t += math.Hypot(float64(red[i].X-blue[j].X), float64(red[i].Y-blue[j].Y))
	}
	return t
}

// Uncross runs the process from the matching m and returns the matchings it passes through, from m to the last
// one, which has no crossing. It changes m in place.
func Uncross(red, blue []Point, m []int) [][]int {
	// region uncross
	steps := [][]int{append([]int(nil), m...)}
	for {
		swapped := false
		for i := 0; i < len(m) && !swapped; i++ {
			for j := i + 1; j < len(m) && !swapped; j++ {
				if Cross(red[i], blue[m[i]], red[j], blue[m[j]]) {
					m[i], m[j] = m[j], m[i] // the total length falls
					swapped = true
				}
			}
		}
		if !swapped {
			return steps // no two segments cross
		}
		steps = append(steps, append([]int(nil), m...))
	}
	// endregion
}

// Least returns a matching of least total length, found by trying all n! matchings.
func Least(red, blue []Point) []int {
	n := len(red)
	m := make([]int, n)
	for i := range m {
		m[i] = i
	}
	best := append([]int(nil), m...)
	bestLen := Length(red, blue, m)
	var rec func(k int)
	rec = func(k int) {
		if k == n {
			if l := Length(red, blue, m); l < bestLen {
				bestLen = l
				best = append(best[:0], m...)
			}
			return
		}
		for i := k; i < n; i++ {
			m[k], m[i] = m[i], m[k]
			rec(k + 1)
			m[k], m[i] = m[i], m[k]
		}
	}
	rec(0)
	return best
}

// Crossings counts the pairs of segments of the matching m that cross.
func Crossings(red, blue []Point, m []int) int {
	c := 0
	for i := range m {
		for j := i + 1; j < len(m); j++ {
			if Cross(red[i], blue[m[i]], red[j], blue[m[j]]) {
				c++
			}
		}
	}
	return c
}
