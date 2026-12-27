// Package capacities computes numbers of the chapter on symplectic
// capacities: the energy of a shear that displaces a ball, lower bounds
// for the embedding function of ellipsoids into balls from the sequences
// N(a, b), the staircase of McDuff and Schlenk, and the pentagon example
// of Haim-Kislev and Ostrover.
package capacities

import (
	"math"
	"sort"
)

// region shear

// step is the smooth step h(t) = g(t) / (g(t) + g(1-t)), g(t) = exp(-1/t).
func step(t float64) float64 {
	g := func(s float64) float64 {
		if s <= 0 {
			return 0
		}
		return math.Exp(-1 / s)
	}
	return g(t) / (g(t) + g(1-t))
}

// ShearSpeed returns f'(p) = 2 sqrt(r1^2 - p^2) chi(p) with r1 = r + eta,
// chi = 1 on [-r, r] and chi = 0 outside (-r - eta/2, r + eta/2).
func ShearSpeed(p, r, eta float64) float64 {
	chi := step((r + eta/2 - math.Abs(p)) / (eta / 2))
	if chi == 0 {
		return 0
	}
	r1 := r + eta
	return 2 * math.Sqrt(r1*r1-p*p) * chi
}

// ShearEnergy returns the largest value of f, the integral of f', by the
// midpoint rule with the given number of steps on [-r1, r1].
func ShearEnergy(r, eta float64, steps int) float64 {
	r1 := r + eta
	d, s := 2*r1/float64(steps), 0.0
	for i := 0; i < steps; i++ {
		s += ShearSpeed(-r1+(float64(i)+0.5)*d, r, eta) * d
	}
	return s
}

// endregion

// region ech

// Terms returns the K+1 smallest numbers i*p + j*q with i, j >= 0, in
// increasing order and with repetitions, for integers 0 < p <= q.
func Terms(p, q, K int) []int {
	for L := q; ; L *= 2 {
		var v []int
		for j := 0; j*q <= L; j++ {
			for i := 0; i*p+j*q <= L; i++ {
				v = append(v, i*p+j*q)
			}
		}
		if len(v) > K { // all terms up to L are in v
			sort.Ints(v)
			return v[:K+1]
		}
	}
}

// LowerBound returns the largest quotient N_k(1, a) / N_k(1, 1) for
// 1 <= k <= K and a = m/100, m >= 100, as a fraction num/den, and the
// first k where it occurs.
func LowerBound(m, K int) (num, den, arg int) {
	n, b := Terms(100, m, K), Terms(1, 1, K)
	num, den = 0, 1
	for k := 1; k <= K; k++ {
		if n[k]*den > num*100*b[k] {
			num, den, arg = n[k], 100*b[k], k
		}
	}
	return num, den, arg
}

// endregion

// region staircase

// Staircase returns s(a) for 1 <= a <= 7 by the theorem of McDuff and
// Schlenk: s = a g_n/g_(n+1) on [a_n, b_n], s = g_(n+2)/g_(n+1) on
// [b_n, a_(n+1)], and s = (a + 1)/3 on [tau^4, 7].
func Staircase(a float64) float64 {
	tau := (1 + math.Sqrt(5)) / 2
	if a >= tau*tau*tau*tau {
		return (a + 1) / 3
	}
	g0, g1 := 1.0, 1.0 // g_n and g_(n+1), odd Fibonacci numbers
	for {
		g2 := 3*g1 - g0
		if a <= g2/g0 { // a in [a_n, b_n]
			return a * g0 / g1
		}
		if a <= (g2/g1)*(g2/g1) { // a in [b_n, a_(n+1)]
			return g2 / g1
		}
		g0, g1 = g1, g2
	}
}

// endregion

// region pentagon

// Pentagon returns the capacity c = 2 cos(pi/10)(1 + cos(pi/5)) of the
// product of the regular pentagon K with the circumradius 1 and K turned
// by 90 degrees, the area of K, and the quotient c^2 / (2 area^2).
func Pentagon() (c, area, quotient float64) {
	c = 2 * math.Cos(math.Pi/10) * (1 + math.Cos(math.Pi/5))
	area = 2.5 * math.Sin(2*math.Pi/5)
	return c, area, c * c / (2 * area * area)
}

// endregion
