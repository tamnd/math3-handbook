package restriction

// Point is a point of Z^2.
type Point struct{ X, Y int }

// Energy returns the fourth power of the norm in L^4 of the trigonometric
// polynomial with the integer coefficients c.
func Energy(c map[Point]int) int {
	// region energy
	b := map[Point]int{}
	for k, ck := range c {
		for l, cl := range c {
			b[Point{k.X + l.X, k.Y + l.Y}] += ck * cl
		}
	}
	sum := 0
	for _, v := range b {
		sum += v * v
	}
	return sum
	// endregion
}

// Circles returns, for each r2 from 1 to max with integer points on the circle
// |k|^2 = r2, the polynomial with the coefficient 1 at all of them.
func Circles(max int) map[int]map[Point]int {
	out := map[int]map[Point]int{}
	n := 0
	for n*n <= max {
		n++
	}
	for x := -n; x <= n; x++ {
		for y := -n; y <= n; y++ {
			r2 := x*x + y*y
			if r2 == 0 || r2 > max {
				continue
			}
			if out[r2] == nil {
				out[r2] = map[Point]int{}
			}
			out[r2][Point{x, y}] = 1
		}
	}
	return out
}
