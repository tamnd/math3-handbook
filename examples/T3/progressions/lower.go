package progressions

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/T3/characters"
)

// Convolution returns r(n), the sum of χ(d) over the divisors d of n, for the numbers from 0 to n (with r(0) = 0) and a real
// character χ.
func Convolution(n int, c *characters.Character) []int {
	// region convolution
	r := make([]int, n+1)
	for d := 1; d <= n; d++ {
		v := int(math.Round(real(c.At(d))))
		for m := d; m <= n && v != 0; m += d {
			r[m] += v
		}
	}
	return r
	// endregion
}

// SmoothSum returns the sum of r(n) e^{-n/x} over n >= 1, up to terms with n > 60x.
func SmoothSum(x float64, c *characters.Character) float64 {
	sum := 0.0
	for n, r := range Convolution(int(60*x)+1, c) {
		sum += float64(r) * math.Exp(-float64(n)/x)
	}
	return sum
}

// LowerBound returns the bound 1/(16 e² √q log q) of thm:anpr-lower-bound.
func LowerBound(q int) float64 {
	return 1 / (16 * math.E * math.E * math.Sqrt(float64(q)) * math.Log(float64(q)))
}
