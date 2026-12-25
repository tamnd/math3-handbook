package sparse

import (
	"math"
	"math/cmplx"
)

// Bars returns the p rows and the p columns of a p by p picture, as unit
// vectors with p*p entries.
func Bars(p int) [][]complex128 {
	d := make([][]complex128, 2*p)
	for b := range d {
		d[b] = make([]complex128, p*p)
		for i := range p {
			at := b*p + i // row b
			if b >= p {
				at = i*p + b - p // column b-p
			}
			d[b][at] = complex(1/math.Sqrt(float64(p)), 0)
		}
	}
	return d
}

// Misfit returns the norm of Y - DX, over all entries.
func Misfit(d, x, y [][]complex128) float64 {
	s := 0.0
	for i := range y {
		r := append([]complex128(nil), y[i]...)
		sub(r, 1, Apply(d, x[i]))
		s += real(Dot(r, r))
	}
	return math.Sqrt(s)
}

// Learn alternates between sparse coding of the data y with k columns of d and
// a least squares step for d. It changes d, and returns the codes and the
// misfit after each round.
func Learn(d, y [][]complex128, k, rounds int) (x [][]complex128, errs []float64) {
	// region learn
	x = make([][]complex128, len(y))
	for i := range x {
		x[i] = make([]complex128, len(d))
	}
	for range rounds {
		for i := range y { // sparse coding: a new code must be better than the old
			if z := Pursuit(d, y[i], k, 1e-9); Misfit(d, [][]complex128{z}, y[i:i+1]) < Misfit(d, x[i:i+1], y[i:i+1]) {
				x[i] = z
			}
		}
		for j, col := range leastSquares(x, y, d) { // the columns for fixed codes
			n := complex(Norm(col), 0) // unit columns, with the same product DX
			for i := range x {
				x[i][j] *= n
			}
			if real(n) > 1e-9 {
				for l := range col {
					d[j][l] = col[l] / n
				}
			}
		}
		errs = append(errs, Misfit(d, x, y))
	}
	return x, errs
	// endregion
}

// leastSquares returns the columns of the matrix D that minimises the norm of
// Y - DX. A column that no code uses, or that depends on earlier ones, stays
// as it is in old.
func leastSquares(x, y, old [][]complex128) [][]complex128 {
	n, m := len(old), len(y[0])
	// The columns of D are the unknowns of the normal equations D XX* = YX*.
	g := make([][]complex128, n) // row j: the entries of (XX*)^T, then column j of YX*
	for j := range g {
		g[j] = make([]complex128, n+m)
		for i := range y {
			cj := cmplx.Conj(x[i][j])
			if cj == 0 {
				continue
			}
			for l := range n {
				g[j][l] += x[i][l] * cj
			}
			for l := range m {
				g[j][n+l] += y[i][l] * cj
			}
		}
	}
	fixed := make([]bool, n)
	for j := range n { // elimination on a positive semidefinite matrix
		p := g[j][j]
		if real(p) < 1e-9 {
			fixed[j] = true
			continue
		}
		for l := range g[j] {
			g[j][l] /= p
		}
		for i := range g {
			if i != j && g[i][j] != 0 {
				sub(g[i], g[i][j], g[j])
			}
		}
	}
	d := make([][]complex128, n)
	for j := range d {
		d[j] = append([]complex128(nil), g[j][n:]...)
		if fixed[j] {
			d[j] = append([]complex128(nil), old[j]...)
		}
	}
	for j := range d { // the fixed columns move to the right side
		for l := range d {
			if fixed[l] && !fixed[j] {
				sub(d[j], g[j][l], old[l])
			}
		}
	}
	return d
}
