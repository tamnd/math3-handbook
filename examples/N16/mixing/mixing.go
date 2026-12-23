// Package mixing computes the examples of N16 Chapter 4: correlations of
// Markov shifts, toral maps and Chacon's map, and the orbits of characters.
package mixing

import (
	"math"
	"math/rand/v2"
)

// region chacon-word

// Word returns the word of tower k of Chacon's map from the bottom to the top:
// 0 for a level inside [0, 2/3), and 1 for a spacer.
func Word(k int) []byte {
	w := []byte{0}
	for ; k > 0; k-- {
		h := len(w)
		w = append(w, w...)
		w = append(w, 1)
		w = append(w, w[:h]...)
	}
	return w
}

// endregion

// region chacon-correlation

// Correlation returns p and q such that the set of the x with x and T^n x in
// [0, 2/3) has the measure p/q, where T is Chacon's map.
func Correlation(n int) (p, q int) {
	k := 0
	for len(Word(k)) < n {
		k++
	}
	w := Word(k)
	h := len(w)
	for i, s := range w {
		j := i + n
		switch {
		case s == 1:
		case j < h:
			p += 2 * int(1-w[j])
		case j == h:
			p += int(1 - w[0])
		default:
			p += int(1-w[j-h]) + int(1-w[j-h-1])
		}
	}
	return p, int(math.Round(math.Pow(3, float64(k+1))))
}

// endregion

// region sample

// Sample estimates the measure of the points x of the torus with x and T^n x
// in the set a. T has the integer matrix m. It uses count random points with
// coordinates i/2^64, on which the map is exact, and returns the share p and
// its standard error.
func Sample(m [4]uint64, a func(x, y float64) bool, n, count int, rng *rand.Rand) (p, se float64) {
	hits := 0
	for range count {
		u, v := rng.Uint64(), rng.Uint64()
		if !a(math.Ldexp(float64(u), -64), math.Ldexp(float64(v), -64)) {
			continue
		}
		for range n {
			u, v = m[0]*u+m[1]*v, m[2]*u+m[3]*v
		}
		if a(math.Ldexp(float64(u), -64), math.Ldexp(float64(v), -64)) {
			hits++
		}
	}
	p = float64(hits) / float64(count)
	return p, math.Sqrt(p * (1 - p) / float64(count))
}

// endregion

// Power returns the n-th power of the stochastic matrix p.
func Power(p [][]float64, n int) [][]float64 {
	k := len(p)
	r := make([][]float64, k)
	for i := range r {
		r[i] = make([]float64, k)
		r[i][i] = 1
	}
	for ; n > 0; n-- {
		next := make([][]float64, k)
		for i := range next {
			next[i] = make([]float64, k)
			for j := range next[i] {
				for l := range k {
					next[i][j] += r[i][l] * p[l][j]
				}
			}
		}
		r = next
	}
	return r
}

// Orbit returns the first n points of the orbit of the wave number k under the
// transpose of the integer matrix with the rows (m[0], m[1]) and (m[2], m[3]).
func Orbit(m [4]int, k [2]int, n int) [][2]int {
	orbit := make([][2]int, n)
	for i := range orbit {
		orbit[i] = k
		k = [2]int{m[0]*k[0] + m[2]*k[1], m[1]*k[0] + m[3]*k[1]}
	}
	return orbit
}

// CharacterSum returns the part with |l| <= size of the sum over the waves for
// m(A and T^-n A), where A = [0, 1/2) x [0, 1) and T has the matrix m. The set
// A has the coefficient 1/2 at (0, 0), 1/(pi i l) at (l, 0) for odd l, and 0
// at all other wave numbers.
func CharacterSum(m [4]int, n, size int) float64 {
	sum := 0.25
	for l := 1; l <= size; l += 2 {
		for _, s := range []int{l, -l} {
			k := Orbit(m, [2]int{s, 0}, n+1)[n]
			if k[1] == 0 && k[0]%2 != 0 {
				sum += 1 / (math.Pi * math.Pi * float64(s) * float64(k[0]))
			}
		}
	}
	return sum
}
