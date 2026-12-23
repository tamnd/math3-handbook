package siegel

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/T3/characters"
	"github.com/tamnd/math3-handbook/examples/T3/progressions"
)

// WorstClass returns the largest value of |ψ(x; q, a) - x/φ(q)| over the units a modulo q, and the class where it occurs.
// The list lambda holds the values Λ(n) for n <= x.
func WorstClass(x, q int, lambda []float64) (worst float64, class int) {
	// region worst
	psi := make([]float64, q)
	for n := 1; n <= x; n++ {
		if v := lambda[n]; v != 0 {
			psi[n%q] += v
		}
	}
	units := progressions.Units(q)
	share := float64(x) / float64(len(units))
	for _, a := range units {
		if e := math.Abs(psi[a%q] - share); e > worst {
			worst, class = e, a
		}
	}
	return worst, class
	// endregion
}

// WorstModulus returns the largest value of WorstClass over the moduli q <= Q, with the modulus and the class.
func WorstModulus(x, Q int, lambda []float64) (worst float64, modulus, class int) {
	for q := 1; q <= Q; q++ {
		if e, a := WorstClass(x, q, lambda); e > worst {
			worst, modulus, class = e, q, a
		}
	}
	return worst, modulus, class
}

// FourFactors returns the coefficients b(1), ..., b(n) (at the indices 1 to n) of the product of ζ(s), L(s, χ₁), L(s, χ₂)
// and L(s, χ₁χ₂) for the characters of two fundamental discriminants.
func FourFactors(D1, D2, n int) []int {
	b := make([]int, n+1)
	b[1] = 1
	for _, chi := range []func(int) int{
		func(int) int { return 1 },
		func(m int) int { return characters.ChiD(D1, m) },
		func(m int) int { return characters.ChiD(D2, m) },
		func(m int) int { return characters.ChiD(D1, m) * characters.ChiD(D2, m) },
	} {
		next := make([]int, n+1)
		for d := 1; d <= n; d++ {
			for m, v := d, chi(d); m <= n && v != 0; m += d {
				next[m] += v * b[m/d]
			}
		}
		b = next
	}
	return b
}
