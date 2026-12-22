// Package lagrange computes motions of Lagrangian systems: the double pendulum
// from its Lagrangian by the classical Runge-Kutta method, the residual of
// Lagrange's equations along a sampled curve, the equilibria of the bead on a
// turning hoop, the exact motion of the pendulum, and the motion of a charge
// in a constant magnetic field (C8 Chapter 2, alg:lagm-double-pendulum and
// alg:lagm-residual).
package lagrange

import "math"

// State is a point (q1, q2, v1, v2) of the tangent bundle of a surface.
type State [4]float64

// RK4 makes one step of size h of the classical Runge-Kutta method for y' = f(y).
func RK4(f func(State) State, y State, h float64) State {
	at := func(c float64, k State) State {
		for i := range k {
			k[i] = y[i] + c*k[i]
		}
		return k
	}
	k1 := f(y)
	k2 := f(at(h/2, k1))
	k3 := f(at(h/2, k2))
	k4 := f(at(h, k3))
	for i := range y {
		y[i] += h / 6 * (k1[i] + 2*k2[i] + 2*k3[i] + k4[i])
	}
	return y
}

// DoublePendulum is the second-order field of the double pendulum with equal
// masses, equal rods and g/l = 1; y holds the two angles and their velocities.
func DoublePendulum(y State) State {
	// region double
	s, c := math.Sincos(y[0] - y[1])
	r1 := -s*y[3]*y[3] - 2*math.Sin(y[0])
	r2 := s*y[2]*y[2] - math.Sin(y[1])
	d := 2 - c*c
	return State{y[2], y[3], (r1 - c*r2) / d, (2*r2 - c*r1) / d}
	// endregion
}

// DoubleLagrangian is the Lagrangian of the same double pendulum.
func DoubleLagrangian(q, v []float64) float64 {
	return v[0]*v[0] + v[1]*v[1]/2 + v[0]*v[1]*math.Cos(q[0]-q[1]) +
		2*math.Cos(q[0]) + math.Cos(q[1])
}

// DoubleEnergy is the energy T + U of the double pendulum.
func DoubleEnergy(y State) float64 {
	return y[2]*y[2] + y[3]*y[3]/2 + y[2]*y[3]*math.Cos(y[0]-y[1]) -
		2*math.Cos(y[0]) - math.Cos(y[1])
}

// EnergyError returns the largest |E(t) - E(0)| over n steps of size h.
func EnergyError(y State, h float64, n int) float64 {
	e0, worst := DoubleEnergy(y), 0.0
	for i := 0; i < n; i++ {
		y = RK4(DoublePendulum, y, h)
		worst = math.Max(worst, math.Abs(DoubleEnergy(y)-e0))
	}
	return worst
}

// SeparationTime returns the first grid time at which the motions from y and z
// have angles at a distance more than d, or -1 when that is not before tmax.
func SeparationTime(y, z State, d, h, tmax float64) float64 {
	n := int(math.Round(tmax / h))
	for i := 1; i <= n; i++ {
		y, z = RK4(DoublePendulum, y, h), RK4(DoublePendulum, z, h)
		if math.Hypot(y[0]-z[0], y[1]-z[1]) > d {
			return float64(i) * h
		}
	}
	return -1
}

// Lagrangian is a function of the coordinates and the velocities.
type Lagrangian func(q, v []float64) float64

// Residual returns the largest component of the residual of Lagrange's
// equations of l along the points q[0], q[1], ..., taken h apart in time.
func Residual(l Lagrangian, q [][]float64, h float64) float64 {
	const eps = 1e-4
	n, worst := len(q[0]), 0.0
	var before []float64 // the values of the step before
	for k := 0; k+1 < len(q); k++ {
		// region residual
		m, v := make([]float64, n), make([]float64, n)
		for i := range m {
			m[i] = (q[k][i] + q[k+1][i]) / 2
			v[i] = (q[k+1][i] - q[k][i]) / h
		}
		now := append(partials(l, m, v, m, eps), partials(l, m, v, v, eps)...)
		for i := 0; k > 0 && i < n; i++ {
			r := (now[n+i]-before[n+i])/h - (now[i]+before[i])/2
			worst = math.Max(worst, math.Abs(r))
		}
		before = now
		// endregion
	}
	return worst
}

// partials returns the central differences of l(q, v) in the entries of x,
// where x is q or v itself.
func partials(l Lagrangian, q, v, x []float64, eps float64) []float64 {
	d := make([]float64, len(x))
	for i, c := range x {
		x[i] = c + eps
		up := l(q, v)
		x[i] = c - eps
		d[i] = (up - l(q, v)) / (2 * eps)
		x[i] = c
	}
	return d
}

// Pendulum returns the exact angle at the time t of the pendulum q” = -sin q
// that starts at rest at the angle amp, 0 < amp < pi: the angle is
// 2 arcsin(k sn(K + t, k)) with k = sin(amp/2).
func Pendulum(amp, t float64) float64 {
	k := math.Sin(amp / 2)
	// the arithmetic-geometric mean, and then the descent of the amplitude
	var a, c [12]float64
	b := math.Cos(amp / 2)
	a[0], c[0] = 1, k
	for i := 1; i < len(a); i++ {
		a[i], c[i], b = (a[i-1]+b)/2, (a[i-1]-b)/2, math.Sqrt(a[i-1]*b)
	}
	n := len(a) - 1
	quarter := math.Pi / (2 * a[n])
	phi := math.Ldexp(a[n]*(quarter+t), n)
	for i := n; i > 0; i-- {
		phi = (phi + math.Asin(c[i]/a[i]*math.Sin(phi))) / 2
	}
	return 2 * math.Asin(k*math.Sin(phi))
}

// HoopEquilibria returns the equilibria in [0, pi] of a bead on a hoop of
// radius r that turns at the rate w about its vertical diameter, and for each
// of them the second derivative of the effective potential over m r^2.
func HoopEquilibria(g, r, w float64) (angles, second []float64) {
	angles = []float64{0, math.Pi}
	if c := g / (r * w * w); c < 1 {
		angles = append(angles, math.Acos(c))
	}
	for _, q := range angles {
		second = append(second, g/r*math.Cos(q)-w*w*math.Cos(2*q))
	}
	return angles, second
}

// Charge is the field on (x, y, x', y') of a charge in the plane with the
// ratio c = eB/m of the constant magnetic field normal to the plane, and the
// acceleration a = eE/m of a constant electric field along the y axis.
func Charge(c, a float64) func(State) State {
	return func(y State) State {
		return State{y[2], y[3], c * y[3], a - c*y[2]}
	}
}
