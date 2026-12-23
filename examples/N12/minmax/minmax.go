// Package minmax computes upper and lower bounds for eigenvalues. It goes
// with Chapter 9 of volume N12, Spectral Theory.
//
// Ritz takes the matrix of a quadratic form in an orthonormal basis of a
// subspace and returns its eigenvalues, the Ritz values, which are upper
// bounds for the eigenvalues of the operator by the min-max principle, with
// the eigenvectors. Temple turns a unit vector, the matrix of the operator
// on it and a lower bound for the second eigenvalue into a lower bound for
// the first. Quartic applies both to -d^2/dx^2 + x^4 in the Hermite basis.
package minmax

import (
	"errors"
	"math"
	"sort"

	"github.com/tamnd/math3-handbook/examples/N12/perturbation"
)

// ErrSize reports a basis that is empty or too small.
var ErrSize = errors.New("minmax: size must be positive")

// ErrGap reports a trial vector whose energy is not below nu.
var ErrGap = errors.New("minmax: energy is not below nu")

// Ritz returns the eigenvalues of the symmetric matrix h in increasing
// order and, as the columns of vec, unit eigenvectors in the same order.
// It uses the cyclic Jacobi method and does not change h.
func Ritz(h [][]float64) (val []float64, vec [][]float64) {
	n := len(h)
	s := make([][]float64, n)
	v := make([][]float64, n)
	for i := range s {
		s[i] = append([]float64(nil), h[i]...)
		v[i] = make([]float64, n)
		v[i][i] = 1
	}
	norm := 0.0
	for i := 0; i < n; i++ {
		for j := 0; j < n; j++ {
			norm += s[i][j] * s[i][j]
		}
	}
	for sweep := 0; sweep < 100; sweep++ {
		off := 0.0
		for p := 0; p < n; p++ {
			for q := p + 1; q < n; q++ {
				off += s[p][q] * s[p][q]
			}
		}
		if off <= 1e-26*norm {
			break
		}
		for p := 0; p < n; p++ {
			for q := p + 1; q < n; q++ {
				if s[p][q] == 0 {
					continue
				}
				// region ritz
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
					vkp, vkq := v[k][p], v[k][q]
					v[k][p] = c*vkp - sn*vkq
					v[k][q] = sn*vkp + c*vkq
				}
				for k := 0; k < n; k++ {
					spk, sqk := s[p][k], s[q][k]
					s[p][k] = c*spk - sn*sqk
					s[q][k] = sn*spk + c*sqk
				}
				// endregion
			}
		}
	}
	order := make([]int, n)
	for i := range order {
		order[i] = i
	}
	sort.Slice(order, func(i, j int) bool { return s[order[i]][order[i]] < s[order[j]][order[j]] })
	val = make([]float64, n)
	vec = make([][]float64, n)
	for k := range vec {
		vec[k] = make([]float64, n)
	}
	for i, j := range order {
		val[i] = s[j][j]
		for k := 0; k < n; k++ {
			vec[k][i] = v[k][j]
		}
	}
	return val, vec
}

// Temple returns the lower bound of Temple's inequality and the energy e.
// The rows of a are the coefficients of A phi_j, for j < len(c), in an
// orthonormal family phi_0, phi_1, ... that contains these vectors, so a
// has at least len(c) rows and a[i][j] = <phi_i, A phi_j>. The unit vector
// is sum c_j phi_j, and nu is a lower bound for the rest of the spectrum.
func Temple(a [][]float64, c []float64, nu float64) (lower, e float64, err error) {
	if len(c) == 0 || len(a) < len(c) {
		return 0, 0, ErrSize
	}
	// region temple
	ax2 := 0.0
	for i := range a {
		w := 0.0
		for j := range c {
			w += a[i][j] * c[j]
		}
		ax2 += w * w
		if i < len(c) {
			e += c[i] * w
		}
	}
	if e >= nu {
		return 0, e, ErrGap
	}
	lower = e - (ax2-e*e)/(nu-e)
	// endregion
	return lower, e, nil
}

// Nu is the lower bound (3/4) 3^(4/3) for the second eigenvalue of
// -d^2/dx^2 + x^4, from x^4 >= 2a x^2 - a^2 with the best a.
var Nu = 0.75 * math.Pow(3, 4.0/3)

// Quartic returns the lowest Ritz value of -d^2/dx^2 + x^4 in the span of
// the first n Hermite functions and the Temple lower bound of its Ritz
// vector with Nu.
func Quartic(n int) (upper, lower float64, err error) {
	if n <= 0 {
		return 0, 0, ErrSize
	}
	m, err := perturbation.Matrix(n+4, 0, 1)
	if err != nil {
		return 0, 0, err
	}
	h := make([][]float64, n)
	for i := range h {
		h[i] = m[i][:n]
	}
	val, vec := Ritz(h)
	c := make([]float64, n)
	for i := range c {
		c[i] = vec[i][0]
	}
	a := make([][]float64, n+4)
	for i := range a {
		a[i] = m[i][:n]
	}
	lower, _, err = Temple(a, c, Nu)
	return val[0], lower, err
}
