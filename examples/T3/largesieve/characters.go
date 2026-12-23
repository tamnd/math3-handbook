package largesieve

import (
	"math/cmplx"

	"github.com/tamnd/math3-handbook/examples/T3/characters"
)

// LeastNonresidue returns the least quadratic nonresidue modulo the odd prime p.
func LeastNonresidue(p int) int {
	n := 2
	for characters.Jacobi(n, p) == 1 {
		n++
	}
	return n
}

// CharacterSums returns the sum over q <= Q of q/φ(q) times the sum over the primitive characters modulo q of
// |sum of a[n-1] χ(n)|².
func CharacterSums(a []float64, Q int) float64 {
	total := 0.0
	for q := 1; q <= Q; q++ {
		weight := float64(q) / float64(characters.Phi(q))
		for _, c := range characters.All(q) {
			if !c.Primitive() {
				continue
			}
			var s complex128
			for i, x := range a {
				s += complex(x, 0) * c.At(i+1)
			}
			total += weight * real(s*cmplx.Conj(s))
		}
	}
	return total
}

// Bilinear returns two sums over q <= Q of q/φ(q) times a sum over the primitive characters modulo q: of the size of
// the sum of a[m-1] b[n-1] χ(mn) over all m and n, and of the largest size for mn <= u.
func Bilinear(a, b []float64, Q int) (all, largest float64) {
	c := make([]float64, len(a)*len(b)+1) // the coefficients of the products mn
	for i, x := range a {
		for j, y := range b {
			c[(i+1)*(j+1)] += x * y
		}
	}
	for q := 1; q <= Q; q++ {
		weight := float64(q) / float64(characters.Phi(q))
		for _, chi := range characters.All(q) {
			if !chi.Primitive() {
				continue
			}
			var s complex128
			most := 0.0
			for u := 1; u < len(c); u++ {
				s += complex(c[u], 0) * chi.At(u)
				most = max(most, cmplx.Abs(s))
			}
			all += weight * cmplx.Abs(s)
			largest += weight * most
		}
	}
	return all, largest
}
