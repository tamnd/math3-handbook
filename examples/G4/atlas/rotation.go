package atlas

import "math"

// This file serves G4, Chapter 1: a rotation from its axis and angle and back, the ball of radius pi with its
// antipodal points glued as a picture of SO(3), and the Cayley chart (alg:smf-axis-angle).

// Mat3 is a 3 by 3 matrix, stored by rows.
type Mat3 [3][3]float64

// region axisangle

// Identity returns the 3 by 3 identity matrix.
func Identity() Mat3 { return Mat3{{1, 0, 0}, {0, 1, 0}, {0, 0, 1}} }

// Hat returns the skew-symmetric matrix K of the vector w, with K v = w x v.
func Hat(w Vec3) Mat3 {
	return Mat3{{0, -w[2], w[1]}, {w[2], 0, -w[0]}, {-w[1], w[0], 0}}
}

// Vee returns the vector w of a skew-symmetric matrix K = Hat(w), from the part K - K^T of any matrix K.
func Vee(k Mat3) Vec3 {
	return Vec3{(k[2][1] - k[1][2]) / 2, (k[0][2] - k[2][0]) / 2, (k[1][0] - k[0][1]) / 2}
}

// Mul returns the product a b.
func Mul(a, b Mat3) (c Mat3) {
	for i := 0; i < 3; i++ {
		for j := 0; j < 3; j++ {
			for k := 0; k < 3; k++ {
				c[i][j] += a[i][k] * b[k][j]
			}
		}
	}
	return c
}

// Add returns a + s b.
func Add(a Mat3, s float64, b Mat3) (c Mat3) {
	for i := 0; i < 3; i++ {
		for j := 0; j < 3; j++ {
			c[i][j] = a[i][j] + s*b[i][j]
		}
	}
	return c
}

// Rotation returns the rotation by the angle theta about the unit vector n, by the formula of Rodrigues
// R = I + sin(theta) K + (1 - cos(theta)) K^2 with K = Hat(n).
func Rotation(n Vec3, theta float64) Mat3 {
	k := Hat(n)
	return Add(Add(Identity(), math.Sin(theta), k), 1-math.Cos(theta), Mul(k, k))
}

// Ball returns the point theta n of the closed ball of radius pi for a rotation R of SO(3): the angle theta in
// [0, pi] from the trace, and the axis n from the skew part of R, or from R + I when theta = pi. At theta = pi the two
// points pi n and -pi n give the same rotation; Ball returns the one whose first nonzero entry is positive.
func Ball(r Mat3) Vec3 {
	c := (r[0][0] + r[1][1] + r[2][2] - 1) / 2
	c = math.Max(-1, math.Min(1, c))
	theta := math.Acos(c)
	if theta < 1e-12 {
		return Vec3{}
	}
	var n Vec3
	if math.Pi-theta > 1e-6 {
		w := Vee(r)
		s := math.Sin(theta)
		n = Vec3{w[0] / s, w[1] / s, w[2] / s}
	} else {
		// R + I = 2 n n^T at the angle pi: take the column of largest length.
		best := -1.0
		for j := 0; j < 3; j++ {
			col := Vec3{r[0][j], r[1][j], r[2][j]}
			col[j]++
			if l := math.Sqrt(col[0]*col[0] + col[1]*col[1] + col[2]*col[2]); l > best {
				best = l
				n = Vec3{col[0] / l, col[1] / l, col[2] / l}
			}
		}
		n = canonical(n)
	}
	l := math.Sqrt(n[0]*n[0] + n[1]*n[1] + n[2]*n[2])
	return Vec3{theta * n[0] / l, theta * n[1] / l, theta * n[2] / l}
}

// canonical returns n or -n, whichever has its first entry that is not zero positive.
func canonical(n Vec3) Vec3 {
	for _, x := range n {
		if math.Abs(x) > 1e-12 {
			if x < 0 {
				return Vec3{-n[0], -n[1], -n[2]}
			}
			return n
		}
	}
	return n
}

// FromBall returns the rotation of the point v of the ball of radius pi: the angle |v| about the axis v/|v|.
func FromBall(v Vec3) Mat3 {
	t := math.Sqrt(v[0]*v[0] + v[1]*v[1] + v[2]*v[2])
	if t == 0 {
		return Identity()
	}
	return Rotation(Vec3{v[0] / t, v[1] / t, v[2] / t}, t)
}

// endregion

// region cayley

// Inverse returns the inverse of a, by the adjugate, and its determinant.
func Inverse(a Mat3) (Mat3, float64) {
	var adj Mat3
	for i := 0; i < 3; i++ {
		for j := 0; j < 3; j++ {
			i1, i2 := (j+1)%3, (j+2)%3
			j1, j2 := (i+1)%3, (i+2)%3
			adj[i][j] = a[i1][j1]*a[i2][j2] - a[i1][j2]*a[i2][j1]
		}
	}
	det := a[0][0]*adj[0][0] + a[0][1]*adj[1][0] + a[0][2]*adj[2][0]
	for i := 0; i < 3; i++ {
		for j := 0; j < 3; j++ {
			adj[i][j] /= det
		}
	}
	return adj, det
}

// Cayley returns the Cayley chart of a rotation A of angle less than pi: the vector of the skew-symmetric matrix
// (I - A)(I + A)^{-1}. It equals -tan(theta/2) n for the rotation by theta about n.
func Cayley(a Mat3) Vec3 {
	inv, _ := Inverse(Add(Identity(), 1, a))
	return Vee(Mul(Add(Identity(), -1, a), inv))
}

// CayleyInv returns the rotation (I - S)(I + S)^{-1} of the skew-symmetric matrix S = Hat(w), the inverse of the
// Cayley chart. It is defined for every w in R^3.
func CayleyInv(w Vec3) Mat3 {
	s := Hat(w)
	inv, _ := Inverse(Add(Identity(), 1, s))
	return Mul(Add(Identity(), -1, s), inv)
}

// Dist returns the largest entry of |a - b|.
func Dist(a, b Mat3) float64 {
	d := 0.0
	for i := 0; i < 3; i++ {
		for j := 0; j < 3; j++ {
			d = math.Max(d, math.Abs(a[i][j]-b[i][j]))
		}
	}
	return d
}

// endregion
