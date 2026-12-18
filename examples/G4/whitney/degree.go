package whitney

import "math"

// region degree

// Reduce returns the angle x reduced to the interval (-pi, pi].
func Reduce(x float64) float64 {
	x = math.Mod(x+math.Pi, 2*math.Pi)
	if x <= 0 {
		x += 2 * math.Pi
	}
	return x - math.Pi
}

// Count counts the preimages of the value y under a map f of the circle, given on angles, from m samples. A
// preimage is a sign change of d(t) = f(t) - y reduced to (-pi, pi], with no jump across pi. It returns the number
// of preimages and the sum of their signs, +1 where f increases and -1 where it decreases.
func Count(f func(float64) float64, y float64, m int) (count, signed int) {
	prev := Reduce(f(0) - y)
	for i := 1; i <= m; i++ {
		t := 2 * math.Pi * float64(i) / float64(m)
		d := Reduce(f(t) - y)
		if math.Abs(d-prev) < math.Pi && ((prev < 0 && d >= 0) || (prev >= 0 && d < 0)) {
			count++
			if d > prev {
				signed++
			} else {
				signed--
			}
		}
		prev = d
	}
	return count, signed
}

// Folded is the map of the circle with the lift F(t) = t + 1.6 sin 2t, of degree 1 with two folds.
func Folded(t float64) float64 { return t + 1.6*math.Sin(2*t) }

// Power returns the map z -> z^k of the circle, on angles t -> kt.
func Power(k int) func(float64) float64 {
	return func(t float64) float64 { return float64(k) * t }
}

// endregion
