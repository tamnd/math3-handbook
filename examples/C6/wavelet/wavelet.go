// Package wavelet computes the examples of C6 Chapter 7: the fast wavelet
// transform of a periodic record and its inverse (alg:wvlt-fast), the values
// of a scaling function on a dyadic grid (alg:wvlt-cascade), the integer
// transform with 5 and 3 taps by lifting (alg:wvlt-lifting), and the filters
// of Daubechies with 2p taps (thm:wvlt-daubechies).
//
// A filter is the list h[0], ..., h[L-1] with an even number L of taps.
package wavelet

import (
	"math"
	"math/cmplx"
)

// Haar returns the filter with two equal taps.
func Haar() []float64 {
	return []float64{1 / math.Sqrt2, 1 / math.Sqrt2}
}

// region step

// Step sends a record of even length M to its averages and its details.
func Step(x, h []float64) (a, d []float64) {
	M, L := len(x), len(h)
	a, d = make([]float64, M/2), make([]float64, M/2)
	for k := range a {
		for n, c := range h {
			a[k] += c * x[(2*k+n)%M]
			// g[1-n] = -(-1)^n h[n], read at the place 2k + 1 - n
			d[k] += sign(n+1) * c * x[(2*k+1-n+L*M)%M]
		}
	}
	return a, d
}

// Back undoes Step.
func Back(a, d, h []float64) []float64 {
	M, L := 2*len(a), len(h)
	x := make([]float64, M)
	for k := range a {
		for n, c := range h {
			x[(2*k+n)%M] += c * a[k]
			x[(2*k+1-n+L*M)%M] += sign(n+1) * c * d[k]
		}
	}
	return x
}

// endregion

// sign returns (-1)^n.
func sign(n int) float64 {
	return float64(1 - 2*(n%2))
}

// Transform repeats Step on the averages s times. It returns the last
// averages and the details, the first step first.
func Transform(x, h []float64, s int) (a []float64, d [][]float64) {
	a = x
	for range s {
		var e []float64
		a, e = Step(a, h)
		d = append(d, e)
	}
	return a, d
}

// Inverse undoes Transform.
func Inverse(a []float64, d [][]float64, h []float64) []float64 {
	for i := len(d) - 1; i >= 0; i-- {
		a = Back(a, d[i], h)
	}
	return a
}

// region cascade

// Cascade replaces the list v, which belongs to the integers, by the list
// that belongs to the points k/2^n.
func Cascade(h, v []float64, n int) []float64 {
	for s := range n {
		w := make([]float64, len(v)+(len(h)-1)<<s)
		for l, c := range h {
			for k, y := range v {
				w[k+l<<s] += math.Sqrt2 * c * y
			}
		}
		v = w
	}
	return v
}

// endregion

// region lift

// Lift computes the integer transform with 5 and 3 taps. A shift to the
// right by one bit is a division by 2, rounded down.
func Lift(x []int) (s, d []int) {
	N := len(x)
	s, d = make([]int, N/2), make([]int, N/2)
	for k := range d {
		d[k] = x[2*k+1] - predict(x, k)
	}
	for k := range s {
		s[k] = x[2*k] + correct(d, k)
	}
	return s, d
}

// Unlift undoes Lift.
func Unlift(s, d []int) []int {
	x := make([]int, 2*len(s))
	for k := range s {
		x[2*k] = s[k] - correct(d, k)
	}
	for k := range d {
		x[2*k+1] = d[k] + predict(x, k)
	}
	return x
}

func predict(x []int, k int) int {
	right := min(2*k+2, len(x)-2)
	return (x[2*k] + x[right]) >> 1
}

func correct(d []int, k int) int {
	return (d[max(k-1, 0)] + d[k] + 2) >> 2
}

// endregion

// Daubechies returns the filter with 2p taps and p vanishing moments whose
// zeros lie in the closed unit disc.
func Daubechies(p int) []float64 {
	r := []complex128{1}
	for _, y := range roots(smallest(p)) {
		// y = (2 - z - 1/z)/4, so z + 1/z = 2 - 4y
		b := 1 - 2*y
		w := cmplx.Sqrt(b*b - 1)
		z := b + w
		if cmplx.Abs(z) > 1 {
			z = b - w
		}
		r = times(r, []complex128{1, -z})
	}
	for range p {
		r = times(r, []complex128{0.5, 0.5})
	}
	var sum float64
	for _, c := range r {
		sum += real(c)
	}
	h := make([]float64, len(r))
	for n, c := range r {
		h[n] = math.Sqrt2 * real(c) / sum
	}
	return h
}

// smallest returns the coefficients of B_p(y), the constant first.
func smallest(p int) []float64 {
	b := make([]float64, p)
	c := 1.0
	for k := range b {
		b[k] = c
		c = c * float64(p+k) / float64(k+1)
	}
	return b
}

// times multiplies two polynomials.
func times(a, b []complex128) []complex128 {
	c := make([]complex128, len(a)+len(b)-1)
	for i, x := range a {
		for j, y := range b {
			c[i+j] += x * y
		}
	}
	return c
}

// roots finds all zeros of a polynomial with simple zeros by the iteration
// of Weierstrass: each guess is corrected by the value of the polynomial over
// the product of its differences to the others.
func roots(b []float64) []complex128 {
	n := len(b) - 1
	z := make([]complex128, n)
	for i := range z {
		z[i] = cmplx.Pow(0.4+0.9i, complex(float64(i), 0))
	}
	for range 2000 {
		var move float64
		for i := range z {
			v := complex(b[n], 0)
			for k := n - 1; k >= 0; k-- {
				v = v*z[i] + complex(b[k], 0)
			}
			v /= complex(b[n], 0)
			for j := range z {
				if j != i {
					v /= z[i] - z[j]
				}
			}
			z[i] -= v
			move = max(move, cmplx.Abs(v))
		}
		if move < 1e-15 {
			break
		}
	}
	return z
}

// Residual returns the largest error of h in the equations of an orthonormal
// filter, sum of h[n] h[n + 2k] = 1 for k = 0 and 0 otherwise.
func Residual(h []float64) float64 {
	var worst float64
	for k := range len(h) / 2 {
		var s float64
		for n := range len(h) - 2*k {
			s += h[n] * h[n+2*k]
		}
		if k == 0 {
			s--
		}
		worst = max(worst, math.Abs(s))
	}
	return worst
}

// Moment returns the largest |sum of n^m g[n]| for m < p.
func Moment(h []float64, p int) float64 {
	var worst float64
	for m := range p {
		var s float64
		for n, c := range h {
			s += sign(n+1) * c * math.Pow(float64(1-n), float64(m))
		}
		worst = max(worst, math.Abs(s))
	}
	return worst
}
