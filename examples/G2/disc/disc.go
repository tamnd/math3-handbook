// Package disc computes in the Poincaré disc and the upper half-plane. A
// generalized circle is a triple (A, B, C), the inversion in it is one
// formula, the geodesic through two points of the disc is a cross product, and
// the regular tiling {p, q} is built by reflections in the sides of one tile.
// The maps to the hyperboloid model of package hyper check that the three
// models give the same distances. It goes with G2, Chapter 11, Section 11.7.
package disc

import (
	"math"
	"math/cmplx"

	"github.com/tamnd/math3-handbook/examples/G2/hyper"
)

// A GCircle is the generalized circle A|z|^2 + conj(B) z + B conj(z) + C = 0,
// with A and C real and |B|^2 > AC. It is a line when A = 0. When A = 1 it is
// the circle with the centre -B and the radius sqrt(|B|^2 - C).
type GCircle struct {
	A float64
	B complex128
	C float64
}

// Circle returns the generalized circle with the centre a and the radius r.
func Circle(a complex128, r float64) GCircle {
	return GCircle{1, -a, real(a)*real(a) + imag(a)*imag(a) - r*r}
}

// region invert

// Invert returns the image of z under the inversion in g, or under the
// reflection in g when g is a line: z -> -(B conj(z) + C)/(A conj(z) + conj(B)).
// The centre of a circle goes to infinity, returned as cmplx.Inf().
func Invert(g GCircle, z complex128) complex128 {
	zc := cmplx.Conj(z)
	den := complex(g.A, 0)*zc + cmplx.Conj(g.B)
	if den == 0 {
		return cmplx.Inf()
	}
	return -(g.B*zc + complex(g.C, 0)) / den
}

// Value returns A|z|^2 + conj(B) z + B conj(z) + C, which is zero exactly on g.
func (g GCircle) Value(z complex128) float64 {
	return g.A*real(z*cmplx.Conj(z)) + 2*real(cmplx.Conj(g.B)*z) + g.C
}

// endregion invert

// region geodesic

// lift returns the vector (1 + |z|^2, 2 Re z, 2 Im z). A generalized circle
// with A = C passes through z when (A, Re B, Im B) is orthogonal to it.
func lift(z complex128) [3]float64 {
	return [3]float64{1 + real(z*cmplx.Conj(z)), 2 * real(z), 2 * imag(z)}
}

// Geodesic returns the line of the disc through the distinct points z and w:
// the generalized circle with A = C, orthogonal to the unit circle, whose
// vector (A, Re B, Im B) is the cross product of the lifts of z and w.
func Geodesic(z, w complex128) GCircle {
	u, v := lift(z), lift(w)
	c := hyper.Cross(hyper.Vec(u), hyper.Vec(v))
	return GCircle{c[0], complex(c[1], c[2]), c[0]}
}

// endregion geodesic

// ToDisc maps a point x of the hyperboloid to the disc by the projection
// from (0, 0, -1): (x1 + i x2)/(1 + x3).
func ToDisc(x hyper.Vec) complex128 {
	return complex(x[0], x[1]) / complex(1+x[2], 0)
}

// FromDisc is the inverse of ToDisc: (2u, 2v, 1 + |z|^2)/(1 - |z|^2).
func FromDisc(z complex128) hyper.Vec {
	r2 := real(z * cmplx.Conj(z))
	d := 1 - r2
	return hyper.Vec{2 * real(z) / d, 2 * imag(z) / d, (1 + r2) / d}
}

// ToHalf maps the disc to the upper half-plane by the Cayley map
// w = i(1 + z)/(1 - z).
func ToHalf(z complex128) complex128 { return 1i * (1 + z) / (1 - z) }

// FromHalf is the inverse of ToHalf: z = (w - i)/(w + i).
func FromHalf(w complex128) complex128 { return (w - 1i) / (w + 1i) }

// DistDisc returns the distance of z and w in the disc,
// 2 arsinh(|z - w| / sqrt((1 - |z|^2)(1 - |w|^2))).
func DistDisc(z, w complex128) float64 {
	a := 1 - real(z*cmplx.Conj(z))
	b := 1 - real(w*cmplx.Conj(w))
	return 2 * math.Asinh(cmplx.Abs(z-w)/math.Sqrt(a*b))
}

// DistHalf returns the distance of z and w in the half-plane,
// 2 arsinh(|z - w| / (2 sqrt(Im z Im w))).
func DistHalf(z, w complex128) float64 {
	return 2 * math.Asinh(cmplx.Abs(z-w)/(2*math.Sqrt(imag(z)*imag(w))))
}

// DiscIsometry returns the image of z under e^{i theta} (z - a)/(1 - conj(a) z),
// the isometry of the disc that maps a to 0 and turns by theta.
func DiscIsometry(a complex128, theta float64, z complex128) complex128 {
	return cmplx.Rect(1, theta) * (z - a) / (1 - cmplx.Conj(a)*z)
}

// region tiling

// A Tile is a regular polygon of the tiling: its vertices and its centre.
type Tile struct {
	V      []complex128
	Centre complex128
}

// Tiling builds the tiling {p, q} of the disc, with 1/p + 1/q < 1/2, to the
// given depth. The first tile has its centre at 0. A tile of depth k + 1 is
// the reflection of a tile of depth k in one of its sides. Counts[k] is the
// number of tiles of depth at most k.
func Tiling(p, q, depth int) (tiles []Tile, counts []int) {
	coshR := 1 / (math.Tan(math.Pi/float64(p)) * math.Tan(math.Pi/float64(q)))
	rho := math.Tanh(math.Acosh(coshR) / 2) // the vertices in the disc
	first := Tile{Centre: 0}
	for k := range p {
		first.V = append(first.V, cmplx.Rect(rho, 2*math.Pi*float64(k)/float64(p)))
	}
	tiles = []Tile{first}
	counts = []int{1}
	front := tiles
	for range depth {
		var next []Tile
		for _, t := range front {
			for k := range p {
				side := Geodesic(t.V[k], t.V[(k+1)%p])
				c := Invert(side, t.Centre)
				if seen(tiles, c) {
					continue
				}
				n := Tile{Centre: c}
				for _, v := range t.V {
					n.V = append(n.V, Invert(side, v))
				}
				tiles = append(tiles, n)
				next = append(next, n)
			}
		}
		front = next
		counts = append(counts, len(tiles))
	}
	return tiles, counts
}

// seen reports whether a tile of the list has its centre at c.
func seen(tiles []Tile, c complex128) bool {
	for _, t := range tiles {
		if DistDisc(t.Centre, c) < 1e-6 {
			return true
		}
	}
	return false
}

// endregion tiling
