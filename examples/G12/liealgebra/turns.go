package liealgebra

import "math"

// Rotation is a matrix of SO(3).
type Rotation [3][3]float64

// Mul returns the product a b.
func (a Rotation) Mul(b Rotation) Rotation {
	var c Rotation
	for i := range c {
		for j := range c {
			for k := range c {
				c[i][j] += a[i][k] * b[k][j]
			}
		}
	}
	return c
}

// Rx returns the turn by t radians about the x-axis.
func Rx(t float64) Rotation {
	s, c := math.Sincos(t)
	return Rotation{{1, 0, 0}, {0, c, -s}, {0, s, c}}
}

// Ry returns the turn by t radians about the y-axis.
func Ry(t float64) Rotation {
	s, c := math.Sincos(t)
	return Rotation{{c, 0, s}, {0, 1, 0}, {-s, 0, c}}
}

// FourTurns returns the product of the four turns by t: about x, about y, back about x,
// back about y. The axes stay fixed, so the first turn stands on the right.
func FourTurns(t float64) Rotation {
	return Ry(-t).Mul(Rx(-t)).Mul(Ry(t)).Mul(Rx(t))
}

// Vector returns the rotation vector: the axis times the angle, for angles in (0, pi).
func (a Rotation) Vector() [3]float64 {
	v := [3]float64{a[2][1] - a[1][2], a[0][2] - a[2][0], a[1][0] - a[0][1]}
	s := math.Sqrt(v[0]*v[0]+v[1]*v[1]+v[2]*v[2]) / 2 // the sine of the angle
	angle := math.Atan2(s, (a[0][0]+a[1][1]+a[2][2]-1)/2)
	for i := range v {
		v[i] *= angle / (2 * s)
	}
	return v
}

// Norm returns the length of v.
func Norm(v [3]float64) float64 {
	return math.Sqrt(v[0]*v[0] + v[1]*v[1] + v[2]*v[2])
}
