package interior

import (
	"github.com/tamnd/math3-handbook/examples/C4/newton"
)

// Augmented returns the augmented Lagrangian L_ρ(x, ν) = f(x) + Σ ν_i h_i(x) + (ρ/2) Σ h_i(x)² as a function of
// x. With ν = 0 it is the quadratic penalty function of the problem min f subject to h(x) = 0.
func Augmented(f newton.Problem, h []newton.Problem, nu []float64, rho float64) newton.Problem {
	w := func(x []float64) []float64 { // the weights ν_i + ρ h_i(x)
		v := make([]float64, len(h))
		for i := range h {
			v[i] = nu[i] + rho*h[i].F(x)
		}
		return v
	}
	return newton.Problem{
		F: func(x []float64) float64 {
			s := f.F(x)
			for i := range h {
				hi := h[i].F(x)
				s += nu[i]*hi + rho/2*hi*hi
			}
			return s
		},
		Grad: func(x []float64) []float64 {
			g, v := f.Grad(x), w(x)
			for i := range h {
				for j, d := range h[i].Grad(x) {
					g[j] += v[i] * d
				}
			}
			return g
		},
		Hess: func(x []float64) [][]float64 {
			H, v := f.Hess(x), w(x)
			for i := range h {
				d, Hi := h[i].Grad(x), h[i].Hess(x)
				for j := range H {
					for k := range H[j] {
						H[j][k] += v[i]*Hi[j][k] + rho*d[j]*d[k]
					}
				}
			}
			return H
		},
	}
}

// Round is one outer step of the penalty method or of the method of multipliers: the minimizer X of the
// subproblem for the parameter Rho, the multiplier estimate Nu after the step, and the number of Newton steps.
type Round struct {
	Rho    float64
	X      []float64
	Nu     []float64
	Newton int
}

func minimize(p newton.Problem, x []float64) newton.Trace {
	return newton.Damped(p, x, 0.25, 0.5, 1e-24, 200)
}

// Penalty runs the quadratic penalty method: it minimizes f + (ρ/2)‖h‖² by damped Newton from the last minimizer,
// records the multiplier estimate ρ h(x_ρ), and multiplies ρ by factor, for the given number of rounds.
func Penalty(f newton.Problem, h []newton.Problem, x0 []float64, rho0, factor float64, rounds int) []Round {
	x, rho := append([]float64(nil), x0...), rho0
	zero := make([]float64, len(h))
	var out []Round
	for k := 0; k < rounds; k++ {
		tr := minimize(Augmented(f, h, zero, rho), x)
		x = tr.X
		est := make([]float64, len(h))
		for i := range h {
			est[i] = rho * h[i].F(x)
		}
		out = append(out, Round{rho, x, est, len(tr.Steps)})
		rho *= factor
	}
	return out
}

// Multipliers runs the method of multipliers with a fixed ρ: it minimizes L_ρ(·, ν) from the last minimizer and
// then sets ν ← ν + ρ h(x), for the given number of rounds.
func Multipliers(f newton.Problem, h []newton.Problem, x0, nu0 []float64, rho float64, rounds int) []Round {
	x, nu := append([]float64(nil), x0...), append([]float64(nil), nu0...)
	var out []Round
	for k := 0; k < rounds; k++ {
		// region multipliers
		tr := minimize(Augmented(f, h, nu, rho), x) // minimize L_ρ(·, ν)
		x = tr.X
		next := make([]float64, len(h))
		for i := range h {
			next[i] = nu[i] + rho*h[i].F(x) // the multiplier update
		}
		nu = next
		// endregion
		out = append(out, Round{rho, x, nu, len(tr.Steps)})
	}
	return out
}
