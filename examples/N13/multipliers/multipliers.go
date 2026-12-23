// Package multipliers computes the examples of N13 Chapter 6: a lower bound
// for the norm of a Fourier multiplier on L^p by the power method on a
// discrete torus (alg:hml-lower-bound), and the image of a Gaussian under
// the multiplier e^{i xi^2}.
//
// The grid has size^dim points j/size with 0 <= j_i < size. A table of
// size^dim numbers holds the values at these points, with the last
// coordinate first in memory. The frequencies run from -size/2 to size/2-1.
// The size is a power of 2.
package multipliers

import (
	"math"
	"math/cmplx"
)

// Grid is the discrete torus with Size^Dim points.
type Grid struct{ Size, Dim int }

// Points returns the number Size^Dim of points.
func (g Grid) Points() int {
	n := 1
	for i := 0; i < g.Dim; i++ {
		n *= g.Size
	}
	return n
}

// Freq returns the frequency of the entry i of a transformed table.
func (g Grid) Freq(i int) []int {
	k := make([]int, g.Dim)
	for d := g.Dim - 1; d >= 0; d-- {
		k[d] = (i%g.Size+g.Size/2)%g.Size - g.Size/2
		i /= g.Size
	}
	return k
}

// Table returns the values of the symbol m at the frequencies of the grid.
func (g Grid) Table(m func(k []int) complex128) []complex128 {
	t := make([]complex128, g.Points())
	for i := range t {
		t[i] = m(g.Freq(i))
	}
	return t
}

// Apply returns T x: the transform of x is multiplied by the table m.
func (g Grid) Apply(m, x []complex128) []complex128 {
	y := append([]complex128(nil), x...)
	g.transform(y, -1)
	for i := range y {
		y[i] *= m[i] / complex(float64(len(y)), 0)
	}
	g.transform(y, 1)
	return y
}

// Norm returns the norm of x in L^p for the mean over the grid.
func Norm(x []complex128, p float64) float64 {
	big := 0.0
	for _, v := range x {
		big = math.Max(big, cmplx.Abs(v))
	}
	if big == 0 {
		return 0
	}
	s := 0.0
	for _, v := range x {
		s += math.Pow(cmplx.Abs(v)/big, p)
	}
	return big * math.Pow(s/float64(len(x)), 1/p)
}

// Dual returns u with ||u||_{p'} = 1 for which the mean of y conj(u) is
// ||y||_p, for 1 < p < infinity and y not 0.
func Dual(y []complex128, p float64) []complex128 {
	big := 0.0
	for _, v := range y {
		big = math.Max(big, cmplx.Abs(v))
	}
	u := make([]complex128, len(y))
	for i, v := range y {
		if a := cmplx.Abs(v) / big; a > 0 {
			u[i] = v / complex(big, 0) * complex(math.Pow(a, p-2), 0)
		}
	}
	s := Norm(u, p/(p-1))
	for i := range u {
		u[i] /= complex(s, 0)
	}
	return u
}

// Lower runs the power method for the norm of T on L^p of the grid from the
// vector x. It returns the last quotient ||T x||_p and the vector x with
// ||x||_p = 1. The quotient is a lower bound of the norm on the grid.
func (g Grid) Lower(m, x []complex128, p float64, steps int) (float64, []complex128) {
	adj := make([]complex128, len(m))
	for i, v := range m {
		adj[i] = cmplx.Conj(v)
	}
	q := p / (p - 1)
	x = scaled(x, 1/Norm(x, p))
	// region lower
	y := g.Apply(m, x)
	for s := 0; s < steps; s++ {
		u := Dual(y, p)
		x = Dual(g.Apply(adj, u), q)
		y = g.Apply(m, x)
	}
	// endregion
	return Norm(y, p), x
}

// Torus returns ||T P||_p / ||P||_p for the trigonometric polynomial P whose
// coefficients are those of x at the frequencies with |k_i| <= band. For an
// even integer p with p*band < Size the means over the grid are the
// integrals over the torus, if m is 0 outside the band.
func (g Grid) Torus(m, x []complex128, p float64, band int) float64 {
	// region torus
	cut := g.Table(func(k []int) complex128 {
		for _, c := range k {
			if c < -band || c > band {
				return 0
			}
		}
		return 1
	})
	P := g.Apply(cut, x)
	return Norm(g.Apply(m, P), p) / Norm(P, p)
	// endregion
}

// Room returns a size and a band for symbols that are 0 where some
// |k_i| > n: the size is the least power of 2 above 2pn, and the band is the
// largest number with p*band < size.
func Room(n, p int) (size, band int) {
	for size = 1; size <= 2*p*n; size *= 2 {
	}
	return size, (size - 1) / p
}

// Start returns a first vector for the power method: the product over the
// coordinates of a|sin(pi x)|^{-1/p}, at points between the grid points. The
// factor a is 1 for x > 0 and -1/2 for x < 0, so there is no symmetry.
func (g Grid) Start(p float64) []complex128 {
	x := make([]complex128, g.Points())
	for i := range x {
		v := complex(1, 0)
		for _, k := range g.Freq(i) {
			t := (float64(k) + 0.5) / float64(g.Size)
			a := math.Pow(math.Abs(math.Sin(math.Pi*t)), -1/p)
			if t < 0 {
				a = -a / 2
			}
			v *= complex(a, 0)
		}
		x[i] = v
	}
	return x
}

// Square and Disc are the indicator functions of |k_i| <= r and |k| <= r.
func Square(r float64) func(k []int) complex128 {
	return func(k []int) complex128 {
		for _, c := range k {
			if math.Abs(float64(c)) > r {
				return 0
			}
		}
		return 1
	}
}

// Disc is described at Square.
func Disc(r float64) func(k []int) complex128 {
	return func(k []int) complex128 {
		s := 0.0
		for _, c := range k {
			s += float64(c * c)
		}
		if s > r*r {
			return 0
		}
		return 1
	}
}

// Count returns the number of frequencies of the grid where m is not 0.
func Count(m []complex128) int {
	n := 0
	for _, v := range m {
		if v != 0 {
			n++
		}
	}
	return n
}

// Chirp returns the quotient of the norms in L^p of the image of the
// Gaussian e^{-pi a x^2} under the multiplier e^{i xi^2} and of the Gaussian:
// (1 + c^2)^{(1/p - 1/2)/2} with c = a/pi.
func Chirp(a, p float64) float64 {
	c := a / math.Pi
	return math.Pow(1+c*c, (1/p-0.5)/2)
}

func scaled(x []complex128, s float64) []complex128 {
	y := make([]complex128, len(x))
	for i, v := range x {
		y[i] = v * complex(s, 0)
	}
	return y
}

// transform replaces x by the sums of x_j e^{sign 2 pi i j.k/Size}.
func (g Grid) transform(x []complex128, sign float64) {
	n := g.Size
	w := make([]complex128, n/2+1)
	for k := range w {
		w[k] = cmplx.Rect(1, sign*2*math.Pi*float64(k)/float64(n))
	}
	line := make([]complex128, n)
	for step := 1; step < len(x); step *= n {
		for lo := 0; lo < len(x); lo++ {
			if lo/step%n != 0 {
				continue
			}
			for j := range line {
				line[j] = x[lo+j*step]
			}
			fft(line, w)
			for j, v := range line {
				x[lo+j*step] = v
			}
		}
	}
}

// fft works in place on a list whose length n is a power of 2, with the
// powers w[k] of the first root of unity.
func fft(a, w []complex128) {
	n := len(a)
	for i, j := 1, 0; i < n; i++ {
		bit := n >> 1
		for ; j&bit != 0; bit >>= 1 {
			j ^= bit
		}
		j ^= bit
		if i < j {
			a[i], a[j] = a[j], a[i]
		}
	}
	for size := 2; size <= n; size *= 2 {
		half, jump := size/2, n/size
		for lo := 0; lo < n; lo += size {
			for k := 0; k < half; k++ {
				u, v := a[lo+k], a[lo+k+half]*w[k*jump]
				a[lo+k], a[lo+k+half] = u+v, u-v
			}
		}
	}
}
