package leviproblem

import (
	"math"
	"math/cmplx"
)

// region winding

// Winding returns the winding number around 0 of the closed curve
// t ↦ h(exp(iθ), exp(it)), 0 ≤ t ≤ 2π. It adds the changes of the argument
// over n steps. Each change must be less than π.
func Winding(h func(z, w complex128) complex128, theta float64, n int) int {
	z := cmplx.Rect(1, theta)
	sum, old := 0.0, h(z, 1)
	for k := 1; k <= n; k++ {
		next := h(z, cmplx.Rect(1, 2*math.Pi*float64(k)/float64(n)))
		sum += cmplx.Phase(next / old)
		old = next
	}
	return int(math.Round(sum / (2 * math.Pi)))
}

// endregion
