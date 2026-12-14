// Package graphics holds the matrices of a renderer in homogeneous
// coordinates.
//
// A1, Chapter 6: Linear maps. This file has the transformations of
// Section 6.7: translations as matrices, the product of the steps of a
// pipeline, and the perspective projection of a camera.
package graphics

import "math"

// Mat4 is a 4 by 4 matrix that acts on homogeneous coordinates.
type Mat4 [4][4]float64

// Vec4 holds the homogeneous coordinates (x, y, z, w) of a point of space,
// or of a direction when w = 0.
type Vec4 [4]float64

// Identity returns the 4 by 4 identity matrix.
func Identity() Mat4 {
	return Mat4{{1, 0, 0, 0}, {0, 1, 0, 0}, {0, 0, 1, 0}, {0, 0, 0, 1}}
}

// region homogeneous
// Point returns the homogeneous coordinates (x, y, z, 1) of a point.
func Point(x, y, z float64) Vec4 { return Vec4{x, y, z, 1} }

// Translate returns the matrix of the translation by (a, b, c): the
// identity with the vector of the translation in its last column.
func Translate(a, b, c float64) Mat4 {
	m := Identity()
	m[0][3], m[1][3], m[2][3] = a, b, c
	return m
}

// Linear returns the matrix that applies the 3 by 3 matrix l to the
// first three coordinates and keeps w.
func Linear(l [3][3]float64) Mat4 {
	m := Identity()
	for i := 0; i < 3; i++ {
		for j := 0; j < 3; j++ {
			m[i][j] = l[i][j]
		}
	}
	return m
}

// Apply returns the product m p.
func (m Mat4) Apply(p Vec4) Vec4 {
	var q Vec4
	for i := 0; i < 4; i++ {
		for j := 0; j < 4; j++ {
			q[i] += m[i][j] * p[j]
		}
	}
	return q
}

// endregion

// RotateZ returns the rotation of space by the angle t about the z-axis.
func RotateZ(t float64) Mat4 {
	c, s := math.Cos(t), math.Sin(t)
	return Linear([3][3]float64{{c, -s, 0}, {s, c, 0}, {0, 0, 1}})
}

// RotateY returns the rotation of space by the angle t about the y-axis.
func RotateY(t float64) Mat4 {
	c, s := math.Cos(t), math.Sin(t)
	return Linear([3][3]float64{{c, 0, s}, {0, 1, 0}, {-s, 0, c}})
}

// Scale returns the matrix that multiplies the coordinates by a, b and c.
func Scale(a, b, c float64) Mat4 {
	return Linear([3][3]float64{{a, 0, 0}, {0, b, 0}, {0, 0, c}})
}

// region compose
// Mul returns the product ab, the matrix of the map "first b, then a".
func Mul(a, b Mat4) Mat4 {
	var c Mat4
	for i := 0; i < 4; i++ {
		for k := 0; k < 4; k++ {
			for j := 0; j < 4; j++ {
				c[i][j] += a[i][k] * b[k][j]
			}
		}
	}
	return c
}

// Compose returns one matrix for the steps in the order in which they
// act: Compose(model, view, proj) is the product proj view model.
func Compose(steps ...Mat4) Mat4 {
	c := Identity()
	for _, s := range steps {
		c = Mul(s, c) // the new step acts after the steps before it
	}
	return c
}

// endregion

// region project
// Perspective returns the matrix of a camera at the origin that looks
// along the negative z-axis at the screen z = -d. It sends (x, y, z, 1)
// to (d x, d y, 1, -z), so the division by w = -z gives the point
// (d x / (-z), d y / (-z)) of the screen, and 1/(-z) for the depth.
func Perspective(d float64) Mat4 {
	return Mat4{{d, 0, 0, 0}, {0, d, 0, 0}, {0, 0, 0, 1}, {0, 0, -1, 0}}
}

// Project divides by w and returns the point (x/w, y/w) of the screen.
// It returns false for w <= 0: such a point lies behind the camera, or it
// is a direction, which has no place on the screen.
func Project(p Vec4) (x, y float64, ok bool) {
	if p[3] <= 0 {
		return 0, 0, false
	}
	return p[0] / p[3], p[1] / p[3], true
}

// endregion

// RotateAxis returns the rotation by the angle t about the line through the
// origin with the direction (a, b, c), by the formula of Rodrigues:
// R = cos t I + sin t K + (1 - cos t) k k^T, where k is the unit vector of
// the axis and K is the matrix of the cross product with k.
func RotateAxis(a, b, c, t float64) Mat4 {
	n := math.Sqrt(a*a + b*b + c*c)
	k := [3]float64{a / n, b / n, c / n}
	kx := [3][3]float64{{0, -k[2], k[1]}, {k[2], 0, -k[0]}, {-k[1], k[0], 0}}
	co, si := math.Cos(t), math.Sin(t)
	var r [3][3]float64
	for i := 0; i < 3; i++ {
		for j := 0; j < 3; j++ {
			r[i][j] = si*kx[i][j] + (1-co)*k[i]*k[j]
			if i == j {
				r[i][j] += co
			}
		}
	}
	return Linear(r)
}
