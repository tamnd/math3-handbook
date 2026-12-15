// Package bertrand simulates the three random chords of Bertrand's paradox,
// an example of P1 Chapter 7.
//
// Joseph Bertrand asked in 1889 for the probability that a random chord of a
// circle is longer than the side of the inscribed equilateral triangle. Three
// natural models of "a random chord" give three answers: 1/3, 1/2 and 1/4.
// Each function below draws one chord of the unit circle and returns its
// length. The side of the triangle is the square root of 3.
package bertrand

import (
	"math"
	"math/rand/v2"
)

// Side is the side of the equilateral triangle inscribed in the unit circle.
var Side = math.Sqrt(3)

// Model draws one chord of the unit circle and returns its length.
type Model func(r *rand.Rand) float64

// Endpoints takes two independent points, each uniform on the circle.
func Endpoints(r *rand.Rand) float64 {
	// region endpoints
	a := 2 * math.Pi * r.Float64() // the angle of the first endpoint
	b := 2 * math.Pi * r.Float64() // the angle of the second endpoint
	return 2 * math.Abs(math.Sin((a-b)/2))
	// endregion
}

// Radius takes a uniform direction and a distance from the centre that is
// uniform on [0, 1], and the chord perpendicular to that radius.
func Radius(r *rand.Rand) float64 {
	// region radius
	d := r.Float64() // the distance of the chord from the centre
	return 2 * math.Sqrt(1-d*d)
	// endregion
}

// Midpoint takes the midpoint of the chord uniform in the disc.
func Midpoint(r *rand.Rand) float64 {
	// region midpoint
	x, y := 1.0, 1.0
	for x*x+y*y >= 1 { // reject the points outside the disc
		x = 2*r.Float64() - 1
		y = 2*r.Float64() - 1
	}
	return 2 * math.Sqrt(1-(x*x+y*y))
	// endregion
}

// Models are the three models in the order of the text.
var Models = []Model{Endpoints, Radius, Midpoint}

// Names are the names of the three models.
var Names = []string{"endpoints", "radius", "midpoint"}

// Exact are the exact probabilities that the chord is longer than Side.
var Exact = []float64{1.0 / 3, 1.0 / 2, 1.0 / 4}

// MeanLength are the exact mean lengths of the chord: 4/pi, pi/2 and 4/3.
var MeanLength = []float64{4 / math.Pi, math.Pi / 2, 4.0 / 3}

// Simulate draws n chords of a model. It returns the fraction of chords longer
// than Side and the mean length.
func Simulate(m Model, n int, r *rand.Rand) (freq, mean float64) {
	// region simulate
	long, sum := 0, 0.0
	for i := 0; i < n; i++ {
		c := m(r)
		if c > Side {
			long++
		}
		sum += c
	}
	freq = float64(long) / float64(n)
	mean = sum / float64(n)
	// endregion
	return freq, mean
}
