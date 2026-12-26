// Package itoformula checks Itô's formula by simulation. It computes the
// terms of the formula for f(x) = e^x along one Brownian path, Monte Carlo
// means of B_1^4, B_1^6 and e^{B_1}, paths of Bessel processes, and the
// probability that a Brownian motion in R^d leaves an annulus by the inner
// sphere. It goes with Chapter 3 of volume P6, Stochastic Calculus.
//
// The generator is SplitMix64 with the Box-Muller transform, the same as in
// examples/P6/itointegral, so that the figure programs of the chapter can
// draw the same path.
package itoformula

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

// ExpTerms returns, for f(x) = e^x and a path b on the grid of [0, t], the
// change f(B_t) - f(B_0), the left sum of f'(B) dB, and half the left sum
// of the second derivative times dt. Itô's formula says that the first is
// close to the sum of the other two on a fine grid.
func ExpTerms(b []float64, t float64) (change, first, second float64) {
	n := len(b) - 1
	h := t / float64(n)
	// region terms
	for k := 0; k < n; k++ {
		e := math.Exp(b[k])          // f'(B) = f''(B) = e^B at the left end
		first += e * (b[k+1] - b[k]) // the sum of f'(B) dB
		second += 0.5 * e * h        // the sum of f''(B) dt / 2
	}
	// endregion
	return math.Exp(b[n]) - math.Exp(b[0]), first, second
}

// Moments returns the sample means of Z^4, Z^6 and e^Z for the given number
// of standard normal draws Z, the law of B_1, with their standard errors.
func Moments(s *Source, draws int) (m, se [3]float64) {
	var sum, sum2 [3]float64
	// region moments
	for i := 0; i < draws; i += 2 {
		z, w := s.Normals()
		for _, x := range []float64{z, w} {
			x2 := x * x
			v := [3]float64{x2 * x2, x2 * x2 * x2, math.Exp(x)}
			for j := range v {
				sum[j] += v[j]
				sum2[j] += v[j] * v[j]
			}
		}
	}
	// endregion
	p := float64(draws - draws%2)
	for j := range m {
		m[j] = sum[j] / p
		se[j] = math.Sqrt((sum2[j]/p - m[j]*m[j]) / (p - 1))
	}
	return m, se
}

// DoubleFactorial returns (2k - 1)!! = 1 * 3 * ... * (2k - 1), the mean of
// Z^{2k} for a standard normal Z.
func DoubleFactorial(k int) float64 {
	p := 1.0
	for j := 1; j <= k; j++ {
		p *= float64(2*j - 1)
	}
	return p
}

// BesselPath returns R = |B| at the points k t/steps, k = 0, ..., steps, for
// a Brownian motion B in R^d that starts at (r0, 0, ..., 0).
func BesselPath(s *Source, d, steps int, t, r0 float64) []float64 {
	x := make([]float64, d)
	x[0] = r0
	sd := math.Sqrt(t / float64(steps))
	r := make([]float64, steps+1)
	r[0] = r0
	z := make([]float64, d+1)
	for k := 1; k <= steps; k++ {
		for i := 0; i < d; i += 2 {
			z[i], z[i+1] = s.Normals()
		}
		var q float64
		for i := range x {
			x[i] += sd * z[i]
			q += x[i] * x[i]
		}
		r[k] = math.Sqrt(q)
	}
	return r
}

// AnnulusExact returns the probability that a Brownian motion in R^d, d >= 2,
// started at the distance r from 0, reaches the sphere of radius a before
// the sphere of radius b, for a < r < b.
func AnnulusExact(d int, a, b, r float64) float64 {
	if d == 2 {
		return math.Log(b/r) / math.Log(b/a)
	}
	p := float64(2 - d)
	return (math.Pow(r, p) - math.Pow(b, p)) / (math.Pow(a, p) - math.Pow(b, p))
}

// Annulus estimates that probability from the given number of paths, by
// the walk on spheres: from a point at the distance rho from 0, the path
// leaves the largest ball around the point inside the annulus at a uniform
// point of its sphere, by rotation invariance. A path stops when it comes
// within eps of one of the two spheres. It returns the estimate and its
// standard error.
func Annulus(s *Source, d int, a, b, r float64, eps float64, paths int) (p, se float64) {
	x := make([]float64, d)
	u := make([]float64, d+1)
	inner := 0
	for i := 0; i < paths; i++ {
		for j := range x {
			x[j] = 0
		}
		x[0] = r
		// region annulus
		for {
			rho := 0.0
			for _, v := range x {
				rho += v * v
			}
			rho = math.Sqrt(rho)
			step := math.Min(rho-a, b-rho) // the radius of the largest ball
			if step < eps {
				if rho-a < b-rho {
					inner++
				}
				break
			}
			var q float64 // a uniform direction from d normals
			for j := 0; j < d; j += 2 {
				u[j], u[j+1] = s.Normals()
			}
			for j := 0; j < d; j++ {
				q += u[j] * u[j]
			}
			q = math.Sqrt(q)
			for j := range x {
				x[j] += step * u[j] / q
			}
		}
		// endregion
	}
	p = float64(inner) / float64(paths)
	return p, math.Sqrt(p * (1 - p) / float64(paths))
}
