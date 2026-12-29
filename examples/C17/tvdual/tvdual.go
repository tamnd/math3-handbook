// Package tvdual has the programs of Chapter 4 of C17: the denoising of a finite signal b by the least value of
// ½‖u - b‖² + λ Σ |u[i+1] - u[i]|, computed from its dual problem. The dual variable p has one entry for each
// difference, with |p[i]| ≤ λ, and u = b - Dᵀp. A projected step of ascent on the dual keeps p in the box, and the gap
// between the primal value of u and the dual value of p is a certificate: it bounds the error of the primal value, and
// the program stops when it is small.
package tvdual

import (
	"errors"
	"math"
)

// ErrInput reports a signal with fewer than two entries, a negative weight or a negative tolerance.
var ErrInput = errors.New("tvdual: need at least two entries, lambda >= 0 and tol >= 0")

// ErrSteps reports that the gap did not reach the tolerance within the allowed number of steps.
var ErrSteps = errors.New("tvdual: the gap did not reach the tolerance")

// Diff returns Du, the vector of the differences u[i+1] - u[i].
func Diff(u []float64) []float64 {
	d := make([]float64, len(u)-1)
	for i := range d {
		d[i] = u[i+1] - u[i]
	}
	return d
}

// DiffT returns Dᵀp for p with one entry fewer than the signal: (Dᵀp)[j] = p[j-1] - p[j], with p[-1] = p[n-1] = 0.
func DiffT(p []float64) []float64 {
	n := len(p) + 1
	w := make([]float64, n)
	for j := 0; j < n; j++ {
		if j > 0 {
			w[j] += p[j-1]
		}
		if j < n-1 {
			w[j] -= p[j]
		}
	}
	return w
}

// Primal returns ½‖u - b‖² + λ ‖Du‖₁.
func Primal(b, u []float64, lambda float64) float64 {
	s := 0.0
	for i := range b {
		s += (u[i] - b[i]) * (u[i] - b[i]) / 2
	}
	for _, d := range Diff(u) {
		s += lambda * math.Abs(d)
	}
	return s
}

// Dual returns ½‖b‖² - ½‖b - Dᵀp‖², the dual value of p. It is a lower bound for Primal(b, u, λ) for every u when
// |p[i]| ≤ λ for all i.
func Dual(b, p []float64) float64 {
	w := DiffT(p)
	s := 0.0
	for i := range b {
		r := b[i] - w[i]
		s += (b[i]*b[i] - r*r) / 2
	}
	return s
}

// FromDual returns u = b - Dᵀp, the signal that the dual point p gives.
func FromDual(b, p []float64) []float64 {
	w := DiffT(p)
	u := make([]float64, len(b))
	for i := range b {
		u[i] = b[i] - w[i]
	}
	return u
}

// Path returns the dual path S[j] = b[0] + ... + b[j-1] + p[j-1] for j = 0, ..., n, with p[-1] = p[n-1] = 0. Its
// slopes S[j+1] - S[j] are the entries of FromDual(b, p), and |p| ≤ λ keeps it between the walls B[j] - λ and B[j] + λ
// around the sums B of the data.
func Path(b, p []float64) []float64 {
	n := len(b)
	s := make([]float64, n+1)
	for j := 1; j <= n; j++ {
		s[j] = s[j-1] + b[j-1]
	}
	for j := 1; j < n; j++ {
		s[j] += p[j-1]
	}
	return s
}

// Result is the output of Denoise: the signal U, the dual point P, the gap Primal(U) - Dual(P) and the number of
// steps.
type Result struct {
	U, P  []float64
	Gap   float64
	Steps int
}

// Denoise minimizes ½‖u - b‖² + λ ‖Du‖₁ by projected steps of ascent on the dual problem, the largest value of
// ½‖b‖² - ½‖b - Dᵀp‖² over the box |p[i]| ≤ λ. The gradient of the dual value is D(b - Dᵀp) = Du, and ‖DDᵀ‖ ≤ 4, so the
// step 1/4 never increases the distance to the dual solutions. It stops when the gap is at most tol, and returns ErrSteps
// with the last iterate after maxSteps steps.
func Denoise(b []float64, lambda, tol float64, maxSteps int) (Result, error) {
	if len(b) < 2 || lambda < 0 || tol < 0 {
		return Result{}, ErrInput
	}
	p := make([]float64, len(b)-1)
	for k := 0; ; k++ {
		u := FromDual(b, p)
		gap := Primal(b, u, lambda) - Dual(b, p)
		if gap <= tol || k == maxSteps {
			r := Result{U: u, P: p, Gap: gap, Steps: k}
			if gap > tol {
				return r, ErrSteps
			}
			return r, nil
		}
		// region step
		du := Diff(u) // the gradient of the dual value at p
		for i := range p {
			p[i] = math.Max(-lambda, math.Min(lambda, p[i]+du[i]/4))
		}
		// endregion
	}
}
