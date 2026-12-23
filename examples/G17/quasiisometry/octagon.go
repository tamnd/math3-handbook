// Package quasiisometry computes the regular 4g-gon of the hyperbolic plane with the angle sum 2 pi, the motions that
// pair its sides, and the constants of a quasi-isometric embedding on a finite set of pairs (Chapter 2 of G17).
package quasiisometry

import (
	"math"
	"math/cmplx"
)

// region motion

// Motion is the map z -> (Az + B)/(conj(B)z + conj(A)) of the disc, with |A|^2 - |B|^2 = 1.
type Motion struct{ A, B complex128 }

// Mul returns the motion that does n first and then m.
func (m Motion) Mul(n Motion) Motion {
	return Motion{m.A*n.A + m.B*cmplx.Conj(n.B), m.A*n.B + m.B*cmplx.Conj(n.A)}
}

// Rotate turns the disc by the angle t about 0.
func Rotate(t float64) Motion { return Motion{cmplx.Rect(1, t/2), 0} }

// Push moves each point of the real diameter by the hyperbolic distance s to the right.
func Push(s float64) Motion {
	return Motion{complex(math.Cosh(s/2), 0), complex(math.Sinh(s/2), 0)}
}

// Pairings returns the motions t[k] of the regular 4g-gon with the angle 2 pi/4g at each corner. The motion t[k]
// takes the side Partner(k) to the side k. The middle of the side k has the direction 2 pi k/4g from 0.
func Pairings(g int) []Motion {
	n := 4 * g
	r := math.Acosh(1 / math.Tan(math.Pi/float64(n)))
	turn := func(k int) float64 { return 2 * math.Pi * float64(k) / float64(n) }
	t := make([]Motion, n)
	for k := range t {
		t[k] = Rotate(turn(k)).Mul(Push(2 * r)).Mul(Rotate(math.Pi - turn(Partner(k))))
	}
	return t
}

// Partner is the side that is glued to the side k by the word a b a^-1 b^-1 c d c^-1 d^-1 ...
func Partner(k int) int { return k ^ 2 }

// endregion

// Apply returns the image of z.
func (m Motion) Apply(z complex128) complex128 {
	return (m.A*z + m.B) / (cmplx.Conj(m.B)*z + cmplx.Conj(m.A))
}

// Move is the hyperbolic distance from 0 to the image of 0.
func (m Motion) Move() float64 { return 2 * math.Asinh(cmplx.Abs(m.B)) }

// Inverse returns the inverse motion.
func (m Motion) Inverse() Motion { return Motion{cmplx.Conj(m.A), -m.B} }

// Dist is the hyperbolic distance of two points of the disc.
func Dist(z, w complex128) float64 {
	return 2 * math.Asinh(cmplx.Abs(z-w)/math.Sqrt((1-real(z*cmplx.Conj(z)))*(1-real(w*cmplx.Conj(w)))))
}

// Corner returns the corner between the sides k-1 and k.
func Corner(g, k int) complex128 {
	n := float64(4 * g)
	c := 1 / math.Tan(math.Pi/n)
	return cmplx.Rect(math.Tanh(math.Acosh(c*c)/2), 2*math.Pi*(float64(k)-0.5)/n)
}

// Around walks around the corner between the last side and the side 0. It returns the sides that the walk crosses, each
// numbered in its own copy of the polygon, and the product of their motions.
func Around(g int) ([]int, Motion) {
	n, t := 4*g, Pairings(g)
	var sides []int
	m, k := Motion{1, 0}, 0
	for i := 0; i < n; i++ {
		sides = append(sides, k)
		m = m.Mul(t[k])
		k = (Partner(k) + 1) % n // the copy behind the side k has the other side at this corner after Partner(k)
	}
	return sides, m
}

// Elem is an element of the group with its word length.
type Elem struct {
	M   Motion
	Len int
}

// region orbit

// Orbit returns the elements of word length at most maxLen, at most limit of them, sorted by length. It tells two
// elements apart by the images of 0: the points (Re 2AB, Im 2AB) of different elements are far apart or equal.
func Orbit(g, maxLen, limit int) []Elem {
	type cell struct{ x, y int }
	seen := map[cell][]complex128{}
	isNew := func(m Motion) bool {
		p := 2 * m.A * m.B
		c := cell{int(math.Floor(real(p))), int(math.Floor(imag(p)))}
		for x := c.x - 1; x <= c.x+1; x++ {
			for y := c.y - 1; y <= c.y+1; y++ {
				for _, q := range seen[cell{x, y}] {
					if cmplx.Abs(p-q) < 0.5 {
						return false
					}
				}
			}
		}
		seen[c] = append(seen[c], p)
		return true
	}
	t := Pairings(g)
	list := []Elem{{Motion{1, 0}, 0}}
	isNew(list[0].M)
	for i := 0; i < len(list) && list[i].Len < maxLen; i++ {
		for _, s := range t {
			if m := list[i].M.Mul(s); len(list) < limit && isNew(m) {
				list = append(list, Elem{m, list[i].Len + 1})
			}
		}
	}
	return list
}

// endregion
