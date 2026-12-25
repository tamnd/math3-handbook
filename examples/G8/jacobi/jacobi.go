// Package jacobi solves Jacobi's equation along a geodesic of a Riemannian metric that is given in coordinates, and
// finds the first conjugate point of a point (Section 5.9 of G8). The curvature tensor comes from the package
// curvature of Chapter 4.
//
// The conventions are those of the book: R(X, Y)Z = nabla_X nabla_Y Z - nabla_Y nabla_X Z - nabla_[X, Y] Z, and
// Jacobi's equation says that the second derivative of J along the geodesic c is -R(J, c')c'.
package jacobi

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/G8/curvature"
)

// Metric gives the matrix g_ij at a point, on jets of order 2.
type Metric = curvature.Metric

// region integrate

// State is a geodesic at one time: the point X, the velocity V, parallel fields E[a] that form an orthonormal basis
// of the complement of V, and n - 1 fields J_c = sum_a A[a][c] E[a] with the derivatives sum_a B[a][c] E[a].
type State struct {
	X, V    []float64
	E, A, B [][]float64
}

// rate returns the time derivative of s: x' = v, the equations of a parallel field for v and the E[a], A' = B, and
// B' = -R_v A with the matrix R_v = (<R(E_a, v)v, E_b>).
func rate(g Metric, s State) State {
	_, inv, R := curvature.Riemann(g, s.X)
	G := christoffel(g, s.X, inv)
	d := State{X: s.V, V: turn(G, s.V, s.V), A: s.B, B: zero(len(s.A), len(s.A[0]))}
	for a := range s.E {
		d.E = append(d.E, turn(G, s.V, s.E[a]))
		for b := range s.E {
			r := value(R, s.E[a], s.V, s.V, s.E[b])
			for c := range s.B[a] {
				d.B[a][c] -= r * s.A[b][c]
			}
		}
	}
	return d
}

// Integrate follows the state s for the time t, by n steps of order 4.
func Integrate(g Metric, s State, t float64, n int) State {
	h := t / float64(n)
	for range n {
		k1 := rate(g, s)
		k2 := rate(g, s.plus(h/2, k1))
		k3 := rate(g, s.plus(h/2, k2))
		k4 := rate(g, s.plus(h, k3))
		s = s.plus(h/6, k1).plus(h/3, k2).plus(h/3, k3).plus(h/6, k4)
	}
	return s
}

// endregion

// Start returns the state at the time 0 with A = 0 and B = 1: the fields J_a with J_a(0) = 0 and J_a'(0) = E[a].
func Start(g Metric, x, v []float64) State {
	n := len(x)
	h, _, _ := curvature.Riemann(g, x)
	frame := [][]float64{normal(h, v)}
	for i := 0; i < n && len(frame) < n; i++ {
		w := make([]float64, n)
		w[i] = 1
		for _, e := range frame {
			w = plus(w, -inner(h, w, e), e)
		}
		if inner(h, w, w) > 1e-3*h[i][i] {
			frame = append(frame, normal(h, w))
		}
	}
	s := State{X: x, V: v, E: frame[1:], A: zero(n-1, n-1), B: zero(n-1, n-1)}
	for a := range s.B {
		s.B[a][a] = 1
	}
	return s
}

// region conjugate

// Conjugate looks for the first t in (0, end] at which det A changes its sign, along the geodesic with the point x
// and the unit velocity v. It takes n steps, and halves the step with the change until its length is below 1e-12.
func Conjugate(g Metric, x, v []float64, end float64, n int) (float64, bool) {
	h := end / float64(n)
	s := Integrate(g, Start(g, x, v), h, 4)
	for i := 1; i < n; i++ {
		next := Integrate(g, s, h, 1)
		if det(next.A)*det(s.A) <= 0 {
			a, b := 0.0, h
			for b-a > 1e-12 {
				m := (a + b) / 2
				if det(Integrate(g, s, m, 1).A)*det(s.A) > 0 {
					a = m
				} else {
					b = m
				}
			}
			return float64(i)*h + b, true
		}
		s = next
	}
	return 0, false
}

// endregion

// christoffel returns the symbols G[k][i][j] at the point x, from the first derivatives in the jets of g and the
// inverse of the matrix of g.
func christoffel(g Metric, x []float64, inv [][]float64) [][][]float64 {
	n := len(x)
	a := g(curvature.Vars(x))
	G := make([][][]float64, n)
	for k := range G {
		G[k] = zero(n, n)
		for i := range n {
			for j := range n {
				for l := range n {
					G[k][i][j] += inv[k][l] * (a[j][l].D[i] + a[i][l].D[j] - a[i][j].D[l]) / 2
				}
			}
		}
	}
	return G
}

// turn returns -G^k_ij v^i w^j, the derivative of the components of a parallel field w along a curve with the velocity v.
func turn(G [][][]float64, v, w []float64) []float64 {
	d := make([]float64, len(v))
	for k := range G {
		d[k] = -inner(G[k], v, w)
	}
	return d
}

// value returns R(a, b, c, d).
func value(R [][][][]float64, a, b, c, d []float64) float64 {
	s := 0.0
	for i := range a {
		for j := range b {
			s += a[i] * b[j] * inner(R[i][j], c, d)
		}
	}
	return s
}

// inner returns the value h(u, v) of a bilinear form.
func inner(h [][]float64, u, v []float64) float64 {
	s := 0.0
	for i := range u {
		for j := range v {
			s += h[i][j] * u[i] * v[j]
		}
	}
	return s
}

// normal returns v divided by its length.
func normal(h [][]float64, v []float64) []float64 {
	return plus(make([]float64, len(v)), 1/math.Sqrt(inner(h, v, v)), v)
}

// plus returns v + t w.
func plus(v []float64, t float64, w []float64) []float64 {
	u := make([]float64, len(v))
	for i := range v {
		u[i] = v[i] + t*w[i]
	}
	return u
}

// rows returns the matrix v + t w.
func rows(v [][]float64, t float64, w [][]float64) [][]float64 {
	u := make([][]float64, len(v))
	for i := range v {
		u[i] = plus(v[i], t, w[i])
	}
	return u
}

func (s State) plus(t float64, d State) State {
	return State{plus(s.X, t, d.X), plus(s.V, t, d.V), rows(s.E, t, d.E), rows(s.A, t, d.A), rows(s.B, t, d.B)}
}

func zero(n, m int) [][]float64 {
	a := make([][]float64, n)
	for i := range a {
		a[i] = make([]float64, m)
	}
	return a
}

// det returns the determinant, by elimination with exchange of rows.
func det(m [][]float64) float64 {
	a, d := rows(m, 0, m), 1.0
	for p := range a {
		q := p
		for i := p; i < len(a); i++ {
			if math.Abs(a[i][p]) > math.Abs(a[q][p]) {
				q = i
			}
		}
		if a[q][p] == 0 {
			return 0
		}
		if q != p {
			a[p], a[q], d = a[q], a[p], -d
		}
		d *= a[p][p]
		for i := p + 1; i < len(a); i++ {
			a[i] = plus(a[i], -a[i][p]/a[p][p], a[p])
		}
	}
	return d
}
