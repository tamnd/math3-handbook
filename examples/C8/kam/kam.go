// Package kam computes the examples of perturbation theory: the kicked rotor
// and its Jacobian matrix, the frequency of the Duffing oscillator from the
// Lindstedt series and from a run, the averaged Kapitza pendulum, a pendulum
// with a slowly growing length, and the divisors of a frequency vector. It
// belongs to Chapter 11 of C8, Classical Mechanics.
package kam

import "math"

// Rotor makes n steps of the kicked rotor p' = p + k sin q, q' = q + p' from
// (q, p). The angle q is reduced modulo 2 pi, the momentum is not reduced. It
// returns the last state, the Jacobian matrix of the n steps with respect to
// (q, p), and the maximum of |p| over all n+1 states.
func Rotor(k, q, p float64, n int) (float64, float64, [2][2]float64, float64) {
	// region rotor
	j := [2][2]float64{{1, 0}, {0, 1}}
	top := math.Abs(p)
	for i := 0; i < n; i++ {
		c := k * math.Cos(q)
		p += k * math.Sin(q)
		q = math.Mod(q+p, 2*math.Pi)
		for s := 0; s < 2; s++ {
			j[1][s] += c * j[0][s]
			j[0][s] += j[1][s]
		}
		top = math.Max(top, math.Abs(p))
	}
	return q, p, j, top
	// endregion
}

// Trapped tells whether the rotor started at (pi, p) stays within one turn of
// q = pi for n steps, with q not reduced.
func Trapped(k, p float64, n int) bool {
	q := math.Pi
	for i := 0; i < n; i++ {
		p += k * math.Sin(q)
		q += p
		if math.Abs(q-math.Pi) > 2*math.Pi {
			return false
		}
	}
	return true
}

// IslandWidth returns the length of the part of the line q = pi that belongs
// to the island of the fixed point (pi, 0): the largest and the smallest p on
// a grid with the given step for which the orbit is trapped for n steps. The
// scan ends at 2.6 sqrt(k), below the next islands.
func IslandWidth(k, step float64, n int) float64 {
	hi, lo := 0.0, 0.0
	for p := 0.0; p < 2.6*math.Sqrt(k); p += step {
		if Trapped(k, p, n) {
			hi = p
		}
		if Trapped(k, -p, n) {
			lo = -p
		}
	}
	return hi - lo
}

// Lindstedt returns the frequency 1 + 3 eps a^2/8 of the Duffing oscillator
// with the force -x - eps x^3 and the amplitude a, to the first order in eps.
func Lindstedt(eps, a float64) float64 {
	return 1 + 3*eps*a*a/8
}

// DuffingFrequency returns the frequency of the Duffing oscillator with the
// amplitude a > 0 and eps >= 0 from a run: m steps of RK4 up to the time of a
// quarter period by the first-order frequency, then Newton steps for x = 0.
func DuffingFrequency(eps, a float64, m int) float64 {
	// region duffing
	force := func(x float64) float64 { return -x - eps*x*x*x }
	step := func(x, v, h float64) (float64, float64) {
		k1, l1 := v, force(x)
		k2, l2 := v+h/2*l1, force(x+h/2*k1)
		k3, l3 := v+h/2*l2, force(x+h/2*k2)
		k4, l4 := v+h*l3, force(x+h*k3)
		return x + h/6*(k1+2*k2+2*k3+k4), v + h/6*(l1+2*l2+2*l3+l4)
	}
	t, x, v := math.Pi/2/(1+3*eps*a*a/8), a, 0.0
	for i := 0; i < m; i++ {
		x, v = step(x, v, t/float64(m))
	}
	for i := 0; i < 20 && math.Abs(x) > 1e-14*a; i++ {
		s := -x / v
		x, v = step(x, v, s)
		t += s
	}
	return math.Pi / 2 / t
	// endregion
}

// DuffingExact returns the same frequency from the period integral, by the
// midpoint rule with n nodes.
func DuffingExact(eps, a float64, n int) float64 {
	sum := 0.0
	for i := 0; i < n; i++ {
		s := math.Sin((float64(i) + 0.5) * math.Pi / 2 / float64(n))
		sum += 1 / math.Sqrt(1+eps*a*a/2*(1+s*s))
	}
	return float64(n) / sum
}

// run integrates y' = f(t, y) for two unknowns with n steps of RK4 and calls
// see after every step.
func run(f func(t float64, y [2]float64) [2]float64, y [2]float64, t, h float64, n int, see func(t float64, y [2]float64)) {
	add := func(y, k [2]float64, c float64) [2]float64 {
		return [2]float64{y[0] + c*k[0], y[1] + c*k[1]}
	}
	for i := 0; i < n; i++ {
		s := t + float64(i)*h
		k1 := f(s, y)
		k2 := f(s+h/2, add(y, k1, h/2))
		k3 := f(s+h/2, add(y, k2, h/2))
		k4 := f(s+h, add(y, k3, h))
		for j := range y {
			y[j] += h / 6 * (k1[j] + 2*k2[j] + 2*k3[j] + k4[j])
		}
		see(s+h, y)
	}
}

// KapitzaGap runs the pendulum with the pivot d cos(om t), g/l = l = 1, from
// the angle phi0 with the velocity 0 up to the time end, beside its averaged
// equation. It returns the largest difference of the angles and the largest
// angle of the full motion.
func KapitzaGap(d, om, phi0, end float64, n int) (gap, top float64) {
	h := end / float64(n)
	full := make([]float64, 0, n)
	run(func(t float64, y [2]float64) [2]float64 {
		return [2]float64{y[1], (1 - d*om*om*math.Cos(om*t)) * math.Sin(y[0])}
	}, [2]float64{phi0, 0}, 0, h, n, func(_ float64, y [2]float64) { full = append(full, y[0]) })
	i, c := 0, d*d*om*om/2
	run(func(_ float64, y [2]float64) [2]float64 {
		return [2]float64{y[1], math.Sin(y[0]) - c*math.Sin(y[0])*math.Cos(y[0])}
	}, [2]float64{phi0, 0}, 0, h, n, func(_ float64, y [2]float64) {
		gap = math.Max(gap, math.Abs(y[0]-full[i]))
		top = math.Max(top, math.Abs(full[i]))
		i++
	})
	return gap, top
}

// PendulumAction returns the action of the pendulum p^2/(2 l^2) - l cos q
// (m = g = 1) with the energy e above the bottom, e < 2 l.
func PendulumAction(l, e float64) float64 {
	k2, sum, n := e/(2*l), 0.0, 64
	for i := 0; i < n; i++ {
		s, c := math.Sincos((float64(i) + 0.5) * math.Pi / 2 / float64(n))
		sum += k2 * c * c / math.Sqrt(1-k2*s*s)
	}
	return math.Sqrt(l*l*l) * 4 * sum / float64(n)
}

// SlowPendulum runs the pendulum with the length l = 1 + eps t from the angle
// q0 at rest up to the time 1/eps. It returns the energy above the bottom at
// the start and at the end, the action at the start, and the largest relative
// change of the action.
func SlowPendulum(eps, q0 float64, n int) (e0, e1, i0, change float64) {
	energy := func(t float64, y [2]float64) (l, e float64) {
		l = 1 + eps*t
		s := math.Sin(y[0] / 2)
		return l, y[1]*y[1]/(2*l*l) + 2*l*s*s
	}
	_, e0 = energy(0, [2]float64{q0, 0})
	i0 = PendulumAction(1, e0)
	run(func(t float64, y [2]float64) [2]float64 {
		l := 1 + eps*t
		return [2]float64{y[1] / (l * l), -l * math.Sin(y[0])}
	}, [2]float64{q0, 0}, 0, 1/eps/float64(n), n, func(t float64, y [2]float64) {
		l, e := energy(t, y)
		e1 = e
		change = math.Max(change, math.Abs(PendulumAction(l, e)/i0-1))
	})
	return e0, e1, i0, change
}

// LeastDivisor returns the smallest |z1 + z2 a| over the integer vectors z
// with max(|z1|, |z2|) = m >= 1, and a vector where it is taken.
func LeastDivisor(a float64, m int) (float64, [2]int) {
	best, arg := math.Inf(1), [2]int{}
	try := func(i, j int) {
		if v := math.Abs(float64(i) + float64(j)*a); v < best {
			best, arg = v, [2]int{i, j}
		}
	}
	for i := -m; i <= m; i++ {
		try(m, i)
		try(i, m)
	}
	return best, arg
}
