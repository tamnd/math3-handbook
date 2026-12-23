// Package averages computes the examples of N16 Chapter 3: averages along
// orbits with a compensated sum (alg:erg-average), the sums of an interval
// under a rotation, and the top Lyapunov exponent of a product of matrices
// with a new scale at each step (alg:bkh-top-exponent).
package averages

import "math"

// Q is a prime for exact orbits of the doubling map: a/Q goes to 2a/Q mod 1.
const Q uint64 = 1<<62 - 10565

// Double returns the numerator of the image of a/Q under the doubling map.
func Double(a uint64) uint64 {
	a *= 2
	if a >= Q {
		a -= Q
	}
	return a
}

// region average

// Average returns the mean of f over the first n points of the orbit of x
// under step. The number c collects the rounding errors of the sum s.
func Average[T any](step func(T) T, f func(T) float64, x T, n int) float64 {
	s, c := 0.0, 0.0
	for i := 0; i < n; i++ {
		v := f(x)
		t := s + v
		if math.Abs(s) >= math.Abs(v) {
			c += (s - t) + v
		} else {
			c += (v - t) + s
		}
		s, x = t, step(x)
	}
	return (s + c) / float64(n)
}

// endregion

// MaxDeviation returns the largest |S_n f(0)| for 1 <= n <= n1, where
// f = 1_[0,length) - length and the map is the rotation by alpha.
func MaxDeviation(alpha, length float64, n1 int) float64 {
	count, worst := 0, 0.0
	for n := 1; n <= n1; n++ {
		if _, x := math.Modf(float64(n-1) * alpha); x < length {
			count++
		}
		worst = max(worst, math.Abs(float64(count)-float64(n)*length))
	}
	return worst
}

// Matrix is a 2x2 matrix, written row after row.
type Matrix [4]float64

// Mul returns the product ab.
func Mul(a, b Matrix) Matrix {
	return Matrix{
		a[0]*b[0] + a[1]*b[2], a[0]*b[1] + a[1]*b[3],
		a[2]*b[0] + a[3]*b[2], a[2]*b[1] + a[3]*b[3],
	}
}

// Norm returns the largest absolute value of an entry.
func Norm(a Matrix) float64 {
	return max(math.Abs(a[0]), math.Abs(a[1]), math.Abs(a[2]), math.Abs(a[3]))
}

// region top-exponent

// TopExponent returns (1/n) log |M_n ... M_1| for the matrices that next
// gives one after the other.
func TopExponent(next func() Matrix, n int) float64 {
	w, sum := Matrix{1, 0, 0, 1}, 0.0
	for i := 0; i < n; i++ {
		w = Mul(next(), w)
		r := Norm(w)
		if r == 0 {
			return math.Inf(-1)
		}
		sum += math.Log(r)
		for j := range w {
			w[j] /= r
		}
	}
	return sum / float64(n)
}

// endregion
