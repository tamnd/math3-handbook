package torsion

import (
	"math/big"

	"github.com/tamnd/math3-handbook/examples/T4/ellcurve"
)

// Count is the number of points, with O, of y^2 = x^3 + ax + b over F_p.
func Count(a, b, p int64) int {
	pts, err := ellcurve.NewFp(p, 0, 0, 0, a, b).Points()
	if err != nil {
		panic(err)
	}
	return len(pts)
}

// region reduce
// ReductionBound returns the primes p <= maxP of good reduction for
// y^2 = x^3 + ax + b, that is p odd and p not dividing 4a^3 + 27b^2, the
// counts #E(F_p) at these primes, and their gcd. The torsion subgroup of
// E(Q) injects into each E(F_p), so its order divides the gcd.
func ReductionBound(a, b, maxP int64) (primes []int64, counts []int, g int) {
	D := Disc(a, b)
	for p := int64(3); p <= maxP; p += 2 {
		if !big.NewInt(p).ProbablyPrime(0) {
			continue
		}
		if new(big.Int).Rem(D, big.NewInt(p)).Sign() == 0 {
			continue // bad reduction at p
		}
		n := Count(a, b, p)
		primes, counts = append(primes, p), append(counts, n)
		g = gcd(g, n)
	}
	return primes, counts, g
}

// endregion

func gcd(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}
