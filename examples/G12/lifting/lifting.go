// Package lifting lifts closed paths to covering groups, for G12, Chapter 4: a path of rotations to a path of unit
// quaternions, and a closed path in SL(2, R) to its winding number.
package lifting

import (
	"errors"
	"math"
	"math/cmplx"
)

// Mat3 is a 3 by 3 matrix, by rows.
type Mat3 [3][3]float64

// Quat is the quaternion q[0] + q[1] i + q[2] j + q[3] k.
type Quat [4]float64

// Mat2 is the matrix with the rows (A, B) and (C, D).
type Mat2 struct{ A, B, C, D float64 }

var errStep = errors.New("lifting: a step is too long")

// region lift
// Section returns the unit quaternion with positive real part over a rotation by less than 180 degrees.
func Section(m Mat3) (Quat, error) {
	t := 1 + m[0][0] + m[1][1] + m[2][2]
	if t < 1e-12 {
		return Quat{}, errStep
	}
	a := math.Sqrt(t) / 2
	return Quat{a, (m[2][1] - m[1][2]) / (4 * a), (m[0][2] - m[2][0]) / (4 * a), (m[1][0] - m[0][1]) / (4 * a)}, nil
}

// Lift returns the lift of a path of rotations that starts at the identity.
func Lift(path []Mat3) ([]Quat, error) {
	q := []Quat{{1, 0, 0, 0}}
	for k := 1; k < len(path); k++ {
		s, err := Section(TransposeMul(path[k-1], path[k]))
		if err != nil {
			return nil, err
		}
		q = append(q, QuatMul(q[k-1], s))
	}
	return q, nil
}

// endregion

// TransposeMul returns the product of the transpose of a and b.
func TransposeMul(a, b Mat3) Mat3 {
	var c Mat3
	for i := range c {
		for j := range c {
			for k := range c {
				c[i][j] += a[k][i] * b[k][j]
			}
		}
	}
	return c
}

// Mul3 returns the product of a and b.
func Mul3(a, b Mat3) Mat3 {
	var c Mat3
	for i := range c {
		for j := range c {
			for k := range c {
				c[i][j] += a[i][k] * b[k][j]
			}
		}
	}
	return c
}

// QuatMul returns the product of p and q.
func QuatMul(p, q Quat) Quat {
	return Quat{
		p[0]*q[0] - p[1]*q[1] - p[2]*q[2] - p[3]*q[3],
		p[0]*q[1] + p[1]*q[0] + p[2]*q[3] - p[3]*q[2],
		p[0]*q[2] - p[1]*q[3] + p[2]*q[0] + p[3]*q[1],
		p[0]*q[3] + p[1]*q[2] - p[2]*q[1] + p[3]*q[0],
	}
}

// Rotation returns the matrix of the map v -> q v (conjugate of q) on the imaginary quaternions.
func Rotation(q Quat) Mat3 {
	a, b, c, d := q[0], q[1], q[2], q[3]
	return Mat3{
		{a*a + b*b - c*c - d*d, 2 * (b*c - a*d), 2 * (b*d + a*c)},
		{2 * (b*c + a*d), a*a - b*b + c*c - d*d, 2 * (c*d - a*b)},
		{2 * (b*d - a*c), 2 * (c*d + a*b), a*a - b*b - c*c + d*d},
	}
}

// Turn returns the rotation by t radians about the unit vector n.
func Turn(n [3]float64, t float64) Mat3 {
	s, c := math.Sincos(t / 2)
	return Rotation(Quat{c, s * n[0], s * n[1], s * n[2]})
}

// Mul returns the product of g and h.
func (g Mat2) Mul(h Mat2) Mat2 {
	return Mat2{g.A*h.A + g.B*h.C, g.A*h.B + g.B*h.D, g.C*h.A + g.D*h.C, g.C*h.B + g.D*h.D}
}

// Rot returns the rotation of the plane by t radians.
func Rot(t float64) Mat2 {
	s, c := math.Sincos(t)
	return Mat2{c, -s, s, c}
}

// region winding
// Winding returns the winding number of a closed path in SL(2, R).
func Winding(path []Mat2) (int, error) {
	sum, prev := 0.0, complex(0, 0)
	for k, g := range path {
		z := complex(g.A+g.D, g.C-g.B)
		if k > 0 {
			sum += cmplx.Phase(z * cmplx.Conj(prev))
		}
		prev = z
	}
	w := sum / (2 * math.Pi)
	if math.Abs(w-math.Round(w)) > 1e-6 {
		return 0, errors.New("lifting: the path is not closed")
	}
	return int(math.Round(w)), nil
}

// endregion
