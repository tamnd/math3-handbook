// Package cluster has the programs of Chapter 7 of C5: Lloyd's algorithm for the k-means problem with random and
// k-means++ seeding, agglomerative clustering with the Lance-Williams update, the minimum spanning tree and its
// cut, the silhouette, the adjusted Rand index and the gap statistic. It reads the penguin and iris files of
// examples/C5/data with the loader of examples/C5/dataset.
//
// Simulated data come from SplitMix64, a small generator that the figure programs in figs/C5/_kmc.py implement bit
// for bit, so that both languages draw the same points and the same seeds. Points are rows of a [][]float64 and a
// partition into k clusters is a []int of labels 0, ..., k-1.
package cluster

import "math"

// Rng is the generator SplitMix64 of Steele, Lea and Flood.
type Rng struct{ s uint64 }

// NewRng returns a generator with the given seed.
func NewRng(seed uint64) *Rng { return &Rng{s: seed} }

// Next returns the next 64 random bits.
func (r *Rng) Next() uint64 {
	r.s += 0x9E3779B97F4A7C15
	z := r.s
	z = (z ^ z>>30) * 0xBF58476D1CE4E5B9
	z = (z ^ z>>27) * 0x94D049BB133111EB
	return z ^ z>>31
}

// Float returns a uniform number in [0, 1) with 53 random bits.
func (r *Rng) Float() float64 { return float64(r.Next()>>11) * 0x1p-53 }

// Intn returns a uniform integer in 0, ..., n-1.
func (r *Rng) Intn(n int) int { return int(r.Float() * float64(n)) }

// Normal returns a standard normal number by Marsaglia's polar method, which keeps the first of its two numbers.
func (r *Rng) Normal() float64 {
	for {
		u, v := 2*r.Float()-1, 2*r.Float()-1
		s := u*u + v*v
		if 0 < s && s < 1 {
			return u * math.Sqrt(-2*math.Log(s)/s)
		}
	}
}

// Blobs returns sizes[j] points around centres[j] for each j, with independent normal coordinates of standard
// deviation sd, and the group of each point.
func Blobs(r *Rng, centres [][2]float64, sizes []int, sd float64) ([][]float64, []int) {
	var X [][]float64
	var g []int
	for j, c := range centres {
		for range sizes[j] {
			x := c[0] + sd*r.Normal()
			y := c[1] + sd*r.Normal()
			X = append(X, []float64{x, y})
			g = append(g, j)
		}
	}
	return X, g
}

// DiscGroups returns sizes[j] points uniform in the disc of radius rad around centres[j], by rejection, and the
// group of each point.
func DiscGroups(r *Rng, centres [][2]float64, sizes []int, rad float64) ([][]float64, []int) {
	var X [][]float64
	var g []int
	for j, c := range centres {
		for range sizes[j] {
			var u, v float64
			for {
				u, v = 2*r.Float()-1, 2*r.Float()-1
				if u*u+v*v < 1 {
					break
				}
			}
			X = append(X, []float64{c[0] + rad*u, c[1] + rad*v})
			g = append(g, j)
		}
	}
	return X, g
}

// Rings returns m points on each circle of the given radii, at uniform angles, with normal noise of standard
// deviation sd in the radius, and the ring of each point.
func Rings(r *Rng, m int, radii []float64, sd float64) ([][]float64, []int) {
	var X [][]float64
	var g []int
	for j, rad := range radii {
		for range m {
			t := 2 * math.Pi * r.Float()
			rr := rad + sd*r.Normal()
			X = append(X, []float64{rr * math.Cos(t), rr * math.Sin(t)})
			g = append(g, j)
		}
	}
	return X, g
}
