// Package perturbation computes eigenvalues of the anharmonic oscillator
// H = -d^2/dx^2 + c2 x^2 + c4 x^4 and the coefficients of its
// Rayleigh-Schrodinger series. It goes with Chapter 7 of volume N12,
// Spectral Theory.
//
// The basis is g_0, g_1, ..., the Hermite functions with
// (-d^2/dx^2 + x^2) g_n = (2n+1) g_n. In this basis x = (a + a*)/sqrt 2 with
// a g_n = sqrt(n) g_{n-1}, so x is a tridiagonal matrix. The package squares
// a larger x matrix to get the exact entries of x^2 and x^4, writes
// -d^2/dx^2 as diag(2n+1) - x^2, and finds the eigenvalues of the truncated
// matrix by the cyclic Jacobi method. The Bender-Wu recursion gives the
// series coefficients of the ground state of -d^2/dx^2 + x^2 + beta x^4 as
// exact rationals.
package perturbation

import (
	"errors"
	"math"
	"math/big"
	"sort"
)

// ErrSize reports a basis or an order that is not positive.
var ErrSize = errors.New("perturbation: size must be positive")

// XMatrix returns the m by m matrix of x in the Hermite basis. Its only
// nonzero entries are x[n-1][n] = x[n][n-1] = sqrt(n/2).
func XMatrix(m int) [][]float64 {
	x := make([][]float64, m)
	for i := range x {
		x[i] = make([]float64, m)
	}
	for n := 1; n < m; n++ {
		x[n-1][n] = math.Sqrt(float64(n) / 2)
		x[n][n-1] = x[n-1][n]
	}
	return x
}

func mul(a, b [][]float64) [][]float64 {
	m := len(a)
	c := make([][]float64, m)
	for i := range c {
		c[i] = make([]float64, m)
		for k := 0; k < m; k++ {
			if a[i][k] == 0 {
				continue
			}
			for j := 0; j < m; j++ {
				c[i][j] += a[i][k] * b[k][j]
			}
		}
	}
	return c
}

// Matrix returns the n by n matrix of -d^2/dx^2 + c2 x^2 + c4 x^4 in the
// first n Hermite functions. The x matrix has size n+4, so the n by n
// blocks of its square and fourth power are the exact entries of x^2 and
// x^4.
func Matrix(n int, c2, c4 float64) ([][]float64, error) {
	if n <= 0 {
		return nil, ErrSize
	}
	// region hermite-matrix
	x := XMatrix(n + 4)
	x2 := mul(x, x)
	x4 := mul(x2, x2)
	h := make([][]float64, n)
	for i := range h {
		h[i] = make([]float64, n)
		for j := range h[i] {
			h[i][j] = (c2-1)*x2[i][j] + c4*x4[i][j]
		}
		h[i][i] += float64(2*i + 1)
	}
	// endregion
	return h, nil
}

// Eigenvalues returns the eigenvalues of the symmetric matrix a in
// increasing order. It uses the cyclic Jacobi method and does not change a.
func Eigenvalues(a [][]float64) []float64 {
	n := len(a)
	s := make([][]float64, n)
	for i := range s {
		s[i] = append([]float64(nil), a[i]...)
	}
	for sweep := 0; sweep < 100; sweep++ {
		off := 0.0
		for p := 0; p < n; p++ {
			for q := p + 1; q < n; q++ {
				off += s[p][q] * s[p][q]
			}
		}
		if off < 1e-26 {
			break
		}
		for p := 0; p < n; p++ {
			for q := p + 1; q < n; q++ {
				if s[p][q] == 0 {
					continue
				}
				theta := (s[q][q] - s[p][p]) / (2 * s[p][q])
				t := 1 / (math.Abs(theta) + math.Sqrt(theta*theta+1))
				if theta < 0 {
					t = -t
				}
				c := 1 / math.Sqrt(t*t+1)
				sn := t * c
				for k := 0; k < n; k++ {
					skp, skq := s[k][p], s[k][q]
					s[k][p] = c*skp - sn*skq
					s[k][q] = sn*skp + c*skq
				}
				for k := 0; k < n; k++ {
					spk, sqk := s[p][k], s[q][k]
					s[p][k] = c*spk - sn*sqk
					s[q][k] = sn*spk + c*sqk
				}
			}
		}
	}
	ev := make([]float64, n)
	for i := range ev {
		ev[i] = s[i][i]
	}
	sort.Float64s(ev)
	return ev
}

// GroundState returns the lowest eigenvalue of the n by n matrix of
// -d^2/dx^2 + c2 x^2 + c4 x^4.
func GroundState(n int, c2, c4 float64) (float64, error) {
	h, err := Matrix(n, c2, c4)
	if err != nil {
		return 0, err
	}
	return Eigenvalues(h)[0], nil
}

// BenderWu returns E_0, ..., E_K, the coefficients of the series
// E(beta) = sum E_k beta^k for the ground state of
// -d^2/dx^2 + x^2 + beta x^4. It writes the eigenfunction as
// e^{-x^2/2} (P_0 + beta P_1 + ...) with P_0 = 1 and P_k an even polynomial
// with no constant term, and solves
// L P_k = sum_{j=1}^{k} E_j P_{k-j} - x^4 P_{k-1}, where
// L = -d^2/dx^2 + 2x d/dx and L x^{2m} = 4m x^{2m} - 2m(2m-1) x^{2m-2}.
func BenderWu(k int) ([]*big.Rat, error) {
	if k <= 0 {
		return nil, ErrSize
	}
	// p[j][m] is the coefficient of x^{2m} in P_j.
	p := [][]*big.Rat{{big.NewRat(1, 1)}}
	e := []*big.Rat{big.NewRat(1, 1)}
	for order := 1; order <= k; order++ {
		top := 2 * order
		rhs := make([]*big.Rat, top+1)
		for m := range rhs {
			rhs[m] = new(big.Rat)
		}
		// region bender-wu
		for m, c := range p[order-1] {
			rhs[m+2].Sub(rhs[m+2], c)
		}
		// E_order times P_0 is the unknown part; the other terms are known.
		for j := 1; j < order; j++ {
			for m, c := range p[order-j] {
				rhs[m].Add(rhs[m], new(big.Rat).Mul(e[j], c))
			}
		}
		c := make([]*big.Rat, top+2)
		for m := range c {
			c[m] = new(big.Rat)
		}
		for m := top; m >= 1; m-- {
			v := new(big.Rat).Mul(big.NewRat(int64((2*m+2)*(2*m+1)), 1), c[m+1])
			v.Add(v, rhs[m])
			c[m].Quo(v, big.NewRat(int64(4*m), 1))
		}
		// The constant term: -2 c_1 = rhs_0 + E_order.
		eo := new(big.Rat).Mul(big.NewRat(-2, 1), c[1])
		eo.Sub(eo, rhs[0])
		e = append(e, eo)
		p = append(p, c[:top+1])
		// endregion
	}
	return e, nil
}

// Partial returns the partial sum E_0 + E_1 beta + ... + E_k beta^k.
func Partial(e []*big.Rat, k int, beta float64) float64 {
	s, b := 0.0, 1.0
	for j := 0; j <= k && j < len(e); j++ {
		f, _ := e[j].Float64()
		s += f * b
		b *= beta
	}
	return s
}
