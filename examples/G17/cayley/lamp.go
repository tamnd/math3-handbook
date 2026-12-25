package cayley

import "math/bits"

// region lamp

// Lamp is an element of the lamplighter group. The bit i + 32 of Lit is 1 if
// the lamp at i is lit, for -32 <= i < 32, and Man is the place of the man.
type Lamp struct {
	Lit uint64
	Man int
}

// Length is the number of lit lamps plus the shortest walk from 0 that visits
// each of them and ends at the man.
func (g Lamp) Length() int {
	l, r := min(0, g.Man), max(0, g.Man)
	if g.Lit != 0 {
		l = min(l, bits.TrailingZeros64(g.Lit)-32)
		r = max(r, 31-bits.LeadingZeros64(g.Lit))
	}
	leftFirst := -l + (r - l) + (r - g.Man)
	rightFirst := r + (r - l) + (g.Man - l)
	return bits.OnesCount64(g.Lit) + min(leftFirst, rightFirst)
}

// endregion

// Lit returns the element with the given lamps lit and the man at p.
func Lit(p int, lamps ...int) Lamp {
	g := Lamp{Man: p}
	for _, i := range lamps {
		g.Lit |= 1 << (i + 32)
	}
	return g
}

// LampGens has a, which is its own inverse, and t, t^-1.
var LampGens = []Lamp{Lit(0, 0), Lit(1), Lit(-1)}

// MulLamp multiplies by a generator: a switches the lamp at the man, and t moves the man by 1.
func MulLamp(g, s Lamp) Lamp {
	if s.Lit != 0 {
		g.Lit ^= 1 << (g.Man + 32)
		return g
	}
	g.Man += s.Man
	return g
}
