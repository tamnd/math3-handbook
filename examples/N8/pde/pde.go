// Package pde computes the examples of N8 Chapter 12: the heat equation
// (alg:fpde-heat), the wave equation (alg:fpde-wave) and the free Schrodinger
// equation (alg:fpde-schrodinger) on the line, by the fast Fourier transform
// on a large interval.
//
// A function on the line is given by its N samples at x_j = -L/2 + j L/N,
// j = 0, ..., N-1, with N a power of 2. The discrete transform sees the
// function as one with period L, so its frequencies are the multiples of 1/L.
// Each solution multiplies the transform by a function of the frequency.
//
// The package also has the closed forms of the chapter: the heat kernel, the
// temperature that starts as the indicator of an interval, the Poisson kernel
// for the half-plane, and a Gaussian wave packet.
package pde

import (
	"math"
	"math/cmplx"
)

// fft returns the sums over j of x_j exp(sign 2 pi i j k / N), for N = len(x) a power
// of 2, by the even and the odd entries.
func fft(x []complex128, sign float64) []complex128 {
	n := len(x)
	if n == 1 {
		return []complex128{x[0]}
	}
	even := make([]complex128, n/2)
	odd := make([]complex128, n/2)
	for j := range even {
		even[j], odd[j] = x[2*j], x[2*j+1]
	}
	a, b := fft(even, sign), fft(odd, sign)
	y := make([]complex128, n)
	for k := range a {
		w := cmplx.Rect(1, sign*2*math.Pi*float64(k)/float64(n)) * b[k]
		y[k], y[k+n/2] = a[k]+w, a[k]-w
	}
	return y
}

// Forward returns the discrete transform of the samples f.
func Forward(f []complex128) []complex128 { return fft(f, -1) }

// Backward inverts Forward.
func Backward(c []complex128) []complex128 {
	f := fft(c, 1)
	for j := range f {
		f[j] /= complex(float64(len(f)), 0)
	}
	return f
}

// Freq returns the frequency of the index k: k/L for k <= N/2, and (k-N)/L
// for k > N/2.
func Freq(k, n int, length float64) float64 {
	if k > n/2 {
		k -= n
	}
	return float64(k) / length
}

// Points returns the n points -L/2 + j L/n.
func Points(n int, length float64) []float64 {
	x := make([]float64, n)
	for j := range x {
		x[j] = -length/2 + float64(j)*length/float64(n)
	}
	return x
}

// Sample returns the samples of f at the points x.
func Sample(f func(float64) complex128, x []float64) []complex128 {
	y := make([]complex128, len(x))
	for j, v := range x {
		y[j] = f(v)
	}
	return y
}

// Heat returns the solution at the time t of u_t = u_xx with the samples f.
func Heat(f []complex128, length, t float64) []complex128 {
	// region heat
	c := Forward(f)
	for k := range c {
		xi := Freq(k, len(c), length)
		c[k] *= complex(math.Exp(-4*math.Pi*math.Pi*t*xi*xi), 0)
	}
	u := Backward(c)
	// endregion
	return u
}

// Wave returns the solution at the time t of u_tt = u_xx with the samples f
// of the initial values and g of the initial velocities.
func Wave(f, g []complex128, length, t float64) []complex128 {
	// region wave
	c, d := Forward(f), Forward(g)
	for k := range c {
		w := 2 * math.Pi * math.Abs(Freq(k, len(c), length))
		s := t
		if w > 0 {
			s = math.Sin(w*t) / w
		}
		c[k] = complex(math.Cos(w*t), 0)*c[k] + complex(s, 0)*d[k]
	}
	u := Backward(c)
	// endregion
	return u
}

// Schrodinger returns the solution at the time t of i u_t + u_xx = 0 with the
// samples f.
func Schrodinger(f []complex128, length, t float64) []complex128 {
	// region schrodinger
	c := Forward(f)
	for k := range c {
		xi := Freq(k, len(c), length)
		c[k] *= cmplx.Exp(complex(0, -4*math.Pi*math.Pi*t*xi*xi))
	}
	u := Backward(c)
	// endregion
	return u
}

// Norm returns the L^2 norm of the samples u, by the trapezoid rule.
func Norm(u []complex128, length float64) float64 {
	s := 0.0
	for _, v := range u {
		s += real(v)*real(v) + imag(v)*imag(v)
	}
	return math.Sqrt(s * length / float64(len(u)))
}

// MaxError returns the largest |u_j - v(x_j)|.
func MaxError(u []complex128, x []float64, v func(float64) complex128) float64 {
	e := 0.0
	for j := range u {
		e = math.Max(e, cmplx.Abs(u[j]-v(x[j])))
	}
	return e
}

// HeatKernel returns K_t(x) on R^n for r = |x|.
func HeatKernel(n int, r, t float64) float64 {
	return math.Pow(4*math.Pi*t, -float64(n)/2) * math.Exp(-r*r/(4*t))
}

// GaussianHeat is the solution of the heat equation that starts as
// exp(-pi x^2).
func GaussianHeat(x, t float64) float64 {
	w := 1 + 4*math.Pi*t
	return math.Exp(-math.Pi*x*x/w) / math.Sqrt(w)
}

// BoxHeat is the temperature that starts as the indicator of [-1, 1]. The
// complementary error function keeps the small values far out.
func BoxHeat(x, t float64) float64 {
	s := 2 * math.Sqrt(t)
	x = math.Abs(x)
	return (math.Erfc((x-1)/s) - math.Erfc((x+1)/s)) / 2
}

// HalfPlaneKernel is P_y(x).
func HalfPlaneKernel(x, y float64) float64 {
	return y / (math.Pi * (x*x + y*y))
}

// Packet is the solution of the free Schrodinger equation that starts as
// exp(-pi x^2 + 2 pi i k x).
func Packet(x, t, k float64) complex128 {
	w := complex(1, 4*math.Pi*t)
	y := complex(x-4*math.Pi*k*t, 0)
	phase := complex(0, 2*math.Pi*k*x-4*math.Pi*math.Pi*k*k*t)
	return cmplx.Exp(phase-math.Pi*y*y/w) / cmplx.Sqrt(w)
}
