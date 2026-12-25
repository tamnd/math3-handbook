// Package hilbert computes the examples of N13 Chapter 3: the Hilbert
// transform by the discrete Fourier transform (alg:hht-fft), the level sets
// of the transform of the indicator function of a union of intervals
// (alg:hht-level-set), the norms of the finite sections of the matrix
// 1/(i - j), and the maximal partial sums of random trigonometric polynomials.
package hilbert

import (
	"math"
	"math/cmplx"
	"math/rand"
)

// FFT replaces c by its discrete Fourier transform with e^{-2 pi i jk/n}, or
// with e^{2 pi i jk/n} if inverse is true. It does not divide by n. The
// length n is a power of 2.
func FFT(c []complex128, inverse bool) {
	n := len(c)
	for i, j := 1, 0; i < n; i++ {
		bit := n >> 1
		for ; j&bit != 0; bit >>= 1 {
			j ^= bit
		}
		j |= bit
		if i < j {
			c[i], c[j] = c[j], c[i]
		}
	}
	sign := -1.0
	if inverse {
		sign = 1
	}
	for size := 2; size <= n; size *= 2 {
		h := size / 2
		w := make([]complex128, h)
		for k := range w {
			w[k] = cmplx.Exp(complex(0, sign*2*math.Pi*float64(k)/float64(size)))
		}
		for s := 0; s < n; s += size {
			for k := 0; k < h; k++ {
				a, b := c[s+k], w[k]*c[s+k+h]
				c[s+k], c[s+k+h] = a+b, a-b
			}
		}
	}
}

// Transform returns the approximate values of Hf at the points of a grid from
// the values f of a real function there. The length n of f is a power of 2.
// The result is the periodic conjugate function of the samples.
func Transform(f []float64) []float64 {
	n := len(f)
	c := make([]complex128, n)
	for j, v := range f {
		c[j] = complex(v, 0)
	}
	// region fft
	FFT(c, false)
	c[0], c[n/2] = 0, 0
	for k := 1; k < n/2; k++ {
		c[k] *= -1i
		c[n-k] *= 1i
	}
	FFT(c, true)
	// endregion
	g := make([]float64, n)
	for j := range g {
		g[j] = real(c[j]) / float64(n)
	}
	return g
}

// Interval is an interval of the line with the end points A < B.
type Interval struct{ A, B float64 }

// Union is a list of intervals from the left to the right, with positive
// distances between them.
type Union []Interval

// H returns the Hilbert transform of the indicator function of e at x.
func (e Union) H(x float64) float64 {
	s := 0.0
	for _, i := range e {
		s += math.Log(math.Abs(x-i.A)) - math.Log(math.Abs(x-i.B))
	}
	return s / math.Pi
}

// Length returns the measure of e.
func (e Union) Length() float64 {
	s := 0.0
	for _, i := range e {
		s += i.B - i.A
	}
	return s
}

// LevelSet returns the set where |H 1_e| > alpha as a list of intervals, one
// around each end point of e, from the left to the right.
func (e Union) LevelSet(alpha float64) Union {
	// region levelset
	pts := []float64{}
	for _, i := range e {
		pts = append(pts, i.A, i.B)
	}
	far := e.Length() / math.Tanh(math.Pi*alpha/2)
	set := make(Union, len(pts))
	for j, p := range pts {
		level := alpha // at a right end point
		if j%2 == 0 {
			level = -alpha // at a left end point
		}
		left, right := pts[0]-far, pts[len(pts)-1]+far
		if j > 0 {
			left = pts[j-1]
		}
		if j < len(pts)-1 {
			right = pts[j+1]
		}
		set[j] = Interval{e.root(p, left, level), e.root(p, right, level)}
	}
	// endregion
	return set
}

// root returns the point between p and q where H 1_e = level. The modulus of
// H 1_e is above |level| near p and not near q.
func (e Union) root(p, q, level float64) float64 {
	above, below := p, q
	for k := 0; k < 200; k++ {
		m := (above + below) / 2
		if m == above || m == below {
			break
		}
		if h := e.H(m); h*level > 0 && math.Abs(h) > math.Abs(level) {
			above = m
		} else {
			below = m
		}
	}
	return above
}

// Law returns 2 |E| / sinh(pi alpha), the measure in thm:hht-stein-weiss.
func Law(length, alpha float64) float64 {
	return 2 * length / math.Sinh(math.Pi*alpha)
}

// RandomUnion returns n intervals with random lengths and distances.
func RandomUnion(n int, r *rand.Rand) Union {
	e, x := make(Union, n), -float64(n)/2
	for i := range e {
		x += 0.05 + r.Float64()
		y := x + 0.05 + r.Float64()
		e[i] = Interval{x, y}
		x = y
	}
	return e
}

// Section returns the norm on l^2 of the matrix of size n with the entries
// 1/(i - j) for i != j and 0 for i = j. It is the root of the largest
// eigenvalue of the product of the transpose and the matrix, found by power
// steps with an upper bound of the error.
func Section(n int) float64 {
	apply := func(v []float64) []float64 {
		w := make([]float64, n)
		for i := range w {
			for j := range v {
				if i != j {
					w[i] += v[j] / float64(i-j)
				}
			}
		}
		return w
	}
	v := make([]float64, n)
	for i := range v {
		v[i] = 1 + float64(i%3)/10
	}
	norm := 0.0
	for k := 0; k < 4000; k++ {
		w := apply(apply(v)) // minus the product of the transpose and the matrix
		s := 0.0
		for _, x := range w {
			s += x * x
		}
		s = math.Sqrt(s)
		for i := range v {
			v[i] = -w[i] / s
		}
		norm = math.Sqrt(s)
	}
	return norm
}

// Maximal returns the norms on L^2 of the function max_n |S_n f| and of f,
// where S_n f is the sum of c[k] e^{2 pi i (k+1) x} over k < n. The norms are
// means over m points.
func Maximal(c []complex128, m int) (max, norm float64) {
	for j := 0; j < m; j++ {
		z := cmplx.Exp(complex(0, 2*math.Pi*float64(j)/float64(m)))
		// region maximal
		s, p, top := complex128(0), complex128(1), 0.0
		for _, v := range c {
			p *= z
			s += v * p
			top = math.Max(top, cmplx.Abs(s))
		}
		// endregion
		max += top * top / float64(m)
		norm += real(s)*real(s)/float64(m) + imag(s)*imag(s)/float64(m)
	}
	return math.Sqrt(max), math.Sqrt(norm)
}

// Signs returns n random coefficients of modulus 1/sqrt(n).
func Signs(n int, r *rand.Rand) []complex128 {
	c := make([]complex128, n)
	for k := range c {
		c[k] = cmplx.Exp(complex(0, 2*math.Pi*r.Float64())) / complex(math.Sqrt(float64(n)), 0)
	}
	return c
}
