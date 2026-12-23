package peterweyl

import (
	"math"
	"math/rand"
)

// Factor returns the number by which one turn by the angle a about a random
// axis multiplies the space of dimension 2l+1.
//
// region bound
func Factor(l int, a float64) float64 {
	s := 1.0
	for j := 1; j <= l; j++ {
		s += 2 * math.Cos(float64(j)*a)
	}
	return s / float64(2*l+1)
}

// Bound returns half the square root of the sum over l from 1 to L, and a
// bound for the part of the sum with l > L.
func Bound(a float64, n, L int) (bound, tail float64) {
	s := 0.0
	for l := L; l >= 1; l-- {
		d := float64(2*l + 1)
		s += d * d * math.Pow(Factor(l, a), float64(2*n))
	}
	e := float64(2*n - 3) // n is at least 2
	return math.Sqrt(s) / 2, math.Pow(math.Sin(a/2), float64(-2*n)) * math.Pow(float64(2*L+1), -e) / (2 * e)
}

// endregion

// AngleAfter returns the angle of the product of n turns by the angle a, each
// about a random axis.
//
// region walk
func AngleAfter(r *rand.Rand, a float64, n int) float64 {
	w, x, y, z := 1.0, 0.0, 0.0, 0.0
	c, s := math.Cos(a/2), math.Sin(a/2)
	for range n {
		h, phi := 2*r.Float64()-1, 2*math.Pi*r.Float64()
		k := s * math.Sqrt(1-h*h)
		p, q, t := k*math.Cos(phi), k*math.Sin(phi), s*h
		w, x, y, z = c*w-p*x-q*y-t*z, c*x+p*w+q*z-t*y,
			c*y+q*w+t*x-p*z, c*z+t*w+p*y-q*x
	}
	return 2 * math.Atan2(math.Sqrt(x*x+y*y+z*z), math.Abs(w))
}

// endregion

// DensityThree is the density of the angle after three turns by 90 degrees.
func DensityThree(t float64) float64 {
	return math.Sqrt2 / 4 * math.Min(t, math.Pi/2) * math.Sin(t/2)
}

// AngleDensity is the density of the angle after n turns by the angle a, from
// the series of characters up to the degree L.
func AngleDensity(t, a float64, n, L int) float64 {
	s, chi := 0.0, 0.0
	for l := 0; l <= L; l++ {
		if l == 0 {
			chi = 1
		} else {
			chi += 2 * math.Cos(float64(l)*t)
		}
		s += float64(2*l+1) * math.Pow(Factor(l, a), float64(n)) * chi
	}
	return s * (1 - math.Cos(t)) / math.Pi
}
