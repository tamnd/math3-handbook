// Package lyapunov computes the examples of C24 Chapter 5, "Lyapunov
// functions and LaSalle's principle".
//
// It imports packages linsys and simulate and copies none of their
// functions. It solves the Lyapunov equation A^T P + P A = -Q through the
// Kronecker system, evaluates Sontag's universal formula, runs the swing-up
// law of the pendulum with the switch to a linear law near the top, and
// applies the safety filter of Section 5.8 to the car that keeps its
// distance.
package lyapunov

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/C24/linsys"
	"github.com/tamnd/math3-handbook/examples/C24/simulate"
)

// LyapunovSolve returns the matrix P with A^T P + P A = -Q. The unknowns are
// the entries P_ij in rows, and the n^2 linear equations are solved with
// linsys.Solve. The answer is unique when no two eigenvalues of A sum to 0.
func LyapunovSolve(a, q linsys.Matrix) linsys.Matrix {
	n := len(a)
	m := linsys.New(n*n, n*n)
	y := make([]float64, n*n)
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			row := i*n + j
			y[row] = -q[i][j]
			for k := 0; k < n; k++ {
				m[row][k*n+j] += a[k][i] // (A^T P)_ij = sum_k A_ki P_kj
				m[row][i*n+k] += a[k][j] // (P A)_ij = sum_k P_ik A_kj
			}
		}
	}
	p := linsys.Solve(m, y)
	out := linsys.New(n, n)
	for i := 0; i < n; i++ {
		copy(out[i], p[i*n:(i+1)*n])
	}
	return out
}

// region sontag
// Phi returns Sontag's function phi(a, beta) of eq:lyct-phi for beta >= 0,
// with phi(a, 0) = 0 for a < 0. For a < 0 it uses the form
// beta / (sqrt(a^2 + beta^2) - a) of eq:lyct-phi-alt, which has no
// cancellation and is defined at beta = 0.
func Phi(a, beta float64) float64 {
	r := math.Hypot(a, beta)
	if a < 0 {
		return beta / (r - a)
	}
	return (a + r) / beta
}

// Sontag returns the law k = -phi(a, |b|^2) b^T of eq:lyct-sontag at a point
// where V has the derivative a along f and the row b along the inputs.
func Sontag(a float64, b []float64) []float64 {
	var nb float64
	for _, v := range b {
		nb += v * v
	}
	s := Phi(a, nb)
	k := make([]float64, len(b))
	for i, v := range b {
		k[i] = -s * v
	}
	return k
}

// endregion sontag

// Energy returns E = theta'^2/2 + cos(theta) - 1 of eq:lyct-energy.
func Energy(x []float64) float64 {
	return 0.5*x[1]*x[1] + math.Cos(x[0]) - 1
}

// Pendulum is the field of eq:lyct-pendulum with the state (theta, theta')
// and the control u[0].
func Pendulum(x, u []float64) []float64 {
	return []float64{x[1], math.Sin(x[0]) - u[0]*math.Cos(x[0])}
}

// SwingLaw returns u = k E theta' cos(theta) of eq:lyct-swing-law.
func SwingLaw(k float64, x []float64) float64 {
	return k * Energy(x) * x[1] * math.Cos(x[0])
}

// Wrap returns the angle in (-pi, pi] that differs from theta by a multiple
// of 2 pi.
func Wrap(theta float64) float64 {
	t := math.Mod(theta+math.Pi, 2*math.Pi)
	if t <= 0 {
		t += 2 * math.Pi
	}
	return t - math.Pi
}

// Swing holds the result of SwingUp.
type Swing struct {
	Enter     float64    // the time when the state enters Q
	AtEnter   [2]float64 // the state then, with the angle in (-pi, pi]
	MaxU      float64    // the largest |u| of the swing-up law before it
	Monotone  bool       // whether E increased at each step before it
	MaxULin   float64    // the largest |u| of the linear law afterwards
	End       [2]float64 // the state at the end of the linear phase
	Entered   bool       // false if Q was not reached before tmax
	FirstPass [2]float64 // the times when E passes -1 and -0.1
}

// SwingUp runs the law of ex:lyct-swing-weak with Runge-Kutta steps of size
// h: the swing-up law until x^T P x <= 0.005 with the angle in (-pi, pi],
// then u = 2 theta + 2 theta' for the time tlin.
func SwingUp(k, theta0, omega0, h, tmax, tlin float64) Swing {
	p := [2][2]float64{{1.5, 0.5}, {0.5, 0.5}}
	inQ := func(x []float64) bool {
		q0, q1 := Wrap(x[0]), x[1]
		return p[0][0]*q0*q0+2*p[0][1]*q0*q1+p[1][1]*q1*q1 <= 0.005
	}
	swing := func(x, _ []float64) []float64 {
		return Pendulum(x, []float64{SwingLaw(k, x)})
	}
	lin := func(x, _ []float64) []float64 {
		return Pendulum(x, []float64{2*Wrap(x[0]) + 2*x[1]})
	}
	var r Swing
	r.Monotone = true
	r.FirstPass = [2]float64{math.NaN(), math.NaN()}
	x := []float64{theta0, omega0}
	t := 0.0
	last := Energy(x)
	for t < tmax {
		if inQ(x) {
			r.Entered = true
			break
		}
		r.MaxU = math.Max(r.MaxU, math.Abs(SwingLaw(k, x)))
		x = simulate.RK4Step(swing, x, nil, h)
		t += h
		e := Energy(x)
		if e < last-1e-12 {
			r.Monotone = false
		}
		last = e
		for i, m := range []float64{-1, -0.1} {
			if math.IsNaN(r.FirstPass[i]) && e > m {
				r.FirstPass[i] = t
			}
		}
	}
	r.Enter = t
	r.AtEnter = [2]float64{Wrap(x[0]), x[1]}
	for s := 0.0; s < tlin; s += h {
		r.MaxULin = math.Max(r.MaxULin, math.Abs(2*Wrap(x[0])+2*x[1]))
		x = simulate.RK4Step(lin, x, nil, h)
	}
	r.End = [2]float64{Wrap(x[0]), x[1]}
	return r
}

// region filter
// Filter returns the law of eq:lyct-filter: the point of the half space
// {u : a + b u + alphaH >= 0} nearest to w, where alphaH = alpha(h(x)).
// When b = 0 it returns w.
func Filter(w []float64, a float64, b []float64, alphaH float64) []float64 {
	psi, nb := a+alphaH, 0.0
	for i := range b {
		psi += b[i] * w[i]
		nb += b[i] * b[i]
	}
	k := append([]float64(nil), w...)
	if nb == 0 || psi >= 0 {
		return k
	}
	for i := range b {
		k[i] -= psi * b[i] / nb
	}
	return k
}

// endregion filter

// Car holds the result of RunCar.
type Car struct {
	MinU, AtMin float64 // the strongest braking and its time
	D, V        float64 // the gap and the speed at the end
	MinH        float64 // the smallest value of h = d - 1.8 v
}

// RunCar runs the car of ex:lyct-car with the cruise law w = (30 - v)/2,
// alpha(s) = lambda s and Runge-Kutta steps of size h up to the time tmax.
func RunCar(d0, v0, lambda, h, tmax float64) Car {
	law := func(x []float64) float64 {
		a := 20 - x[1]
		hv := x[0] - 1.8*x[1]
		return Filter([]float64{0.5 * (30 - x[1])}, a, []float64{-1.8}, lambda*hv)[0]
	}
	f := func(x, _ []float64) []float64 { return []float64{20 - x[1], law(x)} }
	x := []float64{d0, v0}
	r := Car{MinU: math.Inf(1), MinH: math.Inf(1)}
	for t := 0.0; t < tmax; t += h {
		if u := law(x); u < r.MinU {
			r.MinU, r.AtMin = u, t
		}
		r.MinH = math.Min(r.MinH, x[0]-1.8*x[1])
		x = simulate.RK4Step(f, x, nil, h)
	}
	r.D, r.V = x[0], x[1]
	return r
}
