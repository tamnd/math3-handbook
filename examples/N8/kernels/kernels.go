// Package kernels computes the numbers of N8 Chapter 2: the Dirichlet, Fejer
// and Poisson kernels, the Cesaro and Abel means of a series, and the peak of
// the partial sums of the square wave (alg:fejr-kernels, alg:fejr-means and
// alg:fejr-gibbs).
//
// Dirichlet, Fejer and Poisson evaluate the kernels by their closed forms
//
//	D_N(t) = sin((N + 1/2) t) / sin(t/2),
//	F_N(t) = sin^2((N + 1) t / 2) / ((N + 1) sin^2(t/2)),
//	P_r(t) = (1 - r^2) / (1 - 2 r cos t + r^2),
//
// with the values 2N + 1 and N + 1 at t = 0. Mean returns the mean of a kernel
// over [-pi, pi] by the midpoint rule, and Lebesgue the mean of |D_N|.
//
// Cesaro returns the means sigma_N = (s_0 + ... + s_N) / (N + 1) of the partial
// sums s_n of a series, and Abel returns the sum of a_n r^n.
//
// Square returns the partial sum S_N f(x) of the square wave f = sign on
// (-pi, pi), whose Fourier series is (4/pi) times the sum of sin(kx)/k over the
// odd k. SquareFejer and SquareAbel return its Fejer mean and its Abel mean.
// GibbsPeak finds the first positive zero of the derivative of S_N f by
// Newton's method, and returns the place and the value of the peak.
package kernels

import "math"

// region kernels
func Dirichlet(n int, t float64) float64 {
	s := math.Sin(t / 2)
	if math.Abs(s) < 1e-12 {
		return float64(2*n + 1)
	}
	return math.Sin((float64(n)+0.5)*t) / s
}

func Fejer(n int, t float64) float64 {
	s := math.Sin(t / 2)
	if math.Abs(s) < 1e-12 {
		return float64(n + 1)
	}
	u := math.Sin(float64(n+1) * t / 2)
	return u * u / (float64(n+1) * s * s)
}

func Poisson(r, t float64) float64 {
	return (1 - r*r) / (1 - 2*r*math.Cos(t) + r*r)
}

// endregion

// Mean returns the mean of k over [-pi, pi] by the midpoint rule with m
// points.
func Mean(k func(float64) float64, m int) float64 {
	s := 0.0
	for i := 0; i < m; i++ {
		s += k(-math.Pi + 2*math.Pi*(float64(i)+0.5)/float64(m))
	}
	return s / float64(m)
}

// Lebesgue returns L_N, the mean of |D_N| over [-pi, pi]. It splits [0, pi]
// at the zeros 2 pi j / (2N + 1) and uses Simpson's rule with m steps (m even)
// on each piece, where D_N has one sign.
func Lebesgue(n, m int) float64 {
	total := 0.0
	for j := 0; j <= n; j++ {
		a := 2 * math.Pi * float64(j) / float64(2*n+1)
		b := math.Min(2*math.Pi*float64(j+1)/float64(2*n+1), math.Pi)
		h := (b - a) / float64(m)
		s := math.Abs(Dirichlet(n, a)) + math.Abs(Dirichlet(n, b))
		for i := 1; i < m; i++ {
			c := 2.0
			if i%2 == 1 {
				c = 4
			}
			s += c * math.Abs(Dirichlet(n, a+float64(i)*h))
		}
		total += s * h / 3
	}
	return total / math.Pi
}

// Cesaro returns sigma_0, ..., sigma_{n-1} for the terms a_0, ..., a_{n-1}.
func Cesaro(a []float64) []float64 {
	// region means
	sigma := make([]float64, len(a))
	s, sum := 0.0, 0.0 // s is s_N, sum is s_0 + ... + s_N
	for n, an := range a {
		s += an
		sum += s
		sigma[n] = sum / float64(n+1)
	}
	return sigma
	// endregion
}

// Abel returns the sum of a_n r^n over the given terms, by Horner's rule.
func Abel(a []float64, r float64) float64 {
	v := 0.0
	for n := len(a) - 1; n >= 0; n-- {
		v = v*r + a[n]
	}
	return v
}

// Square returns S_N f(x) for the square wave.
func Square(n int, x float64) float64 {
	s := 0.0
	for k := 1; k <= n; k += 2 {
		s += math.Sin(float64(k)*x) / float64(k)
	}
	return 4 / math.Pi * s
}

// SquareFejer returns the Fejer mean sigma_N f(x) of the square wave.
func SquareFejer(n int, x float64) float64 {
	s := 0.0
	for k := 1; k <= n; k += 2 {
		s += (1 - float64(k)/float64(n+1)) * math.Sin(float64(k)*x) / float64(k)
	}
	return 4 / math.Pi * s
}

// SquareAbel returns the Abel mean of the square wave at radius r, the sum
// of (4/pi) r^k sin(kx)/k over the odd k, cut where r^k < 1e-17.
func SquareAbel(r, x float64) float64 {
	s := 0.0
	for k, rk := 1, r; rk > 1e-17; k, rk = k+2, rk*r*r {
		s += rk * math.Sin(float64(k)*x) / float64(k)
	}
	return 4 / math.Pi * s
}

// GibbsPeak returns the first positive zero x of the derivative of S_N f
// for the square wave, and the value S_N f(x).
func GibbsPeak(n int) (x, peak float64) {
	// region gibbs
	x = 3 / float64(n+1) // a first guess near pi/(N + 1)
	for step := 0; step < 50; step++ {
		d1, d2 := 0.0, 0.0 // the first and second derivatives
		for k := 1; k <= n; k += 2 {
			d1 += math.Cos(float64(k) * x)
			d2 -= float64(k) * math.Sin(float64(k)*x)
		}
		dx := d1 / d2
		x -= dx
		if math.Abs(dx) < 1e-15*x {
			break
		}
	}
	return x, Square(n, x)
	// endregion
}

// Si returns the sine integral of x, the integral of sin(t)/t over [0, x],
// by Simpson's rule with m steps (m even).
func Si(x float64, m int) float64 {
	h := x / float64(m)
	f := func(t float64) float64 {
		if t == 0 {
			return 1
		}
		return math.Sin(t) / t
	}
	s := f(0) + f(x)
	for i := 1; i < m; i++ {
		c := 2.0
		if i%2 == 1 {
			c = 4
		}
		s += c * f(float64(i)*h)
	}
	return s * h / 3
}
