// Package energy has two schemes that keep or decrease an energy, for N9,
// Chapter 8: CrankNicolson is alg:pne-crank, for the heat equation, and
// Energy is alg:pne-energy, the discrete energy of the leapfrog scheme.
package energy

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/N9/heat"
)

// region crank

// CrankNicolson does the given number of steps of the Crank-Nicolson scheme
// with mu = tau/delta^2, and keeps the two end values.
func CrankNicolson(u []float64, mu float64, steps int) []float64 {
	for ; steps > 0; steps-- {
		u = heat.Implicit(heat.Explicit(u, mu/2, 1), mu/2, 1)
	}
	return u
}

// endregion

// Norm returns the discrete L^2 norm of a row with the step delta in space.
func Norm(u []float64, delta float64) float64 {
	sum := 0.0
	for _, v := range u {
		sum += v * v
	}
	return math.Sqrt(delta * sum)
}

// region energy

// Energy returns the discrete energy of two rows of the leapfrog scheme.
func Energy(old, now []float64, c, delta, tau float64) float64 {
	sum := 0.0
	for j := 0; j < len(now)-1; j++ {
		v := (now[j] - old[j]) / tau
		sum += v*v + c*c/(delta*delta)*(now[j+1]-now[j])*(old[j+1]-old[j])
	}
	return delta / 2 * sum
}

// endregion

// Energies does the given number of leapfrog steps from the rows old and
// now, and returns the smallest and the largest energy of two rows.
func Energies(old, now []float64, c, delta, tau float64, steps int) (lo, hi float64) {
	old, now = append([]float64(nil), old...), append([]float64(nil), now...)
	lambda := c * tau / delta
	lo = Energy(old, now, c, delta, tau)
	hi = lo
	for ; steps > 0; steps-- {
		for j := 1; j < len(now)-1; j++ {
			old[j] = 2*now[j] - old[j] + lambda*lambda*(now[j+1]-2*now[j]+now[j-1])
		}
		old, now = now, old
		e := Energy(old, now, c, delta, tau)
		lo, hi = math.Min(lo, e), math.Max(hi, e)
	}
	return lo, hi
}
