// Package metric computes with Riemannian metrics given in a chart, for G4, Chapter 7: the length of a curve by
// Simpson's rule, the length of its image in R^3 for comparison, and the Lie derivative L_X g of a metric along a
// vector field, once from the formula in coordinates and once from the flow of the field at a small time.
package metric

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/G4/flow"
)

// region length

// Metric is a Riemannian metric on an open set of R^n, given by its matrix of components g_ij(x) at the point x.
type Metric func(x []float64) [][]float64

// Curve is a smooth curve in a chart: it returns the point c(t) and the velocity c'(t).
type Curve func(t float64) (x, v []float64)

// Speed returns |v|_g = sqrt(g_ij(x) v^i v^j), the length of the vector v at x for the metric g.
func Speed(g Metric, x, v []float64) float64 {
	G := g(x)
	s := 0.0
	for i := range v {
		for j := range v {
			s += G[i][j] * v[i] * v[j]
		}
	}
	return math.Sqrt(s)
}

// Length returns the length of the curve c on [a, b] for the metric g, by Simpson's rule with n subintervals
// (n is rounded up to an even number).
func Length(g Metric, c Curve, a, b float64, n int) float64 {
	if n%2 == 1 {
		n++
	}
	h := (b - a) / float64(n)
	s := 0.0
	for k := 0; k <= n; k++ {
		x, v := c(a + float64(k)*h)
		w := 2.0
		if k == 0 || k == n {
			w = 1
		} else if k%2 == 1 {
			w = 4
		}
		s += w * Speed(g, x, v)
	}
	return s * h / 3
}

// ImageLength returns the length of the polygon through the points psi(c(t_k)) for n + 1 equally spaced times on
// [a, b], an approximation of the length of the image of c under a map psi into R^N.
func ImageLength(psi func(x []float64) []float64, c Curve, a, b float64, n int) float64 {
	h := (b - a) / float64(n)
	x0, _ := c(a)
	p := psi(x0)
	s := 0.0
	for k := 1; k <= n; k++ {
		x, _ := c(a + float64(k)*h)
		q := psi(x)
		d := 0.0
		for i := range q {
			d += (q[i] - p[i]) * (q[i] - p[i])
		}
		s += math.Sqrt(d)
		p = q
	}
	return s
}

// endregion

// region examples

// Euclid is the Euclidean metric of R^n, with the identity matrix at each point.
func Euclid(x []float64) [][]float64 {
	G := make([][]float64, len(x))
	for i := range G {
		G[i] = make([]float64, len(x))
		G[i][i] = 1
	}
	return G
}

// RoundStereo is the round metric of S^2 in the stereographic chart from the north pole,
// 4 (du^2 + dv^2) / (1 + u^2 + v^2)^2.
func RoundStereo(x []float64) [][]float64 {
	d := 1 + x[0]*x[0] + x[1]*x[1]
	l := 4 / (d * d)
	return [][]float64{{l, 0}, {0, l}}
}

// StereoInv is the inverse of the stereographic chart from the north pole: (u, v) -> (2u, 2v, u^2 + v^2 - 1) / (1 +
// u^2 + v^2).
func StereoInv(x []float64) []float64 {
	s := x[0]*x[0] + x[1]*x[1]
	return []float64{2 * x[0] / (1 + s), 2 * x[1] / (1 + s), (s - 1) / (1 + s)}
}

// TorusRevolution is the metric (a + b cos v)^2 du^2 + b^2 dv^2 that the torus of revolution with the radii a > b
// gets from R^3, in the angles (u, v).
func TorusRevolution(a, b float64) Metric {
	return func(x []float64) [][]float64 {
		r := a + b*math.Cos(x[1])
		return [][]float64{{r * r, 0}, {0, b * b}}
	}
}

// TorusPoint is the point of the torus of revolution with the radii a > b at the angles (u, v).
func TorusPoint(a, b float64) func(x []float64) []float64 {
	return func(x []float64) []float64 {
		r := a + b*math.Cos(x[1])
		return []float64{r * math.Cos(x[0]), r * math.Sin(x[0]), b * math.Sin(x[1])}
	}
}

// RotX, RotY and RotZ are the rotation fields L_x = (0, -z, y), L_y = (z, 0, -x) and L_z = (-y, x, 0) of S^2,
// pushed to the stereographic chart from the north pole.
func RotX(x []float64) []float64 {
	u, v := x[0], x[1]
	return []float64{u * v, (1 - u*u + v*v) / 2}
}

// RotY is L_y in the stereographic chart.
func RotY(x []float64) []float64 {
	u, v := x[0], x[1]
	return []float64{(v*v - u*u - 1) / 2, -u * v}
}

// RotZ is L_z in the stereographic chart.
func RotZ(x []float64) []float64 {
	return []float64{-x[1], x[0]}
}

// endregion

// region lie

// partial returns the derivative of the function f along the i-th coordinate at x, by a central difference with the
// step h.
func partial(f func(x []float64) float64, x []float64, i int, h float64) float64 {
	xp := append([]float64(nil), x...)
	xm := append([]float64(nil), x...)
	xp[i] += h
	xm[i] -= h
	return (f(xp) - f(xm)) / (2 * h)
}

// LieFormula returns the matrix of L_X g at x from the formula
// (L_X g)_ij = X^k d_k g_ij + g_kj d_i X^k + g_ik d_j X^k,
// with the derivatives of g and X by central differences with the step h.
func LieFormula(g Metric, X flow.Field, x []float64, h float64) [][]float64 {
	n := len(x)
	G, V := g(x), X(x)
	dX := make([][]float64, n) // dX[k][i] = d_i X^k
	for k := 0; k < n; k++ {
		dX[k] = make([]float64, n)
		for i := 0; i < n; i++ {
			dX[k][i] = partial(func(y []float64) float64 { return X(y)[k] }, x, i, h)
		}
	}
	L := make([][]float64, n)
	for i := 0; i < n; i++ {
		L[i] = make([]float64, n)
		for j := 0; j < n; j++ {
			s := 0.0
			for k := 0; k < n; k++ {
				s += V[k] * partial(func(y []float64) float64 { return g(y)[i][j] }, x, k, h)
				s += G[k][j]*dX[k][i] + G[i][k]*dX[k][j]
			}
			L[i][j] = s
		}
	}
	return L
}

// Pullback returns the matrix of (theta_t^* g)_x = J^T g(theta_t(x)) J, where theta_t is the flow of X computed by
// flow.Flow with m steps and J is its Jacobian matrix at x by central differences with the step h.
func Pullback(g Metric, X flow.Field, x []float64, t, h float64, m int) [][]float64 {
	n := len(x)
	J := make([][]float64, n) // J[k][i] = d_i theta^k
	for k := range J {
		J[k] = make([]float64, n)
	}
	for i := 0; i < n; i++ {
		xp := append([]float64(nil), x...)
		xm := append([]float64(nil), x...)
		xp[i] += h
		xm[i] -= h
		p, q := flow.Flow(X, xp, t, m), flow.Flow(X, xm, t, m)
		for k := 0; k < n; k++ {
			J[k][i] = (p[k] - q[k]) / (2 * h)
		}
	}
	G := g(flow.Flow(X, x, t, m))
	P := make([][]float64, n)
	for i := 0; i < n; i++ {
		P[i] = make([]float64, n)
		for j := 0; j < n; j++ {
			s := 0.0
			for k := 0; k < n; k++ {
				for l := 0; l < n; l++ {
					s += J[k][i] * G[k][l] * J[l][j]
				}
			}
			P[i][j] = s
		}
	}
	return P
}

// LieFlow returns the matrix of L_X g at x from the flow: the central difference
// (theta_t^* g - theta_{-t}^* g) / (2t), which differs from L_X g by O(t^2).
func LieFlow(g Metric, X flow.Field, x []float64, t, h float64, m int) [][]float64 {
	P, Q := Pullback(g, X, x, t, h, m), Pullback(g, X, x, -t, h, m)
	L := make([][]float64, len(x))
	for i := range L {
		L[i] = make([]float64, len(x))
		for j := range L {
			L[i][j] = (P[i][j] - Q[i][j]) / (2 * t)
		}
	}
	return L
}

// endregion
