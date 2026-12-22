// Package brownian simulates Brownian motion by three constructions and
// measures how rough the paths are.
package brownian

import (
	"math"
	"math/rand/v2"
)

// region walk

// WalkPath returns a Brownian path at the times k/n for k = 0, ..., n. The
// steps are independent with the law N(0, 1/n).
func WalkPath(rng *rand.Rand, n int) []float64 {
	b := make([]float64, n+1)
	for k := 1; k <= n; k++ {
		b[k] = b[k-1] + rng.NormFloat64()/math.Sqrt(float64(n))
	}
	return b
}

// endregion

// region levy

// LevyPath returns a Brownian path at the times k/2^n. Level j fills the
// midpoints of the intervals of length h = 2^(1-j): the mean of the two ends
// plus a normal variable with the variance h/4.
func LevyPath(rng *rand.Rand, n int) []float64 {
	size := 1 << n
	b := make([]float64, size+1)
	b[size] = rng.NormFloat64()
	for gap := size; gap > 1; gap /= 2 {
		sd := math.Sqrt(float64(gap)/float64(size)) / 2
		for k := 0; k < size; k += gap {
			b[k+gap/2] = (b[k]+b[k+gap])/2 + sd*rng.NormFloat64()
		}
	}
	return b
}

// endregion

// region wiener

// WienerPath returns the partial sum
//
//	xi[0] t + sqrt(2) sum_{k=1}^{n} xi[k] sin(k pi t)/(k pi)
//
// at the times t = j/m, where n = len(xi)-1 and m is a power of 2. At these
// times the sines of k and k + 2m agree, so one Fourier transform of length 2m
// gives all the sums.
func WienerPath(xi []float64, m int) []float64 {
	a := make([]complex128, 2*m)
	for k := 1; k < len(xi); k++ {
		a[k%(2*m)] += complex(math.Sqrt2*xi[k]/(float64(k)*math.Pi), 0)
	}
	a = fourier(a)
	b := make([]float64, m+1)
	for j := range b {
		b[j] = xi[0]*float64(j)/float64(m) + imag(a[j])
	}
	return b
}

// endregion

// fourier returns sum_k a[k] exp(2 pi i j k/len(a)) for each j. The length of
// a is a power of 2.
func fourier(a []complex128) []complex128 {
	n := len(a)
	if n == 1 {
		return a
	}
	even, odd := make([]complex128, n/2), make([]complex128, n/2)
	for k := range even {
		even[k], odd[k] = a[2*k], a[2*k+1]
	}
	even, odd = fourier(even), fourier(odd)
	out := make([]complex128, n)
	for j := range even {
		s, c := math.Sincos(2 * math.Pi * float64(j) / float64(n))
		w := complex(c, s) * odd[j]
		out[j], out[j+n/2] = even[j]+w, even[j]-w
	}
	return out
}

// Normals returns n independent standard normal variables.
func Normals(rng *rand.Rand, n int) []float64 {
	z := make([]float64, n)
	for k := range z {
		z[k] = rng.NormFloat64()
	}
	return z
}

// WienerVariance returns t^2 + 2 sum_{k<=n} sin^2(k pi t)/(k pi)^2, the
// variance of the partial sum of the Wiener series at the time t.
func WienerVariance(n int, t float64) float64 {
	v := t * t
	for k := 1; k <= n; k++ {
		x := float64(k) * math.Pi
		s := math.Sin(x * t)
		v += 2 * s * s / (x * x)
	}
	return v
}

// MaxSteps returns the largest step |b(s) - b(t)| between neighbours of the
// dyadic grids. The entry j is for the grid of mesh 2^-j, for a path b at the
// times k/2^n.
func MaxSteps(b []float64) []float64 {
	size := len(b) - 1
	var out []float64
	for gap := size; gap >= 1; gap /= 2 {
		most := 0.0
		for k := 0; k < size; k += gap {
			most = math.Max(most, math.Abs(b[k+gap]-b[k]))
		}
		out = append(out, most)
	}
	return out
}

// DyadicQuotient returns max_j 2^(j gamma) steps[j], the largest quotient
// |b(s) - b(t)| / |s - t|^gamma over the neighbours of all dyadic grids.
func DyadicQuotient(steps []float64, gamma float64) float64 {
	most := 0.0
	for j, m := range steps {
		most = math.Max(most, m*math.Pow(2, gamma*float64(j)))
	}
	return most
}

// SquaredSteps returns the sums of the squared steps of a path on the dyadic
// grids. The entry j is for the grid of mesh 2^-j.
func SquaredSteps(b []float64) []float64 {
	size := len(b) - 1
	var out []float64
	for gap := size; gap >= 1; gap /= 2 {
		sum := 0.0
		for k := 0; k < size; k += gap {
			d := b[k+gap] - b[k]
			sum += d * d
		}
		out = append(out, sum)
	}
	return out
}
