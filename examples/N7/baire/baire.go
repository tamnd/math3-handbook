// Package baire computes the numbers of N7 Chapter 5: the Lebesgue constants
// of the Fourier partial sums, the exact weights of the closed Newton-Cotes
// rules, and the Newton iterates for the equation u + V(u^2) = g on C[0, 1]
// (alg:omap-lebesgue, alg:omap-weights and alg:omap-newton).
//
// Lebesgue returns L_n = (1/pi) times the integral of |D_n| over [0, pi], with
// the Dirichlet kernel D_n(t) = sin((n + 1/2) t) / sin(t/2). It splits [0, pi]
// at the zeros 2 pi j / (2n + 1) of D_n, where D_n has one sign on each piece,
// and integrates each piece by Simpson's rule.
//
// Weights returns the weights w_0, ..., w_n of the closed Newton-Cotes rule on
// [0, 1] with the nodes j/n, as exact rationals: w_j is the integral of the
// Lagrange polynomial that is 1 at j/n and 0 at the other nodes.
//
// Newton solves u + V(u^2) = g, with (V f)(x) the integral of f over [0, x],
// on the grid x_i = i/m. Each step solves the linear Volterra equation
// u + V(2 a u - a^2) = g for the next iterate u, where a is the last one. The
// integrals are trapezoid sums, so each step is one pass along the grid.
package baire

import (
	"math"
	"math/big"
)

// dirichlet returns D_n(t), with the value 2n + 1 at t = 0.
func dirichlet(n int, t float64) float64 {
	if t == 0 {
		return float64(2*n + 1)
	}
	return math.Sin((float64(n)+0.5)*t) / math.Sin(t/2)
}

// Lebesgue returns the Lebesgue constant L_n, with m Simpson steps (m even)
// on each piece between two zeros of D_n.
func Lebesgue(n, m int) float64 {
	// region lebesgue
	total := 0.0
	for j := 0; j <= n; j++ {
		a := 2 * math.Pi * float64(j) / float64(2*n+1)
		b := math.Min(2*math.Pi*float64(j+1)/float64(2*n+1), math.Pi)
		h := (b - a) / float64(m)
		s := math.Abs(dirichlet(n, a)) + math.Abs(dirichlet(n, b))
		for i := 1; i < m; i++ {
			c := 2.0
			if i%2 == 1 {
				c = 4
			}
			s += c * math.Abs(dirichlet(n, a+float64(i)*h))
		}
		total += s * h / 3
	}
	return total / math.Pi
	// endregion
}

// Weights returns the exact weights of the closed Newton-Cotes rule with the
// n + 1 nodes 0, 1/n, ..., 1 on [0, 1].
func Weights(n int) []*big.Rat {
	// region weights
	w := make([]*big.Rat, n+1)
	for j := 0; j <= n; j++ {
		// the coefficients of the Lagrange polynomial, lowest degree first
		p := []*big.Rat{big.NewRat(1, 1)}
		for i := 0; i <= n; i++ {
			if i == j {
				continue
			}
			// multiply by (x - i/n) / (j/n - i/n) = (n x - i) / (j - i)
			q := make([]*big.Rat, len(p)+1)
			for k := range q {
				q[k] = new(big.Rat)
			}
			d := big.NewRat(1, int64(j-i))
			for k, c := range p {
				t := new(big.Rat).Mul(c, d)
				q[k+1].Add(q[k+1], new(big.Rat).Mul(t, big.NewRat(int64(n), 1)))
				q[k].Sub(q[k], new(big.Rat).Mul(t, big.NewRat(int64(i), 1)))
			}
			p = q
		}
		// integrate over [0, 1]: x^k gives 1/(k + 1)
		w[j] = new(big.Rat)
		for k, c := range p {
			w[j].Add(w[j], new(big.Rat).Mul(c, big.NewRat(1, int64(k+1))))
		}
	}
	return w
	// endregion
}

// AbsSum returns the sum of the absolute values of the weights, the norm of
// the rule as a functional on C[0, 1].
func AbsSum(w []*big.Rat) *big.Rat {
	s := new(big.Rat)
	for _, c := range w {
		s.Add(s, new(big.Rat).Abs(c))
	}
	return s
}

// Newton returns the iterates u_0 = 0, u_1, ..., u_steps for u + V(u^2) = g,
// each as its values at the grid points i/m, i = 0, ..., m.
func Newton(g func(float64) float64, m, steps int) [][]float64 {
	// region newton
	tau := 1 / float64(m)
	a := make([]float64, m+1) // u_0 = 0
	iterates := [][]float64{a}
	for k := 0; k < steps; k++ {
		u := make([]float64, m+1)
		u[0] = g(0)
		sum := 0.0 // the trapezoid sum of 2 a u - a^2 up to the last point
		for i := 1; i <= m; i++ {
			f0 := 2*a[i-1]*u[i-1] - a[i-1]*a[i-1]
			sum += tau / 2 * f0
			// u_i + sum + (tau/2)(2 a_i u_i - a_i^2) = g(x_i)
			u[i] = (g(float64(i)*tau) - sum + tau/2*a[i]*a[i]) / (1 + tau*a[i])
			sum += tau / 2 * (2*a[i]*u[i] - a[i]*a[i])
		}
		iterates = append(iterates, u)
		a = u
	}
	return iterates
	// endregion
}
