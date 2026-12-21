package sketch

import (
	"math"
	"sort"
)

// SymEig returns the eigenvalues of the symmetric matrix A in decreasing order and the matching unit eigenvectors,
// vecs[c] for vals[c]. It reduces A to tridiagonal form by Householder steps and then runs the implicit QL method,
// the routines tred2 and tql2 of the EISPACK library in the form of the JAMA package. A is not changed.
func SymEig(A [][]float64) (vals []float64, vecs [][]float64) {
	n := len(A)
	V := make([][]float64, n)
	for i := range V {
		V[i] = append([]float64(nil), A[i]...)
	}
	d, e := make([]float64, n), make([]float64, n)
	W := tred2(V, d, e)
	tql2(W, d, e)
	idx := make([]int, n)
	for i := range idx {
		idx[i] = i
	}
	sort.SliceStable(idx, func(a, b int) bool { return d[idx[a]] > d[idx[b]] })
	vals = make([]float64, n)
	vecs = make([][]float64, n)
	for c, i := range idx {
		vals[c], vecs[c] = d[i], W[i]
	}
	return vals, vecs
}

// tred2 reduces the symmetric matrix V to tridiagonal form with the diagonal d and the subdiagonal e. It works on the
// upper triangle of V, row by row, and returns the transposed orthogonal transformation W, whose row j is column j
// of the transformation.
func tred2(V [][]float64, d, e []float64) [][]float64 {
	n := len(V)
	for j := 0; j < n; j++ {
		d[j] = V[n-1][j]
	}
	for i := n - 1; i > 0; i-- {
		scale, h := 0.0, 0.0
		for k := 0; k < i; k++ {
			scale += math.Abs(d[k])
		}
		if scale == 0 {
			e[i] = d[i-1]
			for j := 0; j < i; j++ {
				d[j] = V[j][i-1]
				V[j][i] = 0
			}
		} else {
			for k := 0; k < i; k++ {
				d[k] /= scale
				h += d[k] * d[k]
			}
			f := d[i-1]
			g := math.Sqrt(h)
			if f > 0 {
				g = -g
			}
			e[i] = scale * g
			h -= f * g
			d[i-1] = f - g
			for j := 0; j < i; j++ {
				e[j] = 0
			}
			for j := 0; j < i; j++ {
				f = d[j]
				V[j][i] = f
				row := V[j]
				g = e[j] + row[j]*f
				for k := j + 1; k <= i-1; k++ {
					g += row[k] * d[k]
					e[k] += row[k] * f
				}
				e[j] = g
			}
			f = 0
			for j := 0; j < i; j++ {
				e[j] /= h
				f += e[j] * d[j]
			}
			hh := f / (h + h)
			for j := 0; j < i; j++ {
				e[j] -= hh * d[j]
			}
			for j := 0; j < i; j++ {
				f, g = d[j], e[j]
				row := V[j]
				for k := j; k <= i-1; k++ {
					row[k] -= f*e[k] + g*d[k]
				}
				d[j] = row[i-1]
			}
		}
		d[i] = h
	}
	W := make([][]float64, n)
	for i := range W {
		W[i] = make([]float64, n)
	}
	for i := 0; i < n-1; i++ {
		W[i][i] = 1
		if h := d[i+1]; h != 0 {
			u := make([]float64, i+1)
			for k := range u {
				u[k] = V[k][i+1]
			}
			for j := 0; j <= i; j++ {
				w := W[j][:i+1]
				g := 0.0
				for k, x := range u {
					g += x * w[k]
				}
				g /= h
				for k, x := range u {
					w[k] -= g * x
				}
			}
		}
	}
	W[n-1][n-1] = 1
	for j := range n {
		d[j] = V[j][j]
	}
	e[0] = 0
	return W
}

// tql2 diagonalizes the tridiagonal matrix with diagonal d and subdiagonal e by the implicit QL method. W holds the
// transposed transformation of tred2, so that the rotations act on its rows, and its row i ends as the eigenvector
// of d[i].
func tql2(W [][]float64, d, e []float64) {
	n := len(W)
	for i := 1; i < n; i++ {
		e[i-1] = e[i]
	}
	e[n-1] = 0
	f, tst1 := 0.0, 0.0
	eps := 0x1p-52
	for l := 0; l < n; l++ {
		tst1 = math.Max(tst1, math.Abs(d[l])+math.Abs(e[l]))
		m := l
		for m < n-1 && math.Abs(e[m]) > eps*tst1 {
			m++
		}
		if m > l {
			for {
				g := d[l]
				p := (d[l+1] - g) / (2 * e[l])
				r := math.Hypot(p, 1)
				if p < 0 {
					r = -r
				}
				d[l] = e[l] / (p + r)
				d[l+1] = e[l] * (p + r)
				dl1 := d[l+1]
				h := g - d[l]
				for i := l + 2; i < n; i++ {
					d[i] -= h
				}
				f += h
				p = d[m]
				c, c2, c3 := 1.0, 1.0, 1.0
				el1 := e[l+1]
				s, s2 := 0.0, 0.0
				for i := m - 1; i >= l; i-- {
					c3, c2, s2 = c2, c, s
					g = c * e[i]
					h = c * p
					r = math.Hypot(p, e[i])
					e[i+1] = s * r
					s, c = e[i]/r, p/r
					p = c*d[i] - s*g
					d[i+1] = h + s*(c*g+s*d[i])
					a, b := W[i], W[i+1]
					for k := range a {
						h = b[k]
						b[k] = s*a[k] + c*h
						a[k] = c*a[k] - s*h
					}
				}
				p = -s * s2 * c3 * el1 * e[l] / dl1
				e[l] = s * p
				d[l] = c * p
				if !(math.Abs(e[l]) > eps*tst1) {
					break
				}
			}
		}
		d[l] += f
		e[l] = 0
	}
}
