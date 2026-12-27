// Package localtime computes the local times of Chapter 9 of volume P6,
// Stochastic Calculus: the occupation estimates of the local time of a
// Brownian path, the local time of a path on a grid from Tanaka's formula,
// the map of Skorokhod and reflected paths, and the walk that checks the
// means of the theorem of Ray and Knight.
//
// The generator is SplitMix64 with the Box-Muller transform, the same as in
// examples/P6/weaksolutions, so that the figure programs of the chapter can
// draw the same paths.
package localtime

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

// Path returns a Brownian path from 0 at the points k t/steps, k = 0, ...,
// steps, for an even number of steps.
func (s *Source) Path(steps int, t float64) []float64 {
	x := make([]float64, steps+1)
	sd := math.Sqrt(t / float64(steps))
	for k := 0; k < steps; k += 2 {
		z, y := s.Normals()
		x[k+1] = x[k] + sd*z
		x[k+2] = x[k+1] + sd*y
	}
	return x
}

// Sgn returns 1 for x > 0 and -1 for x <= 0.
func Sgn(x float64) float64 {
	if x > 0 {
		return 1
	}
	return -1
}

// Occupation returns the estimate (1/(2 eps)) h #{k < n : |x_k - a| < eps}
// of the local time at the level a of a path x with n steps of length h.
func Occupation(x []float64, h, a, eps float64) float64 {
	count := 0
	// region occupation
	for k := 0; k+1 < len(x); k++ {
		if math.Abs(x[k]-a) < eps {
			count++
		}
	}
	// endregion
	return float64(count) * h / (2 * eps)
}

// TanakaLocalTime returns, at each point of the grid, the left sums of
// Tanaka's formula |x_k - a| - |x_0 - a| - sum_{j < k} sgn(x_j - a)
// (x_{j+1} - x_j). Each term is at least 0, and it is not 0 only on a step
// that crosses the level a or leaves it.
func TanakaLocalTime(x []float64, a float64) []float64 {
	l := make([]float64, len(x))
	// region tanaka
	for k := 0; k+1 < len(x); k++ {
		d := math.Abs(x[k+1]-a) - math.Abs(x[k]-a) - Sgn(x[k]-a)*(x[k+1]-x[k])
		l[k+1] = l[k] + d
	}
	// endregion
	return l
}

// Skorokhod returns the map of Skorokhod of a sequence y with y_0 >= 0:
// l_k = max(0, max_{j <= k} (-y_j)) and z_k = y_k + l_k.
func Skorokhod(y []float64) (z, l []float64) {
	z = make([]float64, len(y))
	l = make([]float64, len(y))
	// region skorokhod
	m := 0.0
	for k, v := range y {
		m = math.Max(m, -v)
		l[k] = m
		z[k] = v + m
	}
	// endregion
	return z, l
}

// Reflected returns a reflected Brownian path on the grid, the map of
// Skorokhod z of a Brownian path from 0, together with its pushing term l.
func Reflected(s *Source, steps int, t float64) (z, l []float64) {
	return Skorokhod(s.Path(steps, t))
}

// Levy returns, for a path x, the running maximum S and the process S - x.
func Levy(x []float64) (gap, max []float64) {
	gap = make([]float64, len(x))
	max = make([]float64, len(x))
	m := math.Inf(-1)
	for k, v := range x {
		m = math.Max(m, v)
		max[k] = m
		gap[k] = m - v
	}
	return gap, max
}

// Phi is the standard normal distribution function.
func Phi(x float64) float64 {
	return 0.5 * math.Erfc(-x/math.Sqrt2)
}

// ExpectedLocalTime returns E L^a_t = E|B_t - a| - |a| for a Brownian
// motion B from 0 and t > 0.
func ExpectedLocalTime(a, t float64) float64 {
	r := math.Sqrt(t)
	u := a / r
	density := math.Exp(-u*u/2) / math.Sqrt(2*math.Pi)
	return 2*r*density + a*(2*Phi(u)-1) - math.Abs(a)
}

// EstimateMean returns the mean of the occupation estimate at the time t
// for the band of half width eps, the average of E L^a_t over the levels a
// in (-eps, eps), by Simpson's rule on each half of the band.
func EstimateMean(eps, t float64) float64 {
	const m = 2000
	h := eps / m
	sum := 0.0
	for k := 0; k <= m; k++ {
		w := 2.0
		if k == 0 || k == m {
			w = 1
		} else if k%2 == 1 {
			w = 4
		}
		sum += w * ExpectedLocalTime(float64(k)*h, t)
	}
	// The function is even in a, so the integral over (-eps, eps) is
	// twice the integral over (0, eps).
	return 2 * sum * h / 3 / (2 * eps)
}

// Estimates returns, for each of the given number of Brownian paths on
// [0, 1] with the given number of steps, the occupation estimates at the
// level 0 for the half widths eps, followed by the value of Tanaka's sum.
func Estimates(s *Source, paths, steps int, eps []float64) [][]float64 {
	h := 1 / float64(steps)
	out := make([][]float64, paths)
	for i := range out {
		x := s.Path(steps, 1)
		row := make([]float64, len(eps)+1)
		for j, e := range eps {
			row[j] = Occupation(x, h, 0, e)
		}
		row[len(eps)] = TanakaLocalTime(x, 0)[steps]
		out[i] = row
	}
	return out
}

// RayKnight runs the walk with steps +1 and -1 from 0, held at 0 instead of
// a step down from 0, until it reaches n. It returns delta times the number
// of visits to each site j = 0, ..., n, with delta = 1/n: the estimate of
// the profile a -> L^a_{T_1} at the levels a = j/n. A step down from 0 of
// the free walk starts an excursion below 0 that comes back to 0 and visits
// no site above 0, so the walk held at 0 visits the sites j >= 0 as often as
// the free walk does.
func RayKnight(s *Source, n int) []float64 {
	v := make([]float64, n+1)
	delta := 1 / float64(n)
	j := 0
	// region rayknight
	for j < n {
		v[j] += delta
		if s.Uniform() >= 0.5 {
			j++
		} else if j > 0 {
			j--
		}
	}
	// endregion
	return v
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
