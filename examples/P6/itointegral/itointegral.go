// Package itointegral computes the sums that define the Ito integral of
// Brownian motion against itself, Monte Carlo checks of the Ito isometry, and
// exact samples of the Ornstein-Uhlenbeck process. It goes with Chapter 2 of
// volume P6, Stochastic Calculus.
//
// A path is sampled on a fine grid of [0, t]. The left, middle and right
// sums for int B dB on a coarser partition read the path at the left ends,
// the time midpoints and the right ends of the coarse intervals. Their limits
// are (B_t^2 - t)/2, B_t^2/2 and (B_t^2 + t)/2. The generator is SplitMix64
// with the Box-Muller transform, so that the figure programs of the chapter
// can draw the same path.
package itointegral

import (
	"errors"
	"math"
)

// ErrGrid reports a partition that does not fit the fine grid of the path.
var ErrGrid = errors.New("itointegral: the partition does not fit the grid")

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

// Path returns B at the points k t/steps, k = 0, ..., steps, for an even
// number of steps.
func (s *Source) Path(steps int, t float64) []float64 {
	b := make([]float64, steps+1)
	sd := math.Sqrt(t / float64(steps))
	for k := 1; k <= steps; k += 2 {
		z, w := s.Normals()
		b[k] = b[k-1] + sd*z
		if k+1 <= steps {
			b[k+1] = b[k] + sd*w
		}
	}
	return b
}

// Sums returns the left, middle and right sums for int B dB over the
// partition of the path grid into n equal intervals. The grid step count
// must be a multiple of 2n, so that the time midpoints are grid points.
func Sums(b []float64, n int) (left, mid, right float64, err error) {
	steps := len(b) - 1
	if n < 1 || steps%(2*n) != 0 {
		return 0, 0, 0, ErrGrid
	}
	m := steps / n
	// region sums
	for k := 0; k < n; k++ {
		lo, hi := b[k*m], b[(k+1)*m]
		d := hi - lo          // the increment B(t_{k+1}) - B(t_k)
		left += lo * d        // read at the left end t_k
		mid += b[k*m+m/2] * d // read at the time midpoint
		right += hi * d       // read at the right end t_{k+1}
	}
	// endregion
	return left, mid, right, nil
}

// Limits returns (B_t^2 - t)/2, B_t^2/2 and (B_t^2 + t)/2 for the end value
// bt = B_t.
func Limits(bt, t float64) (left, mid, right float64) {
	return (bt*bt - t) / 2, bt * bt / 2, (bt*bt + t) / 2
}

// MeanSquare estimates E(L_n)^2 for the left sum L_n of int_0^1 B dB with n
// steps from the given number of paths. It returns the mean of the squares
// and its standard error.
func MeanSquare(s *Source, n, paths int) (mean, se float64) {
	var sum, sum2 float64
	for i := 0; i < paths; i++ {
		b := s.Path(2*n, 1)
		var l float64
		for k := 0; k < n; k++ {
			l += b[2*k] * (b[2*k+2] - b[2*k])
		}
		sum += l * l
		sum2 += l * l * l * l
	}
	p := float64(paths)
	mean = sum / p
	se = math.Sqrt((sum2/p - mean*mean) / (p - 1))
	return mean, se
}

// RiemannMSE returns E(L_n - int_0^t B dB)^2 = t^2/(2n), the mean square
// error of the left sum with n equal steps.
func RiemannMSE(n int, t float64) float64 {
	return t * t / (2 * float64(n))
}

// OUMean returns the mean e^{-t} x of the Ornstein-Uhlenbeck process
// dX = -X dt + dB started at x.
func OUMean(x, t float64) float64 {
	return math.Exp(-t) * x
}

// OUVar returns the variance (1 - e^{-2t})/2 of that process at time t.
func OUVar(t float64) float64 {
	return -math.Expm1(-2*t) / 2
}

// OUPath samples the process at the points k t/steps, k = 0, ..., steps,
// from x. Each step is exact: X(s+h) = e^{-h} X(s) plus an independent
// normal with variance (1 - e^{-2h})/2.
func OUPath(s *Source, x, t float64, steps int) []float64 {
	h := t / float64(steps)
	a := math.Exp(-h)
	sd := math.Sqrt(OUVar(h))
	p := make([]float64, steps+1)
	p[0] = x
	for k := 1; k <= steps; k += 2 {
		z, w := s.Normals()
		p[k] = a*p[k-1] + sd*z
		if k+1 <= steps {
			p[k+1] = a*p[k] + sd*w
		}
	}
	return p
}

// WienerPair samples the pair (int_0^1 s dB_s, int_0^1 B_s ds) by Riemann
// sums on a grid of the given even number of steps. Both have variance 1/3.
func WienerPair(s *Source, steps int) (sdb, bds float64) {
	b := s.Path(steps, 1)
	h := 1 / float64(steps)
	for k := 0; k < steps; k++ {
		sdb += float64(k) * h * (b[k+1] - b[k])
		bds += (b[k] + b[k+1]) / 2 * h
	}
	return sdb, bds
}
