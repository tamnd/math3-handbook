// Package lp has the two algorithms of Chapter 7 of N11: stopping cubes on a
// grid, and second derivatives of the solution of Poisson's equation on the
// torus by the fast Fourier transform.
package lp

import (
	"math"
	"math/cmplx"
)

// Square is a dyadic square of grid cells: the cells (i, j) with
// I <= i < I+Side and J <= j < J+Side.
type Square struct {
	I, J, Side int
	Mean       float64
}

// region cubes

// Cubes returns the stopping squares of f at the height t. The grid f has
// 2^k rows and columns with one value for each cell. The caller must take t
// at least as large as the mean of |f|.
func Cubes(f [][]float64, t float64) []Square {
	var out []Square
	var cut func(i, j, side int)
	cut = func(i, j, side int) {
		h := side / 2
		for _, c := range [][2]int{{i, j}, {i + h, j}, {i, j + h}, {i + h, j + h}} {
			m := mean(f, c[0], c[1], h)
			if m > t {
				out = append(out, Square{c[0], c[1], h, m}) // stop
			} else if h > 1 {
				cut(c[0], c[1], h)
			}
		}
	}
	cut(0, 0, len(f))
	return out
}

// mean returns the mean of |f| over a square of cells.
func mean(f [][]float64, i, j, side int) float64 {
	sum := 0.0
	for _, row := range f[i : i+side] {
		for _, v := range row[j : j+side] {
			sum += math.Abs(v)
		}
	}
	return sum / float64(side*side)
}

// endregion

// Good returns the good part of f for the given stopping squares: the mean of
// f on each square, and f outside.
func Good(f [][]float64, squares []Square) [][]float64 {
	g := make([][]float64, len(f))
	for i := range f {
		g[i] = append([]float64(nil), f[i]...)
	}
	for _, q := range squares {
		sum := 0.0
		for i := q.I; i < q.I+q.Side; i++ {
			for j := q.J; j < q.J+q.Side; j++ {
				sum += f[i][j]
			}
		}
		sum /= float64(q.Side * q.Side)
		for i := q.I; i < q.I+q.Side; i++ {
			for j := q.J; j < q.J+q.Side; j++ {
				g[i][j] = sum
			}
		}
	}
	return g
}

// region symbol

// Second returns the second derivative number (a, b), with a and b in {0, 1},
// of the periodic solution of -Laplace u = f on the unit square. The values
// f[i][j] belong to the points (i/n, j/n), n is a power of 2, and the mean of
// f is taken to be 0.
func Second(f [][]float64, a, b int) [][]float64 {
	n := len(f)
	z := Transform2(toComplex(f), -1)
	for i := range z {
		for j := range z[i] {
			xi := [2]float64{freq(i, n), freq(j, n)}
			if i == 0 && j == 0 || a != b && (2*i == n || 2*j == n) {
				z[i][j] = 0
				continue
			}
			m := -xi[a] * xi[b] / (xi[0]*xi[0] + xi[1]*xi[1])
			z[i][j] *= complex(m/float64(n*n), 0)
		}
	}
	return toReal(Transform2(z, 1))
}

// freq returns the frequency of the index i: 0, 1, ..., n/2, ..., -2, -1.
func freq(i, n int) float64 {
	if 2*i > n {
		i -= n
	}
	return float64(i)
}

// endregion

// Norm returns the norm of f in L^p of the unit square, from its grid values.
func Norm(f [][]float64, p float64) float64 {
	sum, top := 0.0, 0.0
	for _, row := range f {
		for _, v := range row {
			top = math.Max(top, math.Abs(v))
		}
	}
	if math.IsInf(p, 1) || top == 0 {
		return top
	}
	for _, row := range f {
		for _, v := range row {
			sum += math.Pow(math.Abs(v)/top, p)
		}
	}
	return top * math.Pow(sum/float64(len(f)*len(f)), 1/p)
}

// Grid returns the values of f at the points (i/n, j/n).
func Grid(n int, f func(x, y float64) float64) [][]float64 {
	g := make([][]float64, n)
	for i := range g {
		g[i] = make([]float64, n)
		for j := range g[i] {
			g[i][j] = f(float64(i)/float64(n), float64(j)/float64(n))
		}
	}
	return g
}

// Transform2 is the transform in both variables with the sign s in the
// exponent and no factor in front.
func Transform2(z [][]complex128, s float64) [][]complex128 {
	n := len(z)
	out := make([][]complex128, n)
	for i := range z {
		out[i] = transform(z[i], s)
	}
	col := make([]complex128, n)
	for j := 0; j < n; j++ {
		for i := range col {
			col[i] = out[i][j]
		}
		for i, v := range transform(col, s) {
			out[i][j] = v
		}
	}
	return out
}

// transform is the fast Fourier transform for a length that is a power of 2.
func transform(z []complex128, s float64) []complex128 {
	n := len(z)
	if n == 1 {
		return []complex128{z[0]}
	}
	even, odd := make([]complex128, n/2), make([]complex128, n/2)
	for i := range even {
		even[i], odd[i] = z[2*i], z[2*i+1]
	}
	even, odd = transform(even, s), transform(odd, s)
	out := make([]complex128, n)
	for k := range even {
		w := cmplx.Exp(complex(0, s*2*math.Pi*float64(k)/float64(n))) * odd[k]
		out[k], out[k+n/2] = even[k]+w, even[k]-w
	}
	return out
}

func toComplex(f [][]float64) [][]complex128 {
	z := make([][]complex128, len(f))
	for i := range f {
		z[i] = make([]complex128, len(f[i]))
		for j, v := range f[i] {
			z[i][j] = complex(v, 0)
		}
	}
	return z
}

func toReal(z [][]complex128) [][]float64 {
	f := make([][]float64, len(z))
	for i := range z {
		f[i] = make([]float64, len(z[i]))
		for j, v := range z[i] {
			f[i][j] = real(v)
		}
	}
	return f
}

// PowerRatio returns the quotient of the norms of d_12 u and of Laplace u in
// L^p of a circle, for u = xy r^(-b) with b = 2/p. It is a lower bound for the
// norm of the operator with the multiplier -xi_1 xi_2/|xi|^2 on L^p of the plane.
func PowerRatio(p float64) float64 {
	const m = 100000
	b := 2 / p
	var up, down float64
	for k := 0; k < m; k++ {
		s := math.Sin(2 * math.Pi * (float64(k) + 0.5) / m) // sin of twice the angle
		up += math.Pow(math.Abs(1-b+b*(b+2)*s*s/4), p)
		down += math.Pow(b*(4-b)/2*math.Abs(s), p)
	}
	return math.Pow(up/down, 1/p)
}
