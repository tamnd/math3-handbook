package ends

import "github.com/tamnd/math3-handbook/examples/G17/cayley"

// The group Z/2 * Z/3 has the generators c of order 2 and u of order 3. A normal form is a string in which the letters c
// alternate with the letters u and U, where U is the inverse of u.

// MulFree23 multiplies a normal form by a word in the letters c, u, U.
func MulFree23(g, w string) string {
	for i := range len(w) {
		s := w[i]
		n := len(g)
		switch {
		case n == 0 || (g[n-1] == 'c') != (s == 'c'):
			g += string(s)
		case s == 'c' || g[n-1] != s:
			g = g[:n-1]
		case s == 'u':
			g = g[:n-1] + "U"
		default:
			g = g[:n-1] + "u"
		}
	}
	return g
}

// Gens23 has c and u with their inverses, and Gens23Extra has cu too.
var (
	Gens23      = []string{"c", "u", "U"}
	Gens23Extra = []string{"c", "u", "U", "cu", "Uc"}
)

// Ladder is an element (N, I) of Z x Z/2.
type Ladder struct{ N, I int }

// LadderGens has (1, 0), its inverse and (0, 1).
var LadderGens = []Ladder{{1, 0}, {-1, 0}, {0, 1}}

// AddLadder is the group law.
func AddLadder(g, s Ladder) Ladder { return Ladder{g.N + s.N, (g.I + s.I) % 2} }

// MulLamp multiplies by one of the generators a, t, t^-1 of the lamplighter group.
func MulLamp(g, s cayley.Lamp) cayley.Lamp {
	g.Lit ^= s.Lit >> 32 << (g.Man + 32)
	g.Man += s.Man
	return g
}

// Counts returns the numbers c(small, big) of parts for big = small+1, ..., last.
func Counts[E comparable](one E, gens []E, mul func(g, s E) E, small, last int) []int {
	var c []int
	for big := small + 1; big <= last; big++ {
		c = append(c, len(Outside(one, gens, mul, small, big)))
	}
	return c
}
