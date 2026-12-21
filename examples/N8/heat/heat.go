// Package heat computes the examples of N8 Chapter 4: the length and the
// area of a closed curve from its Fourier coefficients (alg:fwrk-area), the
// counts and the Weyl sums of the multiples n alpha modulo 1
// (alg:fwrk-equidistribution), and the heat equation on the circle by the
// discrete Fourier transform (alg:fwrk-heat).
//
// A closed curve z(theta) = x + i y of period 2 pi is given by finitely many
// coefficients c_n, as a map from n to c_n. Its signed area is
// pi sum n |c_n|^2, and its length is the trapezoid rule for the integral of
// |z'| over M equally spaced points.
//
// The heat equation u_t = u_thetatheta on the circle is solved from M
// samples f(theta_j), theta_j = 2 pi j / M: the discrete coefficients are
// multiplied by exp(-n^2 t) and transformed back.
//
// The package also has the exact count of the n <= N with the fractional
// part of n sqrt 2 in [0, 1/2), the star discrepancy of finitely many points
// by sorting, the heat kernel H_t(theta) = sum exp(-n^2 t) exp(i n theta),
// and the leading digits of the powers of 2.
package heat

import (
	"math"
	"math/big"
	"math/cmplx"
	"sort"
)

// AreaLength returns the length and the signed area of the curve with the
// coefficients c, with the length from m sample points.
func AreaLength(c map[int]complex128, m int) (length, area float64) {
	// region area
	area = 0.0
	for n, cn := range c {
		area += float64(n) * real(cn*cmplx.Conj(cn))
	}
	area *= math.Pi
	length = 0.0
	for j := 0; j < m; j++ {
		theta := 2 * math.Pi * float64(j) / float64(m)
		var v complex128
		for n, cn := range c {
			v += complex(0, float64(n)) * cn * cmplx.Exp(complex(0, float64(n)*theta))
		}
		length += cmplx.Abs(v)
	}
	length *= 2 * math.Pi / float64(m)
	// endregion
	return length, area
}

// Ratio returns 4 pi A / L^2.
func Ratio(length, area float64) float64 {
	return 4 * math.Pi * area / (length * length)
}

// Equidistribution returns the number of n = 1, ..., length with the
// fractional part of n alpha in [a, b), and the absolute values of the
// averages (1/length) sum_n exp(2 pi i j n alpha) for j = 1, ..., k, as
// w[j]; w[0] is unused.
func Equidistribution(alpha, a, b float64, length, k int) (int, []float64) {
	// region equidistribution
	count := 0
	sums := make([]complex128, k+1)
	for n := 1; n <= length; n++ {
		x := float64(n) * alpha
		x -= math.Floor(x)
		if a <= x && x < b {
			count++
		}
		for j := 1; j <= k; j++ {
			sums[j] += cmplx.Exp(complex(0, 2*math.Pi*float64(j)*x))
		}
	}
	// endregion
	w := make([]float64, k+1)
	for j := 1; j <= k; j++ {
		w[j] = cmplx.Abs(sums[j]) / float64(length)
	}
	return count, w
}

// isqrt returns the largest integer r with r*r <= m.
func isqrt(m uint64) uint64 {
	r := uint64(math.Sqrt(float64(m)))
	for r*r > m {
		r--
	}
	for (r+1)*(r+1) <= m {
		r++
	}
	return r
}

// HalfCountSqrt2 returns the number of n = 1, ..., N with the fractional part
// of n sqrt 2 in [0, 1/2), in integers: this holds exactly when
// floor(2 n sqrt 2) = isqrt(8 n^2) is even. N must be at most 10^8.
func HalfCountSqrt2(N int) int {
	count := 0
	for n := 1; n <= N; n++ {
		m := uint64(n)
		if isqrt(8*m*m)%2 == 0 {
			count++
		}
	}
	return count
}

// Discrepancy returns the star discrepancy of the points x in [0, 1), the
// largest of i/N - x_(i) and x_(i) - (i-1)/N over the sorted points.
func Discrepancy(x []float64) float64 {
	y := append([]float64(nil), x...)
	sort.Float64s(y)
	n := float64(len(y))
	d := 0.0
	for i, v := range y {
		d = math.Max(d, math.Max(float64(i+1)/n-v, v-float64(i)/n))
	}
	return d
}

// FracMultiples returns the fractional parts of n alpha for n = 1, ..., N.
func FracMultiples(alpha float64, N int) []float64 {
	x := make([]float64, N)
	for n := 1; n <= N; n++ {
		v := float64(n) * alpha
		x[n-1] = v - math.Floor(v)
	}
	return x
}

// dft returns c_k = (1/M) sum_j f_j exp(-2 pi i k j / M), k = 0, ..., M-1.
func dft(f []float64) []complex128 {
	m := len(f)
	c := make([]complex128, m)
	for k := 0; k < m; k++ {
		var s complex128
		for j := 0; j < m; j++ {
			r := (k * j) % m
			s += complex(f[j], 0) * cmplx.Rect(1, -2*math.Pi*float64(r)/float64(m))
		}
		c[k] = s / complex(float64(m), 0)
	}
	return c
}

// idft returns the real parts of u_j = sum_k c_k exp(2 pi i k j / M).
func idft(c []complex128) []float64 {
	m := len(c)
	u := make([]float64, m)
	for j := 0; j < m; j++ {
		var s complex128
		for k := 0; k < m; k++ {
			r := (k * j) % m
			s += c[k] * cmplx.Rect(1, 2*math.Pi*float64(r)/float64(m))
		}
		u[j] = real(s)
	}
	return u
}

// Heat returns the samples of the temperature at time t that starts with
// the samples f at theta_j = 2 pi j / M; M = len(f) must be even. The index
// k > M/2 stands for the frequency n = k - M.
func Heat(f []float64, t float64) []float64 {
	m := len(f)
	// region heat
	c := dft(f)
	for k := range c {
		n := k
		if k > m/2 {
			n = k - m
		}
		c[k] *= complex(math.Exp(-float64(n*n)*t), 0)
	}
	u := idft(c)
	// endregion
	return u
}

// SquareHeat returns the temperature (4/pi) sum over odd k of
// exp(-k^2 t) sin(k theta)/k that starts as the square wave, summed while
// the terms matter.
func SquareHeat(theta, t float64) float64 {
	s := 0.0
	for k := 1; k < 200001; k += 2 {
		e := math.Exp(-float64(k*k) * t)
		if e < 1e-18 {
			break
		}
		s += e * math.Sin(float64(k)*theta) / float64(k)
	}
	return 4 / math.Pi * s
}

// Square is the square wave: 1 on (0, pi), -1 on (pi, 2 pi), 0 at 0 and pi.
func Square(theta float64) float64 {
	theta = math.Mod(theta, 2*math.Pi)
	if theta < 0 {
		theta += 2 * math.Pi
	}
	switch {
	case theta == 0 || theta == math.Pi:
		return 0
	case theta < math.Pi:
		return 1
	default:
		return -1
	}
}

// HeatKernel returns H_t(theta) = 1 + 2 sum_{n >= 1} exp(-n^2 t) cos(n theta).
func HeatKernel(t, theta float64) float64 {
	s := 1.0
	for n := 1; ; n++ {
		e := math.Exp(-float64(n*n) * t)
		if e < 1e-18 {
			break
		}
		s += 2 * e * math.Cos(float64(n)*theta)
	}
	return s
}

// LeadingDigits returns d[1..9], the number of n = 1, ..., N for which 2^n
// begins with the digit d, computed exactly with big integers.
func LeadingDigits(N int) [10]int {
	var d [10]int
	p := big.NewInt(1)
	two := big.NewInt(2)
	for n := 1; n <= N; n++ {
		p.Mul(p, two)
		d[p.String()[0]-'0']++
	}
	return d
}
