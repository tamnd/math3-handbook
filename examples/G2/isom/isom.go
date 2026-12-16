// Package isom computes with the isometries of the plane that have rational
// data. An isometry is the map x -> A x + B, where A is an orthogonal 2 x 2
// matrix. The package finds the type of an isometry and writes it as a
// product of at most three reflections.
package isom

import (
	"fmt"
	"math/big"
)

// Vec is a point or a vector of the plane with rational coordinates.
type Vec [2]*big.Rat

// Mat is a 2 x 2 matrix with rational entries.
type Mat [2][2]*big.Rat

// Isometry is the map x -> A x + B.
type Isometry struct {
	A Mat
	B Vec
}

// Kind is the type of an isometry.
type Kind int

// The five types of Chasles's theorem.
const (
	Identity Kind = iota
	Translation
	Rotation
	Reflection
	Glide
)

func (k Kind) String() string {
	return [...]string{"identity", "translation", "rotation", "reflection", "glide reflection"}[k]
}

// R returns the rational number n/d.
func R(n, d int64) *big.Rat { return big.NewRat(n, d) }

// V returns the point (x, y) with integer coordinates.
func V(x, y int64) Vec { return Vec{R(x, 1), R(y, 1)} }

func add(a, b *big.Rat) *big.Rat { return new(big.Rat).Add(a, b) }
func sub(a, b *big.Rat) *big.Rat { return new(big.Rat).Sub(a, b) }
func mul(a, b *big.Rat) *big.Rat { return new(big.Rat).Mul(a, b) }

func (u Vec) Add(v Vec) Vec        { return Vec{add(u[0], v[0]), add(u[1], v[1])} }
func (u Vec) Sub(v Vec) Vec        { return Vec{sub(u[0], v[0]), sub(u[1], v[1])} }
func (u Vec) Scale(t *big.Rat) Vec { return Vec{mul(t, u[0]), mul(t, u[1])} }
func (u Vec) Dot(v Vec) *big.Rat   { return add(mul(u[0], v[0]), mul(u[1], v[1])) }
func (u Vec) Equal(v Vec) bool     { return u[0].Cmp(v[0]) == 0 && u[1].Cmp(v[1]) == 0 }
func (u Vec) IsZero() bool         { return u[0].Sign() == 0 && u[1].Sign() == 0 }
func (u Vec) String() string       { return fmt.Sprintf("(%s, %s)", u[0].RatString(), u[1].RatString()) }

// Apply returns A x.
func (a Mat) Apply(x Vec) Vec {
	return Vec{add(mul(a[0][0], x[0]), mul(a[0][1], x[1])), add(mul(a[1][0], x[0]), mul(a[1][1], x[1]))}
}

// Mul returns the product a b.
func (a Mat) Mul(b Mat) Mat {
	var c Mat
	for i := 0; i < 2; i++ {
		for j := 0; j < 2; j++ {
			c[i][j] = add(mul(a[i][0], b[0][j]), mul(a[i][1], b[1][j]))
		}
	}
	return c
}

// Det returns the determinant of a.
func (a Mat) Det() *big.Rat { return sub(mul(a[0][0], a[1][1]), mul(a[0][1], a[1][0])) }

// IsIdentity reports whether a is the identity matrix.
func (a Mat) IsIdentity() bool {
	return a[0][0].Cmp(R(1, 1)) == 0 && a[1][1].Cmp(R(1, 1)) == 0 && a[0][1].Sign() == 0 && a[1][0].Sign() == 0
}

// IsOrthogonal reports whether the columns of a are orthonormal.
func (a Mat) IsOrthogonal() bool {
	c0, c1 := Vec{a[0][0], a[1][0]}, Vec{a[0][1], a[1][1]}
	return c0.Dot(c0).Cmp(R(1, 1)) == 0 && c1.Dot(c1).Cmp(R(1, 1)) == 0 && c0.Dot(c1).Sign() == 0
}

// Apply returns f(x).
func (f Isometry) Apply(x Vec) Vec { return f.A.Apply(x).Add(f.B) }

// Compose returns f g, the map x -> f(g(x)).
func Compose(f, g Isometry) Isometry {
	return Isometry{A: f.A.Mul(g.A), B: f.A.Apply(g.B).Add(f.B)}
}

// Equal reports whether f and g are the same map.
func (f Isometry) Equal(g Isometry) bool {
	for i := 0; i < 2; i++ {
		for j := 0; j < 2; j++ {
			if f.A[i][j].Cmp(g.A[i][j]) != 0 {
				return false
			}
		}
	}
	return f.B.Equal(g.B)
}

// Id returns the identity map.
func Id() Isometry { return Isometry{A: Mat{{R(1, 1), R(0, 1)}, {R(0, 1), R(1, 1)}}, B: V(0, 0)} }

// Reflect returns the reflection in the line through p with normal vector n:
// x -> x - 2 ((x - p) . n / n . n) n.
func Reflect(p, n Vec) Isometry {
	t := new(big.Rat).Quo(R(2, 1), n.Dot(n))
	var a Mat
	for i := 0; i < 2; i++ {
		for j := 0; j < 2; j++ {
			a[i][j] = new(big.Rat).Neg(mul(t, mul(n[i], n[j])))
			if i == j {
				a[i][j] = add(a[i][j], R(1, 1))
			}
		}
	}
	return Isometry{A: a, B: n.Scale(mul(t, p.Dot(n)))}
}

// Bisector returns the reflection that swaps the distinct points p and q, the
// reflection in their perpendicular bisector.
func Bisector(p, q Vec) Isometry {
	mid := p.Add(q).Scale(R(1, 2))
	return Reflect(mid, q.Sub(p))
}

// region classify
// Classify returns the type of the isometry f, by the theorem of Chasles.
func Classify(f Isometry) Kind {
	if f.A.Det().Sign() > 0 {
		switch {
		case !f.A.IsIdentity():
			return Rotation
		case f.B.IsZero():
			return Identity
		default:
			return Translation
		}
	}
	// f f is the translation by A B + B. It is the identity exactly
	// when f is a reflection.
	if f.A.Apply(f.B).Add(f.B).IsZero() {
		return Reflection
	}
	return Glide
}

// endregion classify

// region decompose
// Decompose returns reflections r1, ..., rk with k <= 3 and f = r1 r2 ... rk.
// Each step makes one more of the points O, E1, E2 fixed, as in the proof of
// the three reflections theorem.
func Decompose(f Isometry) []Isometry {
	var rs []Isometry
	g := f
	for _, p := range []Vec{V(0, 0), V(1, 0), V(0, 1)} {
		q := g.Apply(p)
		if !q.Equal(p) {
			r := Bisector(q, p)
			rs = append(rs, r)
			g = Compose(r, g)
		}
	}
	return rs
}

// endregion decompose

// Product returns r1 r2 ... rk, and the identity for no maps.
func Product(rs []Isometry) Isometry {
	f := Id()
	for _, r := range rs {
		f = Compose(f, r)
	}
	return f
}
