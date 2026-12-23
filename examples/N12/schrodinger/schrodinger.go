// Package schrodinger computes the eigenvalues of the radial operators of
// hydrogen and the Hermite functions of the oscillator. It goes with
// Chapter 10 of volume N12, Spectral Theory.
//
// The radial operator -d^2/dr^2 + l(l+1)/r^2 - 1/r on (0, R) with the
// Dirichlet condition at both ends is replaced by the tridiagonal matrix of
// finite differences with step h, and its k-th eigenvalue is found by
// bisection with the Sturm count of package essential. The exact
// eigenvalues of the operator on (0, infinity) are -1/(4n^2) with
// n = k + l + 1.
//
// The Hermite functions phi_n(x) = (2^n n! sqrt(pi))^(-1/2) H_n(x) e^(-x^2/2)
// are computed by the three-term recurrence that comes from
// x = (a + a*)/sqrt(2).
package schrodinger

import (
	"errors"
	"math"

	"github.com/tamnd/math3-handbook/examples/N12/essential"
)

// ErrInput reports a step, an interval or an index that cannot be used.
var ErrInput = errors.New("schrodinger: bad input")

// RadialMatrix returns the finite difference matrix of
// -d^2/dr^2 + l(l+1)/r^2 - 1/r on (0, R) with the Dirichlet condition, at
// the points r_j = j h for j = 1, ..., N, where N = round(R/h) - 1.
func RadialMatrix(l int, h, R float64) (essential.Tridiagonal, error) {
	n := int(math.Round(R/h)) - 1
	if l < 0 || h <= 0 || R <= 0 || n < 1 {
		return essential.Tridiagonal{}, ErrInput
	}
	c := float64(l * (l + 1))
	d := make([]float64, n)
	// region radial
	for j := range d {
		r := float64(j+1) * h
		d[j] = 2/(h*h) + c/(r*r) - 1/r
	}
	// endregion
	return essential.Tridiagonal{Diag: d, Off: -1 / (h * h)}, nil
}

// RadialEigenvalues returns the lowest m eigenvalues of RadialMatrix(l, h, R)
// in increasing order.
func RadialEigenvalues(l int, h, R float64, m int) ([]float64, error) {
	t, err := RadialMatrix(l, h, R)
	if err != nil {
		return nil, err
	}
	if m < 1 || m > len(t.Diag) {
		return nil, ErrInput
	}
	out := make([]float64, m)
	for k := range out {
		out[k], err = essential.Eigenvalue(t, k)
		if err != nil {
			return nil, err
		}
	}
	return out, nil
}

// Hermite returns phi_0(x), ..., phi_n(x).
func Hermite(n int, x float64) ([]float64, error) {
	if n < 0 {
		return nil, ErrInput
	}
	p := make([]float64, n+1)
	p[0] = math.Pow(math.Pi, -0.25) * math.Exp(-x*x/2)
	// region hermite
	for k := 0; k < n; k++ {
		next := math.Sqrt2 * x * p[k]
		if k > 0 {
			next -= math.Sqrt(float64(k)) * p[k-1]
		}
		p[k+1] = next / math.Sqrt(float64(k+1))
	}
	// endregion
	return p, nil
}
