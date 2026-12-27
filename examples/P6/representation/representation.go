// Package representation computes the martingale representations of
// Chapter 8 of volume P6, Stochastic Calculus: the integrands of the
// formula of Clark and Ocone in closed form and by simulation, the Hermite
// polynomials of probability, and the chaos expansion of exp(B_1 - 1/2) cut
// at a finite order.
//
// The generator is SplitMix64 with the Box-Muller transform, the same as in
// examples/P6/weaksolutions, so that the figure programs of the chapter can
// draw the same paths.
package representation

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

// Increments returns an even number n of independent normal numbers with
// the mean 0 and the variance h, in the order of the generator.
func (s *Source) Increments(n int, h float64) []float64 {
	w := make([]float64, n)
	sd := math.Sqrt(h)
	for k := 0; k < n; k += 2 {
		z, y := s.Normals()
		w[k], w[k+1] = sd*z, sd*y
	}
	return w
}

// Path returns a Brownian path from 0 at the points k t/steps, k = 0, ...,
// steps, for an even number of steps.
func (s *Source) Path(steps int, t float64) []float64 {
	w := s.Increments(steps, t/float64(steps))
	x := make([]float64, steps+1)
	for k, d := range w {
		x[k+1] = x[k] + d
	}
	return x
}

// Integrand is a process H_s = h(s, B_s) given by a function of the time
// and the value of the path.
type Integrand func(s, b float64) float64

// LeftSums returns the running left sums of int h(s, B_s) dB_s along a path
// b on the grid k t/steps of [0, t], one value for each point of the grid.
func LeftSums(h Integrand, b []float64, t float64) []float64 {
	n := len(b) - 1
	dt := t / float64(n)
	out := make([]float64, n+1)
	// region leftsums
	for k := 0; k < n; k++ {
		out[k+1] = out[k] + h(float64(k)*dt, b[k])*(b[k+1]-b[k])
	}
	// endregion
	return out
}

// Cube is the integrand 3(B_s^2 + 1 - s) of B_1^3 on [0, 1].
func Cube(s, b float64) float64 { return 3 * (b*b + 1 - s) }

// CubeMartingale is E[B_1^3 | F_s] = B_s^3 + 3(1 - s) B_s.
func CubeMartingale(s, b float64) float64 { return b*b*b + 3*(1-s)*b }

// Fourth is the integrand 4 B_s^3 + 12 (1 - s) B_s of B_1^4 on [0, 1].
func Fourth(s, b float64) float64 { return 4*b*b*b + 12*(1-s)*b }

// Exp is the integrand exp(B_s + (1 - s)/2) of exp(B_1) on [0, 1].
func Exp(s, b float64) float64 { return math.Exp(b + (1-s)/2) }

// Phi is the standard normal distribution function.
func Phi(x float64) float64 { return 0.5 * math.Erfc(-x/math.Sqrt2) }

// Density is the standard normal density.
func Density(x float64) float64 { return math.Exp(-x*x/2) / math.Sqrt(2*math.Pi) }

// Digital is the integrand phi(B_t / sqrt(1 - t)) / sqrt(1 - t) of the
// indicator of {B_1 > 0} on [0, 1), with the martingale Phi(B_t/sqrt(1 - t)).
func Digital(t, b float64) float64 {
	r := math.Sqrt(1 - t)
	return Density(b/r) / r
}

// DigitalMartingale is P(B_1 > 0 | F_t) = Phi(B_t / sqrt(1 - t)) for t < 1.
func DigitalMartingale(t, b float64) float64 { return Phi(b / math.Sqrt(1-t)) }

// MaxIntegrand is the integrand 2(1 - Phi((S_t - B_t)/sqrt(1 - t))) of the
// maximum of B on [0, 1], where S_t is the running maximum.
func MaxIntegrand(t, s, b float64) float64 {
	return 2 * (1 - Phi((s-b)/math.Sqrt(1-t)))
}

// Conditional estimates E[g(B_1) | B_t = b] by the mean of g(b + sqrt(1 - t) Z)
// over n standard normal Z, an even number, and returns the mean with its
// standard error. With g the derivative of f this is the integrand
// E[D_t F | F_t] of F = f(B_1) by simulation.
func Conditional(g func(float64) float64, t, b float64, n int, src *Source) (float64, float64) {
	r := math.Sqrt(1 - t)
	var s1, s2 float64
	// region conditional
	for k := 0; k < n; k += 2 {
		z, y := src.Normals()
		for _, x := range [2]float64{z, y} {
			v := g(b + r*x)
			s1 += v
			s2 += v * v
		}
	}
	// endregion
	m := s1 / float64(n)
	return m, math.Sqrt((s2/float64(n) - m*m) / float64(n))
}

// Hermite returns He_n(x), the Hermite polynomial of probability, by the
// recurrence He_{k+1} = x He_k - k He_{k-1} from He_0 = 1 and He_1 = x.
func Hermite(n int, x float64) float64 {
	if n == 0 {
		return 1
	}
	// region hermite
	prev, cur := 1.0, x
	for k := 1; k < n; k++ {
		prev, cur = cur, x*cur-float64(k)*prev
	}
	// endregion
	return cur
}

// HermiteCoefficients returns the coefficients c_0, ..., c_n of He_n(x) =
// sum c_j x^j, by the same recurrence on coefficient vectors.
func HermiteCoefficients(n int) []float64 {
	prev, cur := []float64{1}, []float64{0, 1}
	if n == 0 {
		return prev
	}
	for k := 1; k < n; k++ {
		next := make([]float64, k+2)
		for j, c := range cur {
			next[j+1] += c
		}
		for j, c := range prev {
			next[j] -= float64(k) * c
		}
		prev, cur = cur, next
	}
	return cur
}

// Factorial returns n! as a float64.
func Factorial(n int) float64 {
	f := 1.0
	for k := 2; k <= n; k++ {
		f *= float64(k)
	}
	return f
}

// PartialE returns sum_{k <= n} 1/k!, the variance of the expansion of
// exp(B_1 - 1/2) cut at the order n.
func PartialE(n int) float64 {
	var s float64
	for k := 0; k <= n; k++ {
		s += 1 / Factorial(k)
	}
	return s
}

// Tail returns sum_{k > n} 1/k!, the square of the error in L^2 of the
// expansion of exp(B_1 - 1/2) cut at the order n, summed directly so that
// it keeps its digits for large n.
func Tail(n int) float64 {
	var s float64
	for k := n + 1; k <= n+40; k++ {
		s += 1 / Factorial(k)
	}
	return s
}

// ChaosCut returns sum_{k <= n} He_k(x)/k!, the expansion of exp(x - 1/2)
// cut at the order n, for x = B_1.
func ChaosCut(n int, x float64) float64 {
	var s float64
	// region chaoscut
	prev, cur := 1.0, x
	s = 1
	if n >= 1 {
		s += x
	}
	for k := 1; k < n; k++ {
		prev, cur = cur, x*cur-float64(k)*prev
		s += cur / Factorial(k+1)
	}
	// endregion
	return s
}

// CutError estimates the error in L^2 of the expansion cut at the order n,
// (E (exp(B_1 - 1/2) - ChaosCut(n, B_1))^2)^(1/2), from m values of B_1, an
// even number, and returns the estimate with the standard error of the mean
// square.
func CutError(n, m int, src *Source) (float64, float64) {
	var s1, s2 float64
	for k := 0; k < m; k += 2 {
		z, y := src.Normals()
		for _, x := range [2]float64{z, y} {
			d := math.Exp(x-0.5) - ChaosCut(n, x)
			s1 += d * d
			s2 += d * d * d * d
		}
	}
	ms := s1 / float64(m)
	return math.Sqrt(ms), math.Sqrt((s2/float64(m) - ms*ms) / float64(m))
}
