// Package tangent computes tangent vectors and differentials of maps between manifolds in charts, for G4,
// Chapter 2: derivations as central differences, the Jacobian of a local representative, and the examples of the
// chapter on S^2, RP^2 and SO(3).
package tangent

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/G4/atlas"
)

// region derivation

// Derivation returns the derivation at x along v of a function f on an open set of R^n, by the central difference
// (f(x + hv) - f(x - hv))/(2h). Its error is of order h^2 for a smooth f.
func Derivation(f func(x []float64) float64, x, v []float64, h float64) float64 {
	n := len(x)
	plus := make([]float64, n)
	minus := make([]float64, n)
	for i := 0; i < n; i++ {
		plus[i] = x[i] + h*v[i]
		minus[i] = x[i] - h*v[i]
	}
	return (f(plus) - f(minus)) / (2 * h)
}

// endregion

// region pushforward

// Map is a map between open sets of R^n and R^m, such as the local representative psi o F o phi^{-1} of a smooth
// map F between manifolds in the charts phi and psi.
type Map func(x []float64) []float64

// Local returns the local representative psi o F o phi^{-1} of F, from the inverse of the chart phi of the source,
// the map F on the points of the source, and the chart psi of the target.
func Local[P, Q any](phiInv func(x []float64) P, f func(p P) Q, psi func(q Q) []float64) Map {
	return func(x []float64) []float64 { return psi(f(phiInv(x))) }
}

// Jacobian returns the m x n Jacobian matrix of f at x by central differences with the step h: its column j is the
// derivation of the m coordinates of f along the coordinate vector e_j.
func Jacobian(f Map, x []float64, h float64) [][]float64 {
	n := len(x)
	m := len(f(x))
	jac := make([][]float64, m)
	for i := range jac {
		jac[i] = make([]float64, n)
	}
	e := make([]float64, n)
	for j := 0; j < n; j++ {
		e[j] = 1
		for i := 0; i < m; i++ {
			fi := func(y []float64) float64 { return f(y)[i] }
			jac[i][j] = Derivation(fi, x, e, h)
		}
		e[j] = 0
	}
	return jac
}

// Pushforward returns the differential dF_p(v) in coordinates: the Jacobian matrix of the local representative at
// the point x = phi(p), times the coordinate vector v of a tangent vector at p.
func Pushforward(f Map, x, v []float64, h float64) []float64 {
	jac := Jacobian(f, x, h)
	out := make([]float64, len(jac))
	for i, row := range jac {
		for j, a := range row {
			out[i] += a * v[j]
		}
	}
	return out
}

// endregion

// region examples

// sq returns the square norm of a point of R^2.
func sq(u []float64) float64 { return u[0]*u[0] + u[1]*u[1] }

// HeightNorth is the height function h(x, y, z) = z of S^2 in the north stereographic chart: (s - 1)/(s + 1), with
// s = |u|^2.
func HeightNorth(u []float64) float64 {
	s := sq(u)
	return (s - 1) / (s + 1)
}

// QuotientLocal is the quotient map S^2 -> RP^2 from the north stereographic chart to the affine chart
// [x : y : z] -> (x/z, y/z). It is 2u/(s - 1), defined where s != 1.
var QuotientLocal = Local(
	func(u []float64) atlas.Vec3 { return atlas.North.Inv(atlas.Vec2{u[0], u[1]}) },
	func(p atlas.Vec3) atlas.Vec3 { return p },
	func(p atlas.Vec3) []float64 { return []float64{p[0] / p[2], p[1] / p[2]} },
)

// ColumnLocal is the map A -> A e_3 of SO(3) onto S^2, from the Cayley chart at the identity to the south
// stereographic chart, which contains A e_3 when the angle of A is less than pi.
var ColumnLocal = Local(
	func(w []float64) atlas.Mat3 { return atlas.CayleyInv(atlas.Vec3{w[0], w[1], w[2]}) },
	func(a atlas.Mat3) atlas.Vec3 { return atlas.Vec3{a[0][2], a[1][2], a[2][2]} },
	func(p atlas.Vec3) []float64 {
		u := atlas.South.Phi(p)
		return []float64{u[0], u[1]}
	},
)

// Polar is the inverse of the polar chart of the plane, (r, theta) -> (r cos theta, r sin theta).
func Polar(x []float64) []float64 {
	return []float64{x[0] * math.Cos(x[1]), x[0] * math.Sin(x[1])}
}

// endregion
