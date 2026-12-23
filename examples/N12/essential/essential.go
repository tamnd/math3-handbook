// Package essential computes the eigenvalues of Schrodinger operators in a
// box and the bands of periodic Jacobi operators. It goes with Chapter 8 of
// volume N12, Spectral Theory.
//
// The box eigenvalues are those of -d^2/dx^2 + V on (-L, L) with the
// Dirichlet condition, replaced by the tridiagonal matrix of finite
// differences with step h. The k-th eigenvalue is found by bisection with
// the Sturm count: the number of eigenvalues below x is the number of
// negative pivots of the LDL^T factorization of the matrix minus x.
//
// The bands are those of (Hu)(n) = u(n+1) + u(n-1) + v(n)u(n) with v of
// period p. The discriminant Delta(E) is the trace of the product of the p
// transfer matrices, and the spectrum is the set where |Delta(E)| <= 2. The
// same search gives the bands of the Kronig-Penney model in the variable k.
package essential

import (
	"errors"
	"math"
)

// ErrInput reports a step, a box or a period that cannot be used.
var ErrInput = errors.New("essential: bad input")

// Tridiagonal is a symmetric tridiagonal matrix with the diagonal Diag and
// the same entry Off at every place next to the diagonal.
type Tridiagonal struct {
	Diag []float64
	Off  float64
}

// BoxMatrix returns the finite difference matrix of -d^2/dx^2 + V on
// (-L, L) with the Dirichlet condition, at the points x_j = -L + j h for
// j = 1, ..., N, where N = round(2L/h) - 1.
func BoxMatrix(v func(float64) float64, L, h float64) (Tridiagonal, error) {
	n := int(math.Round(2*L/h)) - 1
	if L <= 0 || h <= 0 || n < 1 {
		return Tridiagonal{}, ErrInput
	}
	d := make([]float64, n)
	for j := range d {
		d[j] = 2/(h*h) + v(-L+float64(j+1)*h)
	}
	return Tridiagonal{Diag: d, Off: -1 / (h * h)}, nil
}

// SturmCount returns the number of eigenvalues of t that are smaller than x.
func SturmCount(t Tridiagonal, x float64) int {
	count := 0
	b2 := t.Off * t.Off
	// region sturm
	d := 1.0
	for j, a := range t.Diag {
		if j == 0 {
			d = a - x
		} else {
			d = a - x - b2/d
		}
		if d == 0 {
			d = -1e-300
		}
		if d < 0 {
			count++
		}
	}
	// endregion
	return count
}

// Eigenvalue returns the eigenvalue number k of t, counted from 0 in
// increasing order, by bisection with SturmCount.
func Eigenvalue(t Tridiagonal, k int) (float64, error) {
	if k < 0 || k >= len(t.Diag) {
		return 0, ErrInput
	}
	lo, hi := math.Inf(1), math.Inf(-1)
	for _, a := range t.Diag {
		lo = math.Min(lo, a-2*math.Abs(t.Off))
		hi = math.Max(hi, a+2*math.Abs(t.Off))
	}
	for i := 0; i < 200 && hi-lo > 1e-13*math.Max(1, math.Abs(lo)); i++ {
		mid := 0.5 * (lo + hi)
		if SturmCount(t, mid) > k {
			hi = mid
		} else {
			lo = mid
		}
	}
	return 0.5 * (lo + hi), nil
}

// BoxEigenvalues returns the lowest m eigenvalues of the finite difference
// matrix of -d^2/dx^2 + V on (-L, L) with the step h.
func BoxEigenvalues(v func(float64) float64, L, h float64, m int) ([]float64, error) {
	t, err := BoxMatrix(v, L, h)
	if err != nil {
		return nil, err
	}
	if m > len(t.Diag) {
		return nil, ErrInput
	}
	out := make([]float64, m)
	for k := range out {
		out[k], _ = Eigenvalue(t, k)
	}
	return out, nil
}

// Discriminant returns the trace of M_{p-1} ... M_0, where
// M_n = [[E - v(n), -1], [1, 0]] is the transfer matrix at n.
func Discriminant(v []float64, e float64) float64 {
	// region discriminant
	a, b, c, d := 1.0, 0.0, 0.0, 1.0
	for _, vn := range v {
		a, b, c, d = (e-vn)*a-c, (e-vn)*b-d, a, b
	}
	// endregion
	return a + d
}

// Bands returns the intervals of E on which |Delta(E)| <= 2 for the period
// v, in increasing order. Bands that touch come out as one interval.
func Bands(v []float64, grid int) ([][2]float64, error) {
	if len(v) == 0 {
		return nil, ErrInput
	}
	lo, hi := math.Inf(1), math.Inf(-1)
	for _, x := range v {
		lo, hi = math.Min(lo, x), math.Max(hi, x)
	}
	delta := func(e float64) float64 { return Discriminant(v, e) }
	return BandSet(delta, lo-3, hi+3, grid)
}

// KronigPenney returns the discriminant 2 cos k + (alpha/k) sin k of the
// Kronig-Penney model as a function of k = sqrt(E) > 0.
func KronigPenney(alpha float64) func(float64) float64 {
	return func(k float64) float64 { return 2*math.Cos(k) + alpha/k*math.Sin(k) }
}

// BandSet returns the intervals of t in [lo, hi] on which |delta(t)| <= 2,
// in increasing order. It samples delta at grid+1 equally spaced points and
// finds each end by bisection, so a band or gap shorter than the grid step
// can be missed.
func BandSet(delta func(float64) float64, lo, hi float64, grid int) ([][2]float64, error) {
	if !(lo < hi) || grid < 2 {
		return nil, ErrInput
	}
	g := func(t float64) float64 { return math.Abs(delta(t)) - 2 }
	edge := func(out, in float64) float64 { // g(out) > 0 >= g(in)
		for i := 0; i < 200 && math.Abs(out-in) > 1e-15*math.Max(1, math.Abs(in)); i++ {
			mid := 0.5 * (out + in)
			if g(mid) > 0 {
				out = mid
			} else {
				in = mid
			}
		}
		return 0.5 * (out + in)
	}
	// region bands
	var bands [][2]float64
	step := (hi - lo) / float64(grid)
	start, inside := lo, g(lo) <= 0
	prev := lo
	for i := 1; i <= grid; i++ {
		t := lo + float64(i)*step
		switch {
		case !inside && g(t) <= 0:
			start, inside = edge(prev, t), true
		case inside && g(t) > 0:
			bands = append(bands, [2]float64{start, edge(t, prev)})
			inside = false
		}
		prev = t
	}
	if inside {
		bands = append(bands, [2]float64{start, hi})
	}
	// endregion
	return bands, nil
}
