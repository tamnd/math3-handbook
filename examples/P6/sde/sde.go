// Package sde solves stochastic differential equations dX = b(X) dt +
// sigma(X) dB numerically. It has the scheme of Euler and Maruyama in d
// dimensions with m Brownian motions, the scheme of Milstein in d dimensions
// with one Brownian motion, Picard iterates on a grid, and exact samplers of
// geometric Brownian motion and the Ornstein-Uhlenbeck process. It goes with
// Chapter 5 of volume P6, Stochastic Calculus.
//
// The generator is SplitMix64 with the Box-Muller transform, the same as in
// examples/P6/itointegral and examples/P6/itoformula.
package sde

import (
	"math"
)

// Source is a SplitMix64 generator.
type Source struct {
	state uint64
}

// NewSource returns a generator with the given seed.
func NewSource(seed uint64) *Source {
	return &Source{state: seed}
}

// Uint64 returns the next 64 random bits.
func (s *Source) Uint64() uint64 {
	s.state += 0x9e3779b97f4a7c15
	z := s.state
	z = (z ^ (z >> 30)) * 0xbf58476d1ce4e5b9
	z = (z ^ (z >> 27)) * 0x94d049bb133111eb
	return z ^ (z >> 31)
}

// Uniform returns a number in the open interval (0, 1).
func (s *Source) Uniform() float64 {
	return (float64(s.Uint64()>>11) + 0.5) / (1 << 53)
}

// Normals returns two independent standard normal numbers by Box-Muller.
func (s *Source) Normals() (float64, float64) {
	u, v := s.Uniform(), s.Uniform()
	r := math.Sqrt(-2 * math.Log(u))
	return r * math.Cos(2*math.Pi*v), r * math.Sin(2*math.Pi*v)
}

// Increments returns n increments of a Brownian motion over steps of length
// h, for an even n.
func (s *Source) Increments(n int, h float64) []float64 {
	w := make([]float64, n)
	sd := math.Sqrt(h)
	for k := 0; k < n; k += 2 {
		z, y := s.Normals()
		w[k] = sd * z
		if k+1 < n {
			w[k+1] = sd * y
		}
	}
	return w
}

// Field is a map from R^d to R^d, such as the drift b.
type Field func(x []float64) []float64

// Matrix is a map from R^d to the d x m matrices, such as the diffusion
// coefficient sigma.
type Matrix func(x []float64) [][]float64

// EulerMaruyama returns the scheme of Euler and Maruyama with the step h at
// the times k h, k = 0, ..., n, where dB[k] holds the m increments of the
// Brownian motion over the k-th step.
func EulerMaruyama(b Field, sigma Matrix, x0 []float64, h float64, dB [][]float64) [][]float64 {
	d := len(x0)
	out := make([][]float64, len(dB)+1)
	out[0] = append([]float64(nil), x0...)
	// region euler
	for k, w := range dB {
		x, y := out[k], make([]float64, d)
		drift, s := b(x), sigma(x)
		for i := range y {
			y[i] = x[i] + drift[i]*h // the drift frozen on the step
			for j := range w {
				y[i] += s[i][j] * w[j] // the noise frozen on the step
			}
		}
		out[k+1] = y
	}
	// endregion
	return out
}

// Milstein returns the scheme of Milstein for one Brownian motion, so that
// sigma(x) is a vector of R^d. The field dsig is the derivative of sigma in
// the direction sigma, (D sigma)(x) sigma(x).
func Milstein(b, sigma, dsig Field, x0 []float64, h float64, dB []float64) [][]float64 {
	d := len(x0)
	out := make([][]float64, len(dB)+1)
	out[0] = append([]float64(nil), x0...)
	// region milstein
	for k, w := range dB {
		x, y := out[k], make([]float64, d)
		drift, s, c := b(x), sigma(x), dsig(x)
		for i := range y {
			y[i] = x[i] + drift[i]*h + s[i]*w + 0.5*c[i]*(w*w-h)
		}
		out[k+1] = y
	}
	// endregion
	return out
}

// Picard returns the Picard iterates X^0, ..., X^n of the scalar equation
// dX = b(X) dt + sigma(X) dB from x0, on the grid with the step h, with left
// sums in place of the integrals. X^0 is the constant x0.
func Picard(b, sigma func(float64) float64, x0, h float64, dB []float64, n int) [][]float64 {
	iter := make([][]float64, n+1)
	iter[0] = make([]float64, len(dB)+1)
	for k := range iter[0] {
		iter[0][k] = x0
	}
	// region picard
	for i := 1; i <= n; i++ {
		prev, next := iter[i-1], make([]float64, len(dB)+1)
		next[0] = x0
		for k, w := range dB {
			next[k+1] = next[k] + b(prev[k])*h + sigma(prev[k])*w
		}
		iter[i] = next
	}
	// endregion
	return iter
}

// GBMMeanMedian returns the mean s0 e^{mu t} and the median
// s0 e^{(mu - sigma^2/2) t} of geometric Brownian motion at the time t.
func GBMMeanMedian(s0, mu, sigma, t float64) (mean, median float64) {
	return s0 * math.Exp(mu*t), s0 * math.Exp((mu-sigma*sigma/2)*t)
}

// GBMExact returns s0 exp((mu - sigma^2/2) t + sigma B_t) at the times k h,
// k = 0, ..., n, from the increments of B.
func GBMExact(s0, mu, sigma, h float64, dB []float64) []float64 {
	out := make([]float64, len(dB)+1)
	out[0] = s0
	var b float64
	for k, w := range dB {
		b += w
		t := float64(k+1) * h
		out[k+1] = s0 * math.Exp((mu-sigma*sigma/2)*t+sigma*b)
	}
	return out
}

// OUExact returns the Ornstein-Uhlenbeck process dX = -theta X dt + sigma dB
// from x0 at the times k h, k = 0, ..., n, by its exact transition: given
// X_t, the value X_{t+h} is normal with the mean e^{-theta h} X_t and the
// variance sigma^2 (1 - e^{-2 theta h}) / (2 theta).
func OUExact(s *Source, theta, sigma, x0, h float64, n int) []float64 {
	a := math.Exp(-theta * h)
	sd := sigma * math.Sqrt((1-a*a)/(2*theta))
	out := make([]float64, n+1)
	out[0] = x0
	for k := 0; k < n; k += 2 {
		z, y := s.Normals()
		out[k+1] = a*out[k] + sd*z
		if k+2 <= n {
			out[k+2] = a*out[k+1] + sd*y
		}
	}
	return out
}

// OUVariance returns the sample mean and variance of X_t over the given
// number of exact paths from x0 with the step h.
func OUVariance(s *Source, theta, sigma, x0, t, h float64, paths int) (mean, variance float64) {
	n := int(math.Round(t / h))
	var sum, sum2 float64
	for i := 0; i < paths; i++ {
		x := OUExact(s, theta, sigma, x0, h, n)[n]
		sum += x
		sum2 += x * x
	}
	p := float64(paths)
	mean = sum / p
	return mean, (sum2 - p*mean*mean) / (p - 1)
}

// GBMErrors returns, for each h = 2^{-k} with k in ks, the strong errors
// (E |S_T - X^h_T|^2)^{1/2} at the time T of the schemes of Euler and
// Maruyama and of Milstein for dS = mu S dt + sigma S dB, estimated over the
// given number of paths. All the schemes of one path read the same Brownian
// increments on the finest grid, summed over the coarser steps.
func GBMErrors(s *Source, s0, mu, sigma, t float64, ks []int, paths int) (euler, milstein []float64) {
	kmax := 0
	for _, k := range ks {
		if k > kmax {
			kmax = k
		}
	}
	fine := 1 << kmax
	b := func(x []float64) []float64 { return []float64{mu * x[0]} }
	sig := func(x []float64) []float64 { return []float64{sigma * x[0]} }
	dsig := func(x []float64) []float64 { return []float64{sigma * sigma * x[0]} }
	mat := func(x []float64) [][]float64 { return [][]float64{{sigma * x[0]}} }
	se, sm := make([]float64, len(ks)), make([]float64, len(ks))
	for p := 0; p < paths; p++ {
		w := s.Increments(fine, t/float64(fine))
		var bt float64
		for _, v := range w {
			bt += v
		}
		exact := s0 * math.Exp((mu-sigma*sigma/2)*t+sigma*bt)
		for i, k := range ks {
			n, r := 1<<k, 1<<(kmax-k)
			h := t / float64(n)
			dB, dBm := make([][]float64, n), make([]float64, n)
			for j := 0; j < n; j++ {
				var sum float64
				for _, v := range w[j*r : (j+1)*r] {
					sum += v
				}
				dB[j], dBm[j] = []float64{sum}, sum
			}
			xe := EulerMaruyama(b, mat, []float64{s0}, h, dB)[n][0]
			xm := Milstein(b, sig, dsig, []float64{s0}, h, dBm)[n][0]
			se[i] += (xe - exact) * (xe - exact)
			sm[i] += (xm - exact) * (xm - exact)
		}
	}
	euler, milstein = make([]float64, len(ks)), make([]float64, len(ks))
	for i := range ks {
		euler[i] = math.Sqrt(se[i] / float64(paths))
		milstein[i] = math.Sqrt(sm[i] / float64(paths))
	}
	return euler, milstein
}

// EulerGBMError returns the exact strong error (E |S_T - X^h_T|^2)^{1/2} of
// the scheme of Euler and Maruyama for geometric Brownian motion with n
// steps, from the product formula X^h_T = s0 prod (1 + mu h + sigma dB_k).
func EulerGBMError(s0, mu, sigma, t float64, n int) float64 {
	h := t / float64(n)
	nf := float64(n)
	ss := math.Exp((2*mu + sigma*sigma) * t)
	sx := math.Exp(mu*t) * math.Pow(1+(mu+sigma*sigma)*h, nf)
	xx := math.Pow((1+mu*h)*(1+mu*h)+sigma*sigma*h, nf)
	return s0 * math.Sqrt(ss-2*sx+xx)
}

// Slope returns the least squares slope of log e against log h.
func Slope(h, e []float64) float64 {
	var sx, sy, sxx, sxy float64
	for i := range h {
		x, y := math.Log(h[i]), math.Log(e[i])
		sx += x
		sy += y
		sxx += x * x
		sxy += x * y
	}
	n := float64(len(h))
	return (n*sxy - sx*sy) / (n*sxx - sx*sx)
}
