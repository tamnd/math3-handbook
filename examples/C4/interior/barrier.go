package interior

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/C4/newton"
)

// Centering returns t f(x) − Σ log(−g_i(x)), the function that the barrier method minimizes for the parameter t.
// Its value is +∞ outside the set where every g_i(x) < 0, so the line search of damped Newton never leaves it.
func Centering(f newton.Problem, g []newton.Problem, t float64) newton.Problem {
	return newton.Problem{
		F: func(x []float64) float64 {
			s := t * f.F(x)
			for _, gi := range g {
				v := gi.F(x)
				if v >= 0 {
					return math.Inf(1)
				}
				s -= math.Log(-v)
			}
			return s
		},
		Grad: func(x []float64) []float64 {
			r := f.Grad(x)
			for j := range r {
				r[j] *= t
			}
			for _, gi := range g {
				v := gi.F(x)
				for j, d := range gi.Grad(x) {
					r[j] += d / -v
				}
			}
			return r
		},
		Hess: func(x []float64) [][]float64 {
			H := f.Hess(x)
			for j := range H {
				for k := range H[j] {
					H[j][k] *= t
				}
			}
			for _, gi := range g {
				v := gi.F(x)
				d, Hi := gi.Grad(x), gi.Hess(x)
				for j := range H {
					for k := range H[j] {
						H[j][k] += d[j]*d[k]/(v*v) + Hi[j][k]/-v
					}
				}
			}
			return H
		},
	}
}

// Center is one outer step of the barrier method: the point X = x*(T) of the central path, the bound m/T on the
// duality gap, and the number of Newton steps of the centering.
type Center struct {
	T      float64
	X      []float64
	Gap    float64
	Newton int
}

// Barrier runs the barrier method for min f subject to g_i(x) ≤ 0 from a strictly feasible x0: it centers by
// damped Newton (α = 0.01, β = 0.5) until λ²/2 ≤ 10⁻⁵ for the Newton decrement λ, and stops when m/t < eps, else t ← κt.
func Barrier(f newton.Problem, g []newton.Problem, x0 []float64, t0, kappa, eps float64) []Center {
	x, t, m := append([]float64(nil), x0...), t0, float64(len(g))
	var out []Center
	for {
		// region barrier
		tr := newton.Damped(Centering(f, g, t), x, 0.01, 0.5, 1e-5, 500) // centering step
		x = tr.X
		out = append(out, Center{t, x, m / t, len(tr.Steps)})
		if m/t < eps { // the duality gap is at most m/t
			return out
		}
		t *= kappa
		// endregion
	}
}

// Rows turns the rows of Ax ≤ b into the constraints ⟨a_i, x⟩ − b_i ≤ 0.
func Rows(A [][]float64, b []float64) []newton.Problem {
	g := make([]newton.Problem, len(A))
	for i := range A {
		g[i] = Affine(A[i], b[i])
	}
	return g
}
