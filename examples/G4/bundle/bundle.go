// Package bundle computes with the tangent bundle of S^2 for G4, Chapter 6: the transition functions of TS^2 for
// the stereographic and the graph charts, the check of the cocycle condition on triple overlaps, and the winding
// number of a loop of invertible 2 by 2 matrices, which is 2 for the clutching map of TS^2.
package bundle

import (
	"errors"
	"math"
)

// Vec2 is a point of R^2, Vec3 a point of R^3, and Mat2 a 2 by 2 matrix, indexed by row and then by column.
type (
	Vec2 [2]float64
	Vec3 [3]float64
	Mat2 [2][2]float64
)

// region cocycle

// Chart is a chart of S^2 with the derivatives that the transition functions of TS^2 need. Phi is the chart, given
// by a formula that is smooth on an open set of R^3, and DPhi is the 2 by 3 matrix of its derivative there. Psi is
// the inverse of the chart, and DPsi the 3 by 2 matrix of its derivative, whose columns span the tangent plane.
type Chart struct {
	Name string
	In   func(p Vec3) bool
	Phi  func(p Vec3) Vec2
	Psi  func(u Vec2) Vec3
	DPhi func(p Vec3) [2][3]float64
	DPsi func(u Vec2) [3][2]float64
}

// North is the stereographic chart (x, y)/(1 - z) from the north pole, defined off the north pole.
var North = Chart{
	Name: "N",
	In:   func(p Vec3) bool { return p[2] < 1-1e-9 },
	Phi:  func(p Vec3) Vec2 { return Vec2{p[0] / (1 - p[2]), p[1] / (1 - p[2])} },
	Psi: func(u Vec2) Vec3 {
		s := u[0]*u[0] + u[1]*u[1]
		return Vec3{2 * u[0] / (s + 1), 2 * u[1] / (s + 1), (s - 1) / (s + 1)}
	},
	DPhi: func(p Vec3) [2][3]float64 {
		d := 1 - p[2]
		return [2][3]float64{{1 / d, 0, p[0] / (d * d)}, {0, 1 / d, p[1] / (d * d)}}
	},
	DPsi: func(u Vec2) [3][2]float64 { return stereoInvD(u, 1) },
}

// South is the stereographic chart (x, y)/(1 + z) from the south pole, defined off the south pole.
var South = Chart{
	Name: "S",
	In:   func(p Vec3) bool { return p[2] > -1+1e-9 },
	Phi:  func(p Vec3) Vec2 { return Vec2{p[0] / (1 + p[2]), p[1] / (1 + p[2])} },
	Psi: func(u Vec2) Vec3 {
		s := u[0]*u[0] + u[1]*u[1]
		return Vec3{2 * u[0] / (s + 1), 2 * u[1] / (s + 1), (1 - s) / (s + 1)}
	},
	DPhi: func(p Vec3) [2][3]float64 {
		d := 1 + p[2]
		return [2][3]float64{{1 / d, 0, -p[0] / (d * d)}, {0, 1 / d, -p[1] / (d * d)}}
	},
	DPsi: func(u Vec2) [3][2]float64 { return stereoInvD(u, -1) },
}

// stereoInvD is the derivative of u -> (2u, e(|u|^2 - 1))/(|u|^2 + 1), the inverse of North for e = 1 and of
// South for e = -1.
func stereoInvD(u Vec2, e float64) [3][2]float64 {
	s := u[0]*u[0] + u[1]*u[1]
	q := (s + 1) * (s + 1)
	var d [3][2]float64
	for j := 0; j < 2; j++ {
		for i := 0; i < 2; i++ {
			d[i][j] = -4 * u[i] * u[j] / q
		}
		d[j][j] += 2 / (s + 1)
		d[2][j] = e * 4 * u[j] / q
	}
	return d
}

// Graph returns the graph chart of the hemisphere where the coordinate i has the sign s (1 or -1): it drops the
// coordinate i, and its inverse puts back s*sqrt(1 - |u|^2) in that place.
func Graph(i int, s float64) Chart {
	keep := [2]int{(i + 1) % 3, (i + 2) % 3}
	if keep[0] > keep[1] {
		keep[0], keep[1] = keep[1], keep[0]
	}
	var dphi [2][3]float64
	dphi[0][keep[0]], dphi[1][keep[1]] = 1, 1
	name := []string{"x", "y", "z"}[i] + map[bool]string{true: "+", false: "-"}[s > 0]
	return Chart{
		Name: name,
		In:   func(p Vec3) bool { return s*p[i] > 1e-9 },
		Phi:  func(p Vec3) Vec2 { return Vec2{p[keep[0]], p[keep[1]]} },
		Psi: func(u Vec2) Vec3 {
			var p Vec3
			p[keep[0]], p[keep[1]] = u[0], u[1]
			p[i] = s * math.Sqrt(1-u[0]*u[0]-u[1]*u[1])
			return p
		},
		DPhi: func(Vec3) [2][3]float64 { return dphi },
		DPsi: func(u Vec2) [3][2]float64 {
			var d [3][2]float64
			d[keep[0]][0], d[keep[1]][1] = 1, 1
			r := math.Sqrt(1 - u[0]*u[0] - u[1]*u[1])
			d[i][0], d[i][1] = -s*u[0]/r, -s*u[1]/r
			return d
		},
	}
}

// Transition returns the transition function g_ba(p) of TS^2 at a point p of the overlap of the charts a and b:
// the Jacobian matrix of Phi_b o Psi_a at Phi_a(p), as the product DPhi_b(p) DPsi_a(Phi_a(p)) by the chain rule.
// It sends the components of a tangent vector in the chart a to its components in the chart b.
func Transition(a, b Chart, p Vec3) Mat2 {
	db, da := b.DPhi(p), a.DPsi(a.Phi(p))
	var g Mat2
	for i := 0; i < 2; i++ {
		for j := 0; j < 2; j++ {
			for k := 0; k < 3; k++ {
				g[i][j] += db[i][k] * da[k][j]
			}
		}
	}
	return g
}

// Mul returns the product AB.
func Mul(A, B Mat2) Mat2 {
	var C Mat2
	for i := 0; i < 2; i++ {
		for j := 0; j < 2; j++ {
			C[i][j] = A[i][0]*B[0][j] + A[i][1]*B[1][j]
		}
	}
	return C
}

// CocycleDefect returns the largest entry of |g_ca(p) - g_cb(p) g_ba(p)| at a point p of the three charts, which
// the cocycle condition says is 0.
func CocycleDefect(a, b, c Chart, p Vec3) float64 {
	lhs, rhs := Transition(a, c, p), Mul(Transition(b, c, p), Transition(a, b, p))
	d := 0.0
	for i := 0; i < 2; i++ {
		for j := 0; j < 2; j++ {
			d = math.Max(d, math.Abs(lhs[i][j]-rhs[i][j]))
		}
	}
	return d
}

// InversionJacobian is the closed form of the transition from North to South, the Jacobian of u -> u/|u|^2:
// (|u|^2 I - 2 u u^T)/|u|^4.
func InversionJacobian(u Vec2) Mat2 {
	s := u[0]*u[0] + u[1]*u[1]
	var g Mat2
	for i := 0; i < 2; i++ {
		for j := 0; j < 2; j++ {
			g[i][j] = -2 * u[i] * u[j] / (s * s)
		}
		g[i][i] += 1 / s
	}
	return g
}

// endregion

// region clutching

// Loop is a loop of invertible 2 by 2 matrices, a map of the angle t in [0, 2 pi] with Loop(2 pi) = Loop(0).
type Loop func(t float64) Mat2

// Det returns the determinant of A.
func Det(A Mat2) float64 { return A[0][0]*A[1][1] - A[0][1]*A[1][0] }

// ErrDet reports a loop whose determinant is 0 or changes its sign at a sample point.
var ErrDet = errors.New("bundle: the determinant vanishes or changes its sign along the loop")

// Winding returns the winding number of the loop A, sampled at the n angles 2 pi k/n, and the sign of its
// determinant. The determinant must keep one sign, so the loop stays in one of the two parts of GL(2, R). The winding
// number is the sum of the angle steps of the first column, each step taken in (-pi, pi], divided by 2 pi. It is
// correct when each true step is less than pi in size, which holds for n large enough.
func Winding(A Loop, n int) (w float64, sign int, err error) {
	col := func(t float64) Vec2 { M := A(t); return Vec2{M[0][0], M[1][0]} }
	d0 := Det(A(0))
	if d0 == 0 {
		return 0, 0, ErrDet
	}
	sum := 0.0
	prev := col(0)
	for k := 1; k <= n; k++ {
		t := 2 * math.Pi * float64(k) / float64(n)
		if Det(A(t))*d0 <= 0 {
			return 0, 0, ErrDet
		}
		c := col(t)
		sum += math.Atan2(prev[0]*c[1]-prev[1]*c[0], prev[0]*c[0]+prev[1]*c[1])
		prev = c
	}
	sign = 1
	if d0 < 0 {
		sign = -1
	}
	return sum / (2 * math.Pi), sign, nil
}

// TS2Clutching is the clutching map of TS^2 for the stereographic charts: the transition from North to South on the
// circle |u| = r, at the angle t. On the equator r = 1 it is the reflection I - 2 u u^T.
func TS2Clutching(r float64) Loop {
	return func(t float64) Mat2 { return InversionJacobian(Vec2{r * math.Cos(t), r * math.Sin(t)}) }
}

// Rotation returns the loop of rotations by the angle k t.
func Rotation(k float64) Loop {
	return func(t float64) Mat2 {
		c, s := math.Cos(k*t), math.Sin(k*t)
		return Mat2{{c, -s}, {s, c}}
	}
}

// endregion
