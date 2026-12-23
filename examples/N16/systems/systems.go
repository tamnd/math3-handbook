// Package systems computes with the examples of N16, Chapter 1: orbits of the
// doubling map, cylinders of Markov shifts and densities by Ulam's method.
package systems

import "math"

// FloatSteps counts the doublings after which the floating point orbit of x
// under the doubling map is 0.
func FloatSteps(x float64) int {
	steps := 0
	for ; x != 0; steps++ {
		x = math.Mod(2*x, 1)
	}
	return steps
}

// region exact-orbit

// ExactOrbit returns n points of the orbit of a/q under x -> 2x mod 1.
// It returns the numerators. It needs a < q < 1<<63.
func ExactOrbit(a, q uint64, n int) []uint64 {
	orbit := make([]uint64, n)
	for i := range orbit {
		orbit[i] = a
		a *= 2
		if a >= q {
			a -= q
		}
	}
	return orbit
}

// endregion

// Period returns the order of 2 modulo the odd number q > 1, by search. It is
// the period of the orbit of a/q if a and q have no common factor.
func Period(q uint64) int {
	n := 1
	for a := 2 % q; a != 1; n++ {
		a = 2 * a % q
	}
	return n
}

// region cylinder

// Cylinder returns the measure of the cylinder [w] of the Markov shift.
func Cylinder(pi []float64, p [][]float64, w []int) float64 {
	c := pi[w[0]]
	for i := 1; i < len(w); i++ {
		c *= p[w[i-1]][w[i]]
	}
	return c
}

// endregion

// region ulam

// Ulam returns the density of Ulam's method for x -> beta*x mod 1 on n cells.
func Ulam(beta float64, n, steps int) []float64 {
	p := make([]float64, n)
	for i := range p {
		p[i] = 1 / float64(n)
	}
	for ; steps > 0; steps-- {
		next := make([]float64, n)
		for i, mass := range p {
			u, v := beta*float64(i), beta*float64(i+1)
			for j := math.Floor(u); j < v; j++ {
				part := math.Min(v, j+1) - math.Max(u, j)
				next[int(j)%n] += mass * part / beta
			}
		}
		p = next
	}
	for i := range p {
		p[i] *= float64(n)
	}
	return p
}

// endregion

// Parry returns the invariant density of x -> beta*x mod 1 by the formula of
// Parry with the given number of terms, and the points where it can jump.
func Parry(beta float64, terms int) (density func(float64) float64, jumps []float64) {
	var weights []float64
	total, x, w := 0.0, 1.0, 1.0
	for range terms {
		if x < 1e-12 {
			break
		}
		jumps, weights = append(jumps, x), append(weights, w)
		total += x * w
		x = math.Mod(beta*x, 1)
		w /= beta
	}
	return func(y float64) float64 {
		s := 0.0
		for i, jump := range jumps {
			if y < jump {
				s += weights[i]
			}
		}
		return s / total
	}, jumps
}

// Distance returns the L1 distance of a density that is constant on equal cells
// and a density that is constant between the given jumps.
func Distance(cells []float64, density func(float64) float64, jumps []float64) float64 {
	n, sum := float64(len(cells)), 0.0
	for i, c := range cells {
		left, right := float64(i)/n, float64(i+1)/n
		for left < right {
			next := right
			for _, jump := range jumps {
				if jump > left && jump < next {
					next = jump
				}
			}
			sum += math.Abs(c-density((left+next)/2)) * (next - left)
			left = next
		}
	}
	return sum
}

// Share returns the share of the first n points of the orbit of x under
// x -> beta*x mod 1 that lie in [0, c).
func Share(beta, x, c float64, n int) float64 {
	count := 0
	for range n {
		if x < c {
			count++
		}
		x = math.Mod(beta*x, 1)
	}
	return float64(count) / float64(n)
}
