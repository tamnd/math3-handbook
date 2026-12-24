// Package heattrace computes Dirichlet eigenvalues of the unit disk from the
// zeros of Bessel functions, heat traces from eigenvalues, and the fit of
// the area and the boundary length from a heat trace. It goes with
// Chapter 11 of volume N12, Spectral Theory.
//
// The Dirichlet eigenvalues of the unit disk are the squares j_{m,k}^2 of
// the positive zeros of J_m, simple for m = 0 and double for m >= 1. The
// zeros of J_0 are found by Newton's method from McMahon's asymptotic
// guesses. The zeros of J_m interlace with those of J_{m-1}, so each zero
// of J_m lies between two consecutive zeros of J_{m-1}; Newton's method
// runs in that interval and falls back to bisection when a step leaves it.
//
// For a planar domain the heat trace is
// Z(t) = A/(4 pi t) - L/(8 sqrt(pi t)) + c + o(1), with the area A and the
// boundary length L. Fit returns A, L and c by least squares.
package heattrace

import (
	"errors"
	"math"
	"sort"
)

// ErrInput reports an order, a bound, a time or a window that cannot be used.
var ErrInput = errors.New("heattrace: bad input")

// mcMahon returns McMahon's asymptotic guess for the k-th zero of J_m.
func mcMahon(m, k int) float64 {
	// region mcmahon
	beta := (float64(k) + float64(m)/2 - 0.25) * math.Pi
	mu := 4 * float64(m*m)
	b8 := 8 * beta
	return beta - (mu-1)/b8 - 4*(mu-1)*(7*mu-31)/(3*b8*b8*b8)
	// endregion
}

// besselDeriv returns J_m'(x) = J_{m-1}(x) - (m/x) J_m(x), with J_0' = -J_1.
func besselDeriv(m int, x float64) float64 {
	if m == 0 {
		return -math.J1(x)
	}
	return math.Jn(m-1, x) - float64(m)/x*math.Jn(m, x)
}

// zeroIn returns the zero of J_m in the open interval (a, b), where J_m has
// opposite signs at a and b, starting Newton's method at x0.
func zeroIn(m int, a, b, x0 float64) float64 {
	fa := math.Jn(m, a)
	x := x0
	if x <= a || x >= b {
		x = (a + b) / 2
	}
	for i := 0; i < 100; i++ {
		f := math.Jn(m, x)
		if f == 0 {
			return x
		}
		// keep the bracket
		if (f < 0) == (fa < 0) {
			a, fa = x, f
		} else {
			b = x
		}
		// region newton
		next := x - f/besselDeriv(m, x)
		if next <= a || next >= b {
			next = (a + b) / 2
		}
		// endregion
		if math.Abs(next-x) < 1e-15*x {
			return next
		}
		x = next
	}
	return x
}

// Zeros0 returns the positive zeros of J_0 below x.
func Zeros0(x float64) ([]float64, error) {
	if !(x > 0) || math.IsInf(x, 0) {
		return nil, ErrInput
	}
	var out []float64
	for k := 1; ; k++ {
		g := mcMahon(0, k)
		z := zeroIn(0, g-0.5, g+0.5, g)
		if z >= x {
			return out, nil
		}
		out = append(out, z)
	}
}

// NextZeros returns the zeros of J_m that lie between consecutive entries
// of prev, the increasing zeros of J_{m-1}.
func NextZeros(m int, prev []float64) ([]float64, error) {
	if m < 1 {
		return nil, ErrInput
	}
	out := make([]float64, 0, len(prev))
	for k := 0; k+1 < len(prev); k++ {
		out = append(out, zeroIn(m, prev[k], prev[k+1], mcMahon(m, k+1)))
	}
	return out, nil
}

// DiskEigenvalues returns the Dirichlet eigenvalues of the unit disk below
// lambda, in increasing order and with multiplicity.
func DiskEigenvalues(lambda float64) ([]float64, error) {
	if !(lambda > 0) || math.IsInf(lambda, 0) {
		return nil, ErrInput
	}
	x := math.Sqrt(lambda)
	// Each order loses one zero at the top of the list, which moves the top
	// down by at most one spacing, a little more than pi. Orders up to x
	// are needed, since j_{m,1} > m.
	z, err := Zeros0(x + 2*(x+4)*math.Pi)
	if err != nil {
		return nil, err
	}
	var out []float64
	for m := 0; len(z) > 0 && z[0] < x; m++ {
		if m > 0 {
			z, _ = NextZeros(m, z)
		}
		for _, j := range z {
			if j >= x {
				break
			}
			out = append(out, j*j)
			if m > 0 {
				out = append(out, j*j)
			}
		}
	}
	sort.Float64s(out)
	return out, nil
}

// Trace returns the heat trace sum_k exp(-t lambda_k) of the given eigenvalues.
func Trace(eig []float64, t float64) float64 {
	s := 0.0
	for _, l := range eig {
		s += math.Exp(-t * l)
	}
	return s
}

// SquareTrace returns the heat trace of the square of side pi from the
// eigenvalues j^2 + k^2 with 1 <= j, k <= K.
func SquareTrace(t float64, K int) float64 {
	s := 0.0
	for j := 1; j <= K; j++ {
		s += math.Exp(-t * float64(j*j))
	}
	return s * s
}

// SquareThreeTerms returns pi/(4t) - sqrt(pi/t)/2 + 1/4.
func SquareThreeTerms(t float64) float64 {
	return math.Pi/(4*t) - math.Sqrt(math.Pi/t)/2 + 0.25
}

// Fit returns the area A, the boundary length L and the constant c of the
// least squares fit Z(t) = A/(4 pi t) - L/(8 sqrt(pi t)) + c of the heat
// trace of eig at n equally spaced times in [t0, t1].
func Fit(eig []float64, t0, t1 float64, n int) (A, L, c float64, err error) {
	if !(t0 > 0) || !(t1 > t0) || n < 3 {
		return 0, 0, 0, ErrInput
	}
	var g [3][3]float64
	var r [3]float64
	for i := 0; i < n; i++ {
		t := t0 + (t1-t0)*float64(i)/float64(n-1)
		// region fit
		phi := [3]float64{1 / (4 * math.Pi * t), -1 / (8 * math.Sqrt(math.Pi*t)), 1}
		z := Trace(eig, t)
		for a := 0; a < 3; a++ {
			for b := 0; b < 3; b++ {
				g[a][b] += phi[a] * phi[b]
			}
			r[a] += phi[a] * z
		}
		// endregion
	}
	x, err := solve3(g, r)
	if err != nil {
		return 0, 0, 0, err
	}
	return x[0], x[1], x[2], nil
}

// solve3 solves g x = r by Gaussian elimination with partial pivoting.
func solve3(g [3][3]float64, r [3]float64) ([3]float64, error) {
	for c := 0; c < 3; c++ {
		p := c
		for i := c + 1; i < 3; i++ {
			if math.Abs(g[i][c]) > math.Abs(g[p][c]) {
				p = i
			}
		}
		if g[p][c] == 0 {
			return [3]float64{}, ErrInput
		}
		g[c], g[p] = g[p], g[c]
		r[c], r[p] = r[p], r[c]
		for i := c + 1; i < 3; i++ {
			f := g[i][c] / g[c][c]
			for j := c; j < 3; j++ {
				g[i][j] -= f * g[c][j]
			}
			r[i] -= f * r[c]
		}
	}
	var x [3]float64
	for i := 2; i >= 0; i-- {
		s := r[i]
		for j := i + 1; j < 3; j++ {
			s -= g[i][j] * x[j]
		}
		x[i] = s / g[i][i]
	}
	return x, nil
}
