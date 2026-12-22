// Package sparse computes the examples of C6 Chapter 9: thresholding in the
// Haar basis (alg:sprs-denoise), orthogonal matching pursuit
// (alg:sprs-pursuit), basis pursuit as a linear program, and dictionary
// learning (alg:sprs-dictionary-learning).
//
// A matrix is a slice of its columns. All random numbers come from the
// generator Rand, which figs/C6 repeats, so that text, tests and figures show
// the same numbers.
package sparse

import (
	"math"
	"sort"
)

// Rand is the splitmix64 generator.
type Rand uint64

// Uint returns the next 64 random bits.
func (r *Rand) Uint() uint64 {
	*r += 0x9e3779b97f4a7c15
	z := uint64(*r)
	z = (z ^ z>>30) * 0xbf58476d1ce4e5b9
	z = (z ^ z>>27) * 0x94d049bb133111eb
	return z ^ z>>31
}

// Float returns a random number in [0, 1).
func (r *Rand) Float() float64 { return float64(r.Uint()>>11) / (1 << 53) }

// Int returns a random integer from 0 to n-1.
func (r *Rand) Int(n int) int { return int(r.Float() * float64(n)) }

// Normal returns a random number with the standard normal law.
func (r *Rand) Normal() float64 {
	u := 1 - r.Float()
	return math.Sqrt(-2*math.Log(u)) * math.Cos(2*math.Pi*r.Float())
}

// Sparse returns a vector of length n with k entries that are not 0, at random
// places, with random signs and sizes between 1 and 2.
func (r *Rand) Sparse(n, k int) []float64 {
	x := make([]float64, n)
	for k > 0 {
		j := r.Int(n)
		if x[j] != 0 {
			continue
		}
		x[j] = 1 + r.Float()
		if r.Float() < 0.5 {
			x[j] = -x[j]
		}
		k--
	}
	return x
}

// Haar returns the coefficients of y in the Haar basis of R^n, n a power of 2:
// first the coefficient of the constant vector, then the differences, from the
// longest to the shortest.
func Haar(y []float64) []float64 {
	c := append([]float64(nil), y...)
	s := make([]float64, len(y))
	for n := len(y); n > 1; n /= 2 {
		for i := range n / 2 {
			s[i] = (c[2*i] + c[2*i+1]) / math.Sqrt2
			s[n/2+i] = (c[2*i] - c[2*i+1]) / math.Sqrt2
		}
		copy(c[:n], s[:n])
	}
	return c
}

// InverseHaar returns the vector with the Haar coefficients c.
func InverseHaar(c []float64) []float64 {
	y := append([]float64(nil), c...)
	s := make([]float64, len(c))
	for n := 2; n <= len(c); n *= 2 {
		for i := range n / 2 {
			s[2*i] = (y[i] + y[n/2+i]) / math.Sqrt2
			s[2*i+1] = (y[i] - y[n/2+i]) / math.Sqrt2
		}
		copy(y[:n], s[:n])
	}
	return y
}

// Soft returns the soft threshold of v at the level l.
func Soft(v, l float64) float64 {
	return math.Copysign(max(math.Abs(v)-l, 0), v)
}

// Median returns the median of the sizes of the entries of v.
func Median(v []float64) float64 {
	a := make([]float64, len(v))
	for i := range v {
		a[i] = math.Abs(v[i])
	}
	sort.Float64s(a)
	return (a[(len(a)-1)/2] + a[len(a)/2]) / 2
}

// Denoise thresholds the Haar coefficients of y. It returns the cleaned
// record, the estimate of the standard deviation of the noise and the level.
func Denoise(y []float64) (f []float64, sigma, level float64) {
	// region denoise
	n := len(y)
	c := Haar(y)
	sigma = Median(c[n/2:]) / 0.6745
	level = sigma * math.Sqrt(2*math.Log(float64(n)))
	for i := 1; i < n; i++ {
		c[i] = Soft(c[i], level)
	}
	return InverseHaar(c), sigma, level
	// endregion
}

// Tail returns the Euclidean error of the best approximation of x by k entries.
func Tail(x []float64, k int) float64 {
	a := make([]float64, len(x))
	for i := range x {
		a[i] = x[i] * x[i]
	}
	sort.Float64s(a)
	s := 0.0
	for _, v := range a[:len(a)-k] {
		s += v
	}
	return math.Sqrt(s)
}

// Phi returns the standard normal distribution function.
func Phi(x float64) float64 { return math.Erfc(-x/math.Sqrt2) / 2 }

// Risk returns the mean of (S_l(m+z) - m)^2 for a standard normal z.
func Risk(m, l float64) float64 {
	pdf := func(x float64) float64 { return math.Exp(-x*x/2) / math.Sqrt(2*math.Pi) }
	return 1 + l*l + (m*m-1-l*l)*(Phi(l-m)-Phi(-l-m)) - (l-m)*pdf(l+m) - (l+m)*pdf(l-m)
}

// Spikes returns the m unit vectors, and after them the m vectors of the
// second orthonormal basis: exponentials or cosines.
func Spikes(m int, second func(m, k, n int) complex128) [][]complex128 {
	a := make([][]complex128, 2*m)
	for k := range m {
		a[k], a[m+k] = make([]complex128, m), make([]complex128, m)
		a[k][k] = 1
		for n := range m {
			a[m+k][n] = second(m, k, n)
		}
	}
	return a
}

// Sinusoid is the value at n of the k-th vector of the Fourier basis of C^m.
func Sinusoid(m, k, n int) complex128 {
	s, c := math.Sincos(2 * math.Pi * float64(k*n%m) / float64(m))
	return complex(c, s) / complex(math.Sqrt(float64(m)), 0)
}

// Cosine is the value at n of the k-th vector of the cosine basis of R^m.
func Cosine(m, k, n int) complex128 {
	if k == 0 {
		return complex(1/math.Sqrt(float64(m)), 0)
	}
	return complex(math.Sqrt(2/float64(m))*math.Cos(math.Pi*float64(k)*(float64(n)+0.5)/float64(m)), 0)
}

// Complex returns x as a complex vector, Real the real parts of x.
func Complex(x []float64) []complex128 {
	z := make([]complex128, len(x))
	for i, v := range x {
		z[i] = complex(v, 0)
	}
	return z
}

// Real returns the real parts of x.
func Real(x []complex128) []float64 {
	y := make([]float64, len(x))
	for i, v := range x {
		y[i] = real(v)
	}
	return y
}

// Columns returns the real parts of the columns a.
func Columns(a [][]complex128) [][]float64 {
	b := make([][]float64, len(a))
	for j := range a {
		b[j] = Real(a[j])
	}
	return b
}
