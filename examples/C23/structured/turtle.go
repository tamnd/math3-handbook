package structured

import "math"

// Turtle returns the stage matrix of loggerhead sea turtles of Crouse, Crowder and Caswell
// (1987), Table 4, page 1416. The stages are eggs and hatchlings, small juveniles, large
// juveniles, subadults, novice breeders, first-year remigrants and mature breeders.
func Turtle() Mat {
	return Mat{
		{0, 0, 0, 0, 127, 4, 80},
		{0.6747, 0.7370, 0, 0, 0, 0, 0},
		{0, 0.0486, 0.6610, 0, 0, 0, 0},
		{0, 0, 0.0147, 0.6907, 0, 0, 0},
		{0, 0, 0, 0.0518, 0, 0, 0},
		{0, 0, 0, 0, 0.8091, 0, 0},
		{0, 0, 0, 0, 0, 0.8091, 0.8089},
	}
}

// region stage
// Stage returns the probability P to stay in a stage and the probability G to grow out of
// it, for the yearly survival p and the stage duration d in years, by equations (1) and (2)
// of Crouse, Crowder and Caswell (1987, page 1415).
func Stage(p float64, d int) (stay, grow float64) {
	pd := math.Pow(p, float64(d))
	stay = (1 - math.Pow(p, float64(d-1))) / (1 - pd) * p
	grow = pd * (1 - p) / (1 - pd)
	return stay, grow
}

// endregion

// TurtleWith returns the turtle matrix with the yearly survival p in the stage k (2, 3 or 4,
// counted from 1) of the duration d, the other entries as in Table 4.
func TurtleWith(k int, p float64, d int) Mat {
	a := Turtle()
	stay, grow := Stage(p, d)
	a[k-1][k-1] = stay
	a[k][k-1] = grow
	return a
}
