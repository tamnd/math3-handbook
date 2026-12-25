// Package symplectic integrates separable Hamiltonian systems
// H(q, p) = T(p) + U(q) by the symplectic Euler method and by the
// Störmer-Verlet method, compares them with the explicit Euler method and the
// classical Runge-Kutta method, and computes Poisson brackets by central
// differences (C8 Chapter 8, alg:cano-symplectic-euler,
// alg:cano-stormer-verlet and alg:cano-bracket).
package symplectic

import "math"

// Field is a map R^n -> R^n, such as the gradient of T or of U.
type Field func(x []float64) []float64

// Function is a function of a point z = (q, p) of R^{2n}.
type Function func(z []float64) float64

// Method makes one step of size h from z = (q, p).
type Method func(gradT, gradU Field, z []float64, h float64) []float64

// SymplecticEuler makes one step: first the kick of p, then the drift of q.
func SymplecticEuler(gradT, gradU Field, z []float64, h float64) []float64 {
	// region euler
	n := len(z) / 2
	w := append([]float64(nil), z...)
	q, p := w[:n], w[n:]
	for i, g := range gradU(q) {
		p[i] -= h * g
	}
	for i, v := range gradT(p) {
		q[i] += h * v
	}
	return w
	// endregion
}

// StormerVerlet makes one step: half a kick, a drift, and half a kick.
func StormerVerlet(gradT, gradU Field, z []float64, h float64) []float64 {
	// region verlet
	n := len(z) / 2
	w := append([]float64(nil), z...)
	q, p := w[:n], w[n:]
	for i, g := range gradU(q) {
		p[i] -= h / 2 * g
	}
	for i, v := range gradT(p) {
		q[i] += h * v
	}
	for i, g := range gradU(q) {
		p[i] -= h / 2 * g
	}
	return w
	// endregion
}

// field is the Hamiltonian field (dT/dp, -dU/dq) at z.
func field(gradT, gradU Field, z []float64) []float64 {
	n := len(z) / 2
	out := append([]float64(nil), gradT(z[n:])...)
	for _, g := range gradU(z[:n]) {
		out = append(out, -g)
	}
	return out
}

func add(z []float64, c float64, k []float64) []float64 {
	w := append([]float64(nil), z...)
	for i := range w {
		w[i] += c * k[i]
	}
	return w
}

// ExplicitEuler makes one step z + h X_H(z).
func ExplicitEuler(gradT, gradU Field, z []float64, h float64) []float64 {
	return add(z, h, field(gradT, gradU, z))
}

// RK4 makes one step of the classical Runge-Kutta method.
func RK4(gradT, gradU Field, z []float64, h float64) []float64 {
	f := func(y []float64) []float64 { return field(gradT, gradU, y) }
	k1 := f(z)
	k2 := f(add(z, h/2, k1))
	k3 := f(add(z, h/2, k2))
	k4 := f(add(z, h, k3))
	w := append([]float64(nil), z...)
	for i := range w {
		w[i] += h / 6 * (k1[i] + 2*k2[i] + 2*k3[i] + k4[i])
	}
	return w
}

// Bracket returns the Poisson bracket {f, g} at z by central differences of
// step d.
func Bracket(f, g Function, z []float64, d float64) float64 {
	// region bracket
	n := len(z) / 2
	diff := func(f Function, i int) float64 {
		a := append([]float64(nil), z...)
		b := append([]float64(nil), z...)
		a[i] += d
		b[i] -= d
		return (f(a) - f(b)) / (2 * d)
	}
	sum := 0.0
	for i := 0; i < n; i++ {
		sum += diff(f, i)*diff(g, n+i) - diff(f, n+i)*diff(g, i)
	}
	return sum
	// endregion
}

// EnergyError runs a method for the given number of steps of size h and
// returns the last point and the largest |H - H(z)| on the way.
func EnergyError(m Method, h0 Function, gradT, gradU Field, z []float64, h float64, steps int) ([]float64, float64) {
	e, worst := h0(z), 0.0
	for i := 0; i < steps; i++ {
		z = m(gradT, gradU, z, h)
		worst = math.Max(worst, math.Abs(h0(z)-e))
	}
	return z, worst
}

// Velocity is the gradient of T(p) = |p|^2/2.
func Velocity(p []float64) []float64 { return p }

// Pendulum is the gradient of U(q) = -cos q.
func Pendulum(q []float64) []float64 { return []float64{math.Sin(q[0])} }

// PendulumEnergy is p^2/2 - cos q.
func PendulumEnergy(z []float64) float64 { return z[1]*z[1]/2 - math.Cos(z[0]) }

// Kepler is the gradient of U(q) = -1/|q| in the plane or in space.
func Kepler(q []float64) []float64 {
	r := norm(q)
	out := make([]float64, len(q))
	for i := range q {
		out[i] = q[i] / (r * r * r)
	}
	return out
}

// KeplerEnergy is |p|^2/2 - 1/|q|.
func KeplerEnergy(z []float64) float64 {
	n := len(z) / 2
	p := norm(z[n:])
	return p*p/2 - 1/norm(z[:n])
}

func norm(x []float64) float64 {
	s := 0.0
	for _, c := range x {
		s += c * c
	}
	return math.Sqrt(s)
}
