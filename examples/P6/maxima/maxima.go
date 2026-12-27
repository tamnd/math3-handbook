// Package maxima simulates the quantities of Lévy's characterization and of
// the inequalities of Burkholder, Davis and Gundy: the integral of the sign
// of a Brownian path, the maximum of B and of |B| on an interval, the exit
// time of (-1, 1), and the point where a planar Brownian motion leaves the
// upper half plane. It goes with Chapter 4 of volume P6, Stochastic Calculus.
//
// The generator is SplitMix64 with the Box-Muller transform, the same as in
// examples/P6/itoformula, so that the figure programs of the chapter can
// draw the same paths.
package maxima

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

// Sgn returns 1 for x > 0 and -1 for x <= 0.
func Sgn(x float64) float64 {
	if x > 0 {
		return 1
	}
	return -1
}

// SgnIntegral returns the running left sums of sgn(B) dB along a path b,
// one value for each point of the grid.
func SgnIntegral(b []float64) []float64 {
	y := make([]float64, len(b))
	// region sgn
	for k := 0; k+1 < len(b); k++ {
		y[k+1] = y[k] + Sgn(b[k])*(b[k+1]-b[k])
	}
	// endregion
	return y
}

// SgnSample returns the left sums of sgn(B) dB on [0, 1] for the given
// number of paths with the given number of steps.
func SgnSample(s *Source, paths, steps int) []float64 {
	out := make([]float64, paths)
	for i := range out {
		y := SgnIntegral(s.Path(steps, 1))
		out[i] = y[steps]
	}
	return out
}

// MeanSE returns the sample mean of xs and its standard error.
func MeanSE(xs []float64) (mean, se float64) {
	var sum, sum2 float64
	for _, x := range xs {
		sum += x
		sum2 += x * x
	}
	n := float64(len(xs))
	mean = sum / n
	return mean, math.Sqrt((sum2/n - mean*mean) / (n - 1))
}

// BridgeMax draws the maximum of a Brownian path on a step of length h,
// given its values x and y at the two ends. The maximum m of the bridge has
// P(m >= a) = exp(-2 (a - x)(a - y)/h) for a >= max(x, y), and the draw
// inverts this law.
func BridgeMax(s *Source, x, y, h float64) float64 {
	// region bridge
	d := y - x
	return (x + y + math.Sqrt(d*d-2*h*math.Log(s.Uniform()))) / 2
	// endregion
}

// Sup returns, for one path of B on [0, t] with the given number of steps,
// the maximum of B on the grid, the maximum of |B| on the grid, the maximum
// of B on [0, t], and the maximum of |B| on [0, t]. The last two take on
// each step the maximum of the bridge of B and of the bridge of -B.
func Sup(s *Source, steps int, t float64) (grid, gridAbs, sup, supAbs float64) {
	b := s.Path(steps, t)
	h := t / float64(steps)
	for k := 0; k < steps; k++ {
		x, y := b[k], b[k+1]
		grid = math.Max(grid, y)
		gridAbs = math.Max(gridAbs, math.Abs(y))
		up := BridgeMax(s, x, y, h)
		down := BridgeMax(s, -x, -y, h)
		sup = math.Max(sup, up)
		supAbs = math.Max(supAbs, math.Max(up, down))
	}
	return grid, gridAbs, sup, supAbs
}

// SupSample returns the four maxima of Sup for the given number of paths,
// as four slices.
func SupSample(s *Source, paths, steps int, t float64) (grid, gridAbs, sup, supAbs []float64) {
	grid = make([]float64, paths)
	gridAbs = make([]float64, paths)
	sup = make([]float64, paths)
	supAbs = make([]float64, paths)
	for i := 0; i < paths; i++ {
		grid[i], gridAbs[i], sup[i], supAbs[i] = Sup(s, steps, t)
	}
	return grid, gridAbs, sup, supAbs
}

// ExitTime returns the first time at which a Brownian motion from 0 leaves
// (-1, 1), on the grid of step h. After a step from x to y inside the
// interval, the path has crossed 1 in between with the probability
// exp(-2 (1 - x)(1 - y)/h), and -1 with exp(-2 (1 + x)(1 + y)/h).
func ExitTime(s *Source, h float64) float64 {
	sd := math.Sqrt(h)
	x, t := 0.0, 0.0
	for {
		z, w := s.Normals()
		for _, g := range []float64{z, w} {
			y := x + sd*g
			t += h
			if math.Abs(y) >= 1 {
				return t
			}
			// region exit
			p := math.Exp(-2*(1-x)*(1-y)/h) + math.Exp(-2*(1+x)*(1+y)/h)
			if s.Uniform() < p {
				return t
			}
			// endregion
			x = y
		}
	}
}

// ExitSample returns the exit times of (-1, 1) of the given number of paths.
func ExitSample(s *Source, paths int, h float64) []float64 {
	out := make([]float64, paths)
	for i := range out {
		out[i] = ExitTime(s, h)
	}
	return out
}

// Laplace returns the sample mean of exp(-lambda tau) over the times taus,
// and its standard error.
func Laplace(taus []float64, lambda float64) (mean, se float64) {
	v := make([]float64, len(taus))
	for i, tau := range taus {
		v[i] = math.Exp(-lambda * tau)
	}
	return MeanSE(v)
}

// LaplaceExact returns 1/cosh(sqrt(2 lambda)), the Laplace transform of the
// exit time of (-1, 1) from 0.
func LaplaceExact(lambda float64) float64 {
	return 1 / math.Cosh(math.Sqrt(2*lambda))
}

// HalfPlaneExit returns the first coordinate of the point where a planar
// Brownian motion from (x, y), y > 0, leaves the upper half plane. It runs
// the walk on spheres: from a point at the height y the path leaves the disc
// of radius y around the point at a uniform point of the circle, by rotation
// invariance, and the walk stops when the height is below eps.
func HalfPlaneExit(s *Source, x, y, eps float64) float64 {
	// region sphere
	for y >= eps {
		a := 2 * math.Pi * s.Uniform() // a uniform point of the circle
		x += y * math.Cos(a)
		y += y * math.Sin(a)
	}
	// endregion
	return x
}

// HalfPlaneSample returns the exit points of the given number of walks from
// (0, 1).
func HalfPlaneSample(s *Source, walks int, eps float64) []float64 {
	out := make([]float64, walks)
	for i := range out {
		out[i] = HalfPlaneExit(s, 0, 1, eps)
	}
	return out
}

// Fraction returns the fraction of xs with |x| <= a, and its standard error.
func Fraction(xs []float64, a float64) (p, se float64) {
	n := 0
	for _, x := range xs {
		if math.Abs(x) <= a {
			n++
		}
	}
	p = float64(n) / float64(len(xs))
	return p, math.Sqrt(p * (1 - p) / float64(len(xs)))
}

// SechIntegral returns the integral of u^(p-1)/cosh(u) over (0, upper) by
// Simpson's rule with n panels, n even. For p = 1 it tends to pi/2.
func SechIntegral(p, upper float64, n int) float64 {
	f := func(u float64) float64 {
		if u == 0 {
			if p == 1 {
				return 1
			}
			return 0
		}
		return math.Pow(u, p-1) / math.Cosh(u)
	}
	h := upper / float64(n)
	sum := f(0) + f(upper)
	for k := 1; k < n; k++ {
		w := 2.0
		if k%2 == 1 {
			w = 4
		}
		sum += w * f(float64(k)*h)
	}
	return sum * h / 3
}

// SupAbsMoment returns E (sup_{s <= 1} |B_s|)^p = 2^(1 - p/2)/Gamma(p/2) times
// the integral of u^(p-1)/cosh(u) over (0, infinity), for p >= 1.
func SupAbsMoment(p float64) float64 {
	return math.Pow(2, 1-p/2) / math.Gamma(p/2) * SechIntegral(p, 60, 60000)
}
