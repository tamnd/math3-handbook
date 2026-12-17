// Package geodesic computes geodesics and parallel transport on a surface given by a chart, from the Christoffel
// symbols of its first fundamental form (G3 Chapter 8).
package geodesic

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/G3/surface"
)

// Symbols gives the Christoffel symbols at (u, v) as gam[k][i][j], with the index 0 for u and 1 for v.
type Symbols func(u, v float64) [2][2][2]float64

// FromMetric returns the symbols of the metric m, computed by surface.Christoffel with the step h.
func FromMetric(m surface.Metric, h float64) Symbols {
	return func(u, v float64) [2][2][2]float64 { return surface.Christoffel(m, u, v, h) }
}

// Revolution returns the exact symbols of the chart (phi(v) cos u, phi(v) sin u, psi(v)) with
// E = phi^2, F = 0 and G = phi'^2 + psi'^2, given phi, phi', G and G_v.
func Revolution(phi, dphi, G, dG func(v float64) float64) Symbols {
	return func(u, v float64) (gam [2][2][2]float64) {
		p, dp, g := phi(v), dphi(v), G(v)
		gam[0][0][1] = dp / p
		gam[0][1][0] = dp / p
		gam[1][0][0] = -p * dp / g
		gam[1][1][1] = dG(v) / (2 * g)
		return gam
	}
}

// SphereSymbols are the exact symbols of surface.Sphere (longitude u, latitude v).
func SphereSymbols() Symbols {
	return Revolution(math.Cos, func(v float64) float64 { return -math.Sin(v) },
		func(float64) float64 { return 1 }, func(float64) float64 { return 0 })
}

// TorusSymbols are the exact symbols of surface.Torus(a, r).
func TorusSymbols(a, r float64) Symbols {
	return Revolution(func(v float64) float64 { return a + r*math.Cos(v) },
		func(v float64) float64 { return -r * math.Sin(v) },
		func(float64) float64 { return r * r }, func(float64) float64 { return 0 })
}

// State holds a point (u, v) of the chart domain and a velocity (u', v').
type State [4]float64

// region equations

// Rate is the right side of the geodesic equations written as a system of order one: the second derivative of
// the k-th coordinate is -Gamma^k_ij d^i d^j, summed over i and j, where d = (u', v') is the velocity.
func Rate(g Symbols, y State) State {
	gam := g(y[0], y[1])
	d := [2]float64{y[2], y[3]}
	var acc [2]float64
	for k := 0; k < 2; k++ {
		for i := 0; i < 2; i++ {
			for j := 0; j < 2; j++ {
				acc[k] -= gam[k][i][j] * d[i] * d[j]
			}
		}
	}
	return State{y[2], y[3], acc[0], acc[1]}
}

// endregion

// region integrate

// Integrate solves y' = f(y) from y0 over [0, T] by n steps of the classical Runge-Kutta method of order four,
// and returns the n + 1 states.
func Integrate(f func(State) State, y0 State, T float64, n int) []State {
	h := T / float64(n)
	ys := make([]State, n+1)
	ys[0] = y0
	for s := 0; s < n; s++ {
		y := ys[s]
		k1 := f(y)
		k2 := f(axpy(y, h/2, k1))
		k3 := f(axpy(y, h/2, k2))
		k4 := f(axpy(y, h, k3))
		for i := range y {
			y[i] += h / 6 * (k1[i] + 2*k2[i] + 2*k3[i] + k4[i])
		}
		ys[s+1] = y
	}
	return ys
}

func axpy(y State, c float64, k State) State {
	for i := range y {
		y[i] += c * k[i]
	}
	return y
}

// Geodesic returns the states of the geodesic with y0 = (u, v, u', v') at the times kT/n, k = 0, ..., n.
func Geodesic(g Symbols, y0 State, T float64, n int) []State {
	return Integrate(func(y State) State { return Rate(g, y) }, y0, T, n)
}

// endregion

// region shooting

// Shoot looks for the velocity w at p for which the geodesic reaches q at t = 1. It applies Newton's method to
// F(w) = end(w) - q from the guess w, where end(w) is the point at t = 1 found with n steps, and the 2 x 2 matrix
// of F' is formed by central differences with the step dw. It returns the velocities that Newton's method
// visits, ending with the last one, and the distance from the last end point to q in the chart.
func Shoot(g Symbols, p, q, w [2]float64, n int, dw, tol float64, maxIter int) ([][2]float64, float64) {
	end := func(w [2]float64) [2]float64 {
		ys := Geodesic(g, State{p[0], p[1], w[0], w[1]}, 1, n)
		y := ys[n]
		return [2]float64{y[0] - q[0], y[1] - q[1]}
	}
	trials := [][2]float64{w}
	F := end(w)
	for it := 0; it < maxIter && math.Hypot(F[0], F[1]) > tol; it++ {
		var J [2][2]float64
		for j := 0; j < 2; j++ {
			wp, wm := w, w
			wp[j] += dw
			wm[j] -= dw
			Fp, Fm := end(wp), end(wm)
			J[0][j] = (Fp[0] - Fm[0]) / (2 * dw)
			J[1][j] = (Fp[1] - Fm[1]) / (2 * dw)
		}
		det := J[0][0]*J[1][1] - J[0][1]*J[1][0]
		w[0] -= (J[1][1]*F[0] - J[0][1]*F[1]) / det
		w[1] -= (J[0][0]*F[1] - J[1][0]*F[0]) / det
		trials = append(trials, w)
		F = end(w)
	}
	return trials, math.Hypot(F[0], F[1])
}

// endregion

// region transport

// Transport carries the tangent vector with the components w = (a, b) in the basis x_u, x_v along the curve
// c(t) = (u(t), v(t)), t in [0, T], whose derivative is dc. It solves the linear system
// a' = -Gamma^1_ij x^i' w^j, b' = -Gamma^2_ij x^i' w^j by n Runge-Kutta steps and returns (a, b) at t = T.
func Transport(g Symbols, c, dc func(t float64) [2]float64, w [2]float64, T float64, n int) [2]float64 {
	// The state holds (t, 0, a, b), so that the system has no explicit time.
	f := func(y State) State {
		p, d := c(y[0]), dc(y[0])
		gam := g(p[0], p[1])
		wv := [2]float64{y[2], y[3]}
		var r [2]float64
		for k := 0; k < 2; k++ {
			for i := 0; i < 2; i++ {
				for j := 0; j < 2; j++ {
					r[k] -= gam[k][i][j] * d[i] * wv[j]
				}
			}
		}
		return State{1, 0, r[0], r[1]}
	}
	ys := Integrate(f, State{0, 0, w[0], w[1]}, T, n)
	return [2]float64{ys[n][2], ys[n][3]}
}

// endregion
