// Package dio lists primitive Pythagorean triples by the tree of Berggren and
// searches for the integer points of y^2 = x^3 + k, for Chapter 9 of T1.
package dio

import "sort"

// Triple is a Pythagorean triple a^2 + b^2 = c^2.
type Triple struct{ A, B, C int64 }

// region triples

// Triples returns every primitive Pythagorean triple (a, b, c) with a odd and
// c <= max. It starts at (3, 4, 5) and applies the three maps of Berggren's
// tree. Each map sends a primitive triple with a odd to another one with a
// larger c, and every such triple other than (3, 4, 5) has exactly one
// parent, so each triple appears once.
func Triples(max int64) []Triple {
	var out []Triple
	stack := []Triple{{3, 4, 5}}
	for len(stack) > 0 {
		t := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		if t.C > max {
			continue
		}
		out = append(out, t)
		a, b, c := t.A, t.B, t.C
		stack = append(stack,
			Triple{a - 2*b + 2*c, 2*a - b + 2*c, 2*a - 2*b + 3*c},
			Triple{a + 2*b + 2*c, 2*a + b + 2*c, 2*a + 2*b + 3*c},
			Triple{-a + 2*b + 2*c, -2*a + b + 2*c, -2*a + 2*b + 3*c})
	}
	sort.Slice(out, func(i, j int) bool {
		if out[i].C != out[j].C {
			return out[i].C < out[j].C
		}
		return out[i].A < out[j].A
	})
	return out
}

// endregion

// Point is an integer point (x, y) of a curve.
type Point struct{ X, Y int64 }

// isqrt returns the integer square root of n >= 0.
func isqrt(n int64) int64 {
	r := int64(0)
	for bit := int64(1) << 31; bit > 0; bit >>= 1 {
		if s := r + bit; s*s <= n {
			r = s
		}
	}
	return r
}

// squareMod[m] records the squares modulo m, for the moduli of the filter.
var filterMods = []int64{64, 63, 65, 11}
var squareMod = map[int64][]bool{}

func init() {
	for _, m := range filterMods {
		s := make([]bool, m)
		for r := int64(0); r < m; r++ {
			s[r*r%m] = true
		}
		squareMod[m] = s
	}
}

// region search

// Search returns the integer points (x, y) of y^2 = x^3 + k with
// |x| <= bound, ordered by x and then by y. A value n = x^3 + k is
// tested for being a square only if it is a square modulo 64, 63, 65
// and 11; most values fail one of these tests and cost no square root.
func Search(k, bound int64) []Point {
	var out []Point
	for x := -bound; x <= bound; x++ {
		n := x*x*x + k
		if n < 0 {
			continue
		}
		ok := true
		for _, m := range filterMods {
			if !squareMod[m][n%m] {
				ok = false
				break
			}
		}
		if !ok {
			continue
		}
		if y := isqrt(n); y*y == n {
			if y > 0 {
				out = append(out, Point{x, -y})
			}
			out = append(out, Point{x, y})
		}
	}
	return out
}

// endregion
