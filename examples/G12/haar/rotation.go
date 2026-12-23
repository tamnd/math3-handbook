// Package haar makes random matrices with the invariant law of a compact
// group: rotations of space from random unit quaternions, and orthogonal
// matrices from random reflections (G12, Chapter 5).
package haar

import (
	"math"
	"math/rand"
)

// Rotation is a 3 by 3 matrix with real entries.
type Rotation [3][3]float64

// RandomRotation returns a random element of SO(3) with the invariant law.
//
// region rotation
func RandomRotation(r *rand.Rand) Rotation {
	a, b, c, d := r.NormFloat64(), r.NormFloat64(), r.NormFloat64(), r.NormFloat64()
	n := a*a + b*b + c*c + d*d
	if n == 0 {
		return RandomRotation(r)
	}
	s := 2 / n // the matrix of v -> qv/q for q = a + bi + cj + dk
	return Rotation{
		{1 - s*(c*c+d*d), s * (b*c - a*d), s * (b*d + a*c)},
		{s * (b*c + a*d), 1 - s*(b*b+d*d), s * (c*d - a*b)},
		{s * (b*d - a*c), s * (c*d + a*b), 1 - s*(b*b+c*c)},
	}
}

// endregion

// Turn returns the turn about the unit vector n by the angle t.
func Turn(n [3]float64, t float64) Rotation {
	c, s := math.Cos(t), math.Sin(t)
	x, y, z := n[0], n[1], n[2]
	return Rotation{
		{c + x*x*(1-c), x*y*(1-c) - z*s, x*z*(1-c) + y*s},
		{x*y*(1-c) + z*s, c + y*y*(1-c), y*z*(1-c) - x*s},
		{x*z*(1-c) - y*s, y*z*(1-c) + x*s, c + z*z*(1-c)},
	}
}

// AxisAngle returns the turn about a uniform axis by an angle that is uniform
// on [0, pi]. This law is not invariant.
func AxisAngle(r *rand.Rand) Rotation {
	for {
		x, y, z := r.NormFloat64(), r.NormFloat64(), r.NormFloat64()
		if l := math.Sqrt(x*x + y*y + z*z); l > 0 {
			return Turn([3]float64{x / l, y / l, z / l}, math.Pi*r.Float64())
		}
	}
}

// Times returns the product gh.
func (g Rotation) Times(h Rotation) Rotation {
	var p Rotation
	for i := range 3 {
		for j := range 3 {
			for k := range 3 {
				p[i][j] += g[i][k] * h[k][j]
			}
		}
	}
	return p
}

// Trace returns the trace of g.
func (g Rotation) Trace() float64 { return g[0][0] + g[1][1] + g[2][2] }

// Angle returns the angle of g in [0, pi], from the trace 1 + 2 cos t.
func (g Rotation) Angle() float64 {
	return math.Acos(max(-1, min(1, (g.Trace()-1)/2)))
}
