// Package index counts the null vectors of Toeplitz operators and compares the
// numbers with winding numbers and traces. It has the programs of N24,
// Chapter 11.
//
// The symbol a is a function on the unit circle with the Fourier coefficients
// a_k. The Toeplitz operator T(a) has the entry a_(j-k) in row j and column k,
// with j, k >= 0. Its index is the dimension of the null space minus the
// codimension of the range.
package index

import (
	"math"
	"math/cmplx"

	"github.com/tamnd/math3-handbook/examples/N24/rhp"
	"github.com/tamnd/math3-handbook/examples/N24/toeplitz"
)

// Winding returns the winding number of the closed curve a(e^(it)) around 0. It
// adds the angles between neighbors in a list of points. The curve must not
// meet 0, and the angle between neighbors must be less than a half turn.
func Winding(a toeplitz.Symbol, points int) int {
	return rhp.Winding(func(t float64) complex128 { return a(cmplx.Rect(1, t)) }, points)
}

// Toeplitz returns the index of T(a) on the Hardy space, by the theorem of
// Gohberg and Krein.
func Toeplitz(a toeplitz.Symbol, points int) int { return -Winding(a, points) }

// Singular returns the index of aI + bS on the unit circle, by the theorem of
// Noether.
func Singular(a, b toeplitz.Symbol, points int) int {
	return Winding(func(z complex128) complex128 { return (a(z) - b(z)) / (a(z) + b(z)) }, points)
}

// FromLine turns a symbol on the real line into a symbol on the circle. The
// point z of the circle belongs to w = i(1 + z)/(1 - z). The value at z = 1 is
// the common limit of sigma at both ends of the line.
func FromLine(sigma func(w float64) complex128, limit complex128) toeplitz.Symbol {
	return func(z complex128) complex128 {
		if cmplx.Abs(1-z) < 1e-12 {
			return limit
		}
		return sigma(real(1i * (1 + z) / (1 - z)))
	}
}

// Band is a Laurent polynomial. The key k has the coefficient of z^k.
type Band map[int]complex128

// At returns the value of the polynomial.
func (a Band) At(z complex128) complex128 {
	var sum complex128
	for k, c := range a {
		sum += c * cmplx.Pow(z, complex(float64(k), 0))
	}
	return sum
}

// Minus returns the polynomial minus a constant.
func (a Band) Minus(lambda complex128) Band {
	b := Band{0: 0}
	for k, c := range a {
		b[k] = c
	}
	b[0] -= lambda
	return b
}

// Adjoint returns the symbol of the adjoint operator of T(a).
func (a Band) Adjoint() Band {
	b := Band{}
	for k, c := range a {
		b[-k] = cmplx.Conj(c)
	}
	return b
}

// Block is a Laurent polynomial whose coefficients are square matrices.
type Block map[int][][]complex128

// Adjoint returns the symbol of the adjoint operator.
func (a Block) Adjoint() Block {
	b := Block{}
	for k, m := range a {
		h := make([][]complex128, len(m))
		for i := range h {
			h[i] = make([]complex128, len(m))
			for j := range h {
				h[i][j] = cmplx.Conj(m[j][i])
			}
		}
		b[-k] = h
	}
	return b
}

// Nullity returns the number of null vectors of T(a) that the first n columns
// of its matrix show.
func Nullity(a Band, n int, tol float64) int {
	b := Block{}
	for k, c := range a {
		b[k] = [][]complex128{{c}}
	}
	return BlockNullity(b, n, tol)
}

// BlockNullity is Nullity for a symbol whose values are matrices. The first n
// block columns have only zeros below row n + d, where d is the highest power
// of the symbol. So the matrix m with n + d block rows has all their entries.
// The number of singular values of m below tol is the number of negative pivots
// of m*m - tol^2.
func BlockNullity(a Block, n int, tol float64) int {
	m := columns(a, n)
	g := gram(m)
	// region pivots
	count := 0
	for c := range g {
		g[c][c] -= complex(tol*tol, 0)
	}
	for c := range g {
		if real(g[c][c]) < 0 {
			count++
		}
		for i := c + 1; i < len(g); i++ {
			f := g[i][c] / g[c][c]
			for j := c; j < len(g); j++ {
				g[i][j] -= f * g[c][j]
			}
		}
	}
	return count
	// endregion
}

// columns returns the first n block columns of the block Toeplitz matrix, with
// all rows that are not 0.
func columns(a Block, n int) [][]complex128 {
	size, high := 0, 0
	for k, m := range a {
		size, high = len(m), max(high, k)
	}
	out := make([][]complex128, (n+high)*size)
	for r := range out {
		out[r] = make([]complex128, n*size)
		for c := range out[r] {
			if m, ok := a[r/size-c/size]; ok {
				out[r][c] = m[r%size][c%size]
			}
		}
	}
	return out
}

func gram(m [][]complex128) [][]complex128 {
	g := make([][]complex128, len(m[0]))
	for i := range g {
		g[i] = make([]complex128, len(m[0]))
		for j := range g[i] {
			for _, row := range m {
				g[i][j] += cmplx.Conj(row[i]) * row[j]
			}
		}
	}
	return g
}

// Traces returns the traces of I - T(1/a)T(a) and of I - T(a)T(1/a), from the
// first Fourier coefficients of a and 1/a. The index is the first one minus the
// second one.
func Traces(a toeplitz.Symbol, points, terms int) (left, right complex128) {
	// region traces
	ak := toeplitz.Coefficients(a, points)
	ck := toeplitz.Coefficients(func(z complex128) complex128 { return 1 / a(z) }, points)
	for k := 1; k <= terms; k++ {
		left += complex(float64(k), 0) * ck(k) * ak(-k)
		right += complex(float64(k), 0) * ak(k) * ck(-k)
	}
	return left, right
	// endregion
}

// InverseNorm returns the norm of the inverse of the finite Toeplitz matrix of
// size n. It uses the power method for the inverse times its adjoint.
func InverseNorm(a Band, n int) float64 {
	coef := func(k int) complex128 { return a[k] }
	m := toeplitz.Matrix(coef, n)
	inv := invert(m)
	v := make([]complex128, n)
	for i := range v {
		v[i] = complex(1, float64(i%3))
	}
	norm := 0.0
	for step := 0; step < 400; step++ {
		w := make([]complex128, n)
		for i := range w {
			for j := range v {
				w[i] += inv[i][j] * v[j]
			}
		}
		u := make([]complex128, n)
		for i := range w {
			for j := range u {
				u[j] += cmplx.Conj(inv[i][j]) * w[i]
			}
		}
		s := 0.0
		for _, x := range u {
			s += real(x)*real(x) + imag(x)*imag(x)
		}
		s = math.Sqrt(s)
		for i := range u {
			v[i] = u[i] / complex(s, 0)
		}
		norm = math.Sqrt(s)
	}
	return norm
}

// invert uses elimination with row exchanges.
func invert(m [][]complex128) [][]complex128 {
	n := len(m)
	for i := range m {
		m[i] = append(m[i], make([]complex128, n)...)
		m[i][n+i] = 1
	}
	for c := 0; c < n; c++ {
		p := c
		for i := c + 1; i < n; i++ {
			if cmplx.Abs(m[i][c]) > cmplx.Abs(m[p][c]) {
				p = i
			}
		}
		m[p], m[c] = m[c], m[p]
		f := 1 / m[c][c]
		for j := range m[c] {
			m[c][j] *= f
		}
		for i := range m {
			if f := m[i][c]; i != c && f != 0 {
				for j := range m[i] {
					m[i][j] -= f * m[c][j]
				}
			}
		}
	}
	for i := range m {
		m[i] = m[i][n:]
	}
	return m
}

// Picture draws the spectrum of T(a) with letters. The columns are real parts
// from x0 to x1, and the rows are imaginary parts from y1 down to y0. A point
// outside the spectrum gives a dot, a point near the curve a star, and any other
// point the absolute value of the winding number.
func Picture(a toeplitz.Symbol, x0, x1, y0, y1 float64, cols, rows, points int) []string {
	dx, dy := (x1-x0)/float64(cols-1), (y1-y0)/float64(rows-1)
	out := make([]string, rows)
	for r := range out {
		line := make([]byte, cols)
		for c := range line {
			lambda := complex(x0+float64(c)*dx, y1-float64(r)*dy)
			line[c] = letter(a, lambda, math.Max(dx, dy)/2, points)
		}
		out[r] = string(line)
	}
	return out
}

func letter(a toeplitz.Symbol, lambda complex128, near float64, points int) byte {
	for j := 0; j < points; j++ {
		z := cmplx.Rect(1, 2*math.Pi*float64(j)/float64(points))
		if cmplx.Abs(a(z)-lambda) < near {
			return '*'
		}
	}
	w := Winding(func(z complex128) complex128 { return a(z) - lambda }, points)
	if w == 0 {
		return '.'
	}
	return byte('0' + max(w, -w))
}

// Jump returns the winding number around 0 of the curve of a symbol with one
// jump at z = 1. The curve is closed by the segment from the value before the
// jump to the value after it.
func Jump(f func(t float64) complex128, points int) int {
	return rhp.Winding(func(s float64) complex128 {
		u := s / math.Pi
		if u <= 1 {
			return f(2 * math.Pi * u)
		}
		v := complex(u-1, 0)
		return (1-v)*f(2*math.Pi) + v*f(0)
	}, points)
}
