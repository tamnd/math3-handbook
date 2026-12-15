// Package shoelace computes areas from boundary curves, as in N2 Chapter 13:
// the shoelace formula for a polygon (alg:shoelace) and a simulation of a
// linear planimeter, which measures the area inside a closed path.
package shoelace

import "math"

// Area returns the signed area of the polygon with the corners
// (x[0], y[0]), ..., (x[n-1], y[n-1]), taken in this order. The area is
// positive when the corners run counterclockwise and negative when they run
// clockwise.
func Area(x, y []float64) float64 {
	// region shoelace
	n := len(x)
	s := 0.0
	for i := 0; i < n; i++ {
		j := (i + 1) % n // the next corner; the last corner is followed by the first
		s += x[i]*y[j] - x[j]*y[i]
	}
	return s / 2
	// endregion
}

// Planimeter simulates a linear planimeter whose tracer runs along the
// closed polygon with the corners (x[i], y[i]). The elbow of the arm slides
// on the x-axis, to the left of the tracer, and the arm has length L. The
// wheel sits at the tracer and rolls by the component of each step that is
// normal to the arm, taken at the middle of the step. Planimeter returns the
// total roll of the wheel; by Green's theorem it is close to the area / L.
// The path must stay in the strip |y| < L.
func Planimeter(x, y []float64, L float64) float64 {
	n := len(x)
	roll := 0.0
	for i := 0; i < n; i++ {
		j := (i + 1) % n
		my := (y[i] + y[j]) / 2                // the height of the tracer at the middle of the step
		s := my / L                            // sin of the angle of the arm
		c := math.Sqrt(L*L-my*my) / L          // cos of the angle of the arm
		roll += -s*(x[j]-x[i]) + c*(y[j]-y[i]) // the normal (-s, c) times the step
	}
	return roll
}
