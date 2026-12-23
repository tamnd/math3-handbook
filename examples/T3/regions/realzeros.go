package regions

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/T3/characters"
)

// PartialSums returns S(n) = χ(1) + ... + χ(n) for 0 <= n < q, where χ = χ_D and q = |D|. It also returns the least and
// the largest of these sums.
func PartialSums(D int) (S []int, least, largest int) {
	q := max(D, -D)
	S = make([]int, q)
	for n := 1; n < q; n++ {
		S[n] = S[n-1] + characters.ChiD(D, n)
		least, largest = min(least, S[n]), max(largest, S[n])
	}
	return S, least, largest
}

// SlopeBound returns a bound for |L'(σ, χ)| that holds for all real σ >= sigma > 0. The list S has the partial sums over
// one period.
func SlopeBound(S []int, sigma float64) float64 {
	// region slope
	tail := func(x float64) float64 { // the integral of (1 + σ log u) u^{-σ-1} from x to ∞
		return math.Pow(x, -sigma) * (math.Log(x) + 2/sigma)
	}
	sum, largest := 0.0, 0.0
	for n := 1; n < len(S); n++ {
		size := math.Abs(float64(S[n]))
		sum += size * (tail(float64(n)) - tail(float64(n+1)))
		largest = math.Max(largest, size)
	}
	return sum + largest*tail(float64(len(S)))
	// endregion
}

// NoRealZero looks for a proof that L(σ, χ_D) > 0 for 1/2 <= σ <= 1. It returns the number of values of L that the proof
// uses: 0 if no partial sum of χ_D is negative. The result ok is false if a step would get shorter than 10^{-7}. The
// number least is the least value of L that it met.
func NoRealZero(D int) (values int, least float64, ok bool) {
	// region realzeros
	S, low, _ := PartialSums(D)
	if low >= 0 {
		return 0, math.Inf(1), true
	}
	chi := characters.Quadratic(D)
	least = math.Inf(1)
	for sigma := 0.5; sigma <= 1; values++ {
		v, bound := characters.LValue(complex(sigma, 0), chi, 3, 6)
		least = math.Min(least, real(v))
		step := (real(v) - bound - Round) / SlopeBound(S, sigma)
		if step < 1e-7 {
			return values, least, false
		}
		sigma += 0.99 * step
	}
	return values, least, true
	// endregion
}
