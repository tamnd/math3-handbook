package basechange

import "github.com/tamnd/math3-handbook/examples/G14/cech"

// Cubic is the curve y^2 = x^3 + Ax + B over F_p, for a prime p > 3, with the point O at infinity. It must be smooth.
type Cubic struct{ P, A, B int }

// Point is a point (X, Y) of the curve, or O.
type Point struct {
	X, Y     int
	Infinity bool
}

// Points returns all points over F_p, with O first.
func (e Cubic) Points() []Point {
	points := []Point{{Infinity: true}}
	for x := range e.P {
		for y := range e.P {
			if mod(e.P, y*y-x*x*x-e.A*x-e.B) == 0 {
				points = append(points, Point{X: x, Y: y})
			}
		}
	}
	return points
}

// region torsion

// Sections returns h^0 of O(nP - nO) for n > 0. For P != O these are the functions in H^0(O(nO)) that vanish to order n
// at -P, and H^0(O(nO)) has the basis x^i with 2i <= n and x^i y with 2i + 3 <= n.
func (e Cubic) Sections(n int, q Point) int {
	if q.Infinity {
		return 1
	}
	x, y := e.expand(n, Point{X: q.X, Y: mod(e.P, -q.Y)})
	var rows [][]int
	power := make([]int, n) // the expansion of x^i
	power[0] = 1
	for i := 0; 2*i <= n; i++ {
		rows = append(rows, power)
		if 2*i+3 <= n {
			rows = append(rows, multiply(e.P, power, y))
		}
		power = multiply(e.P, power, x)
	}
	return len(rows) - cech.Rank(e.P, rows)
}

// endregion

// expand returns the first n coefficients of x and y as power series in a local parameter u at q. The parameter is
// x - q.X, or y if q.Y = 0.
func (e Cubic) expand(n int, q Point) (x, y []int) {
	p := e.P
	x, y = make([]int, n), make([]int, n)
	x[0], y[0] = q.X, q.Y
	if q.Y != 0 { // y^2 = x^3 + Ax + B gives the coefficients of y one after the other
		if n > 1 {
			x[1] = 1
		}
		right := multiply(p, x, multiply(p, x, x))
		for i := range right {
			right[i] += e.A * x[i]
		}
		for i := 1; i < n; i++ {
			s := right[i]
			for j := 1; j < i; j++ {
				s -= y[j] * y[i-j]
			}
			y[i] = mod(p, s*inverse(p, 2*q.Y))
		}
		return x, y
	}
	if n > 1 {
		y[1] = 1
	}
	square := multiply(p, y, y)
	slope := inverse(p, 3*q.X*q.X+e.A)
	for range n { // x = X + z with z = (u^2 - 3Xz^2 - z^3) / slope of the right side at X
		z := append([]int{0}, x[1:]...)
		z2 := multiply(p, z, z)
		z3 := multiply(p, z2, z)
		for i := 1; i < n; i++ {
			x[i] = mod(p, (square[i]-3*q.X*z2[i]-z3[i])*slope)
		}
	}
	return x, y
}

// multiply returns the product of two power series with the same number of coefficients.
func multiply(p int, f, g []int) []int {
	h := make([]int, len(f))
	for i, a := range f {
		for j := 0; i+j < len(f); j++ {
			h[i+j] = mod(p, h[i+j]+a*g[j])
		}
	}
	return h
}

// inverse returns the inverse of a modulo the prime p.
func inverse(p, a int) int {
	r := 1
	for range p - 2 {
		r = mod(p, r*mod(p, a))
	}
	return r
}

// Add returns the sum of two points in the group with the zero O.
func (e Cubic) Add(a, b Point) Point {
	p := e.P
	switch {
	case a.Infinity:
		return b
	case b.Infinity:
		return a
	case a.X == b.X && mod(p, a.Y+b.Y) == 0:
		return Point{Infinity: true}
	}
	slope := (b.Y - a.Y) * inverse(p, b.X-a.X)
	if a.X == b.X {
		slope = (3*a.X*a.X + e.A) * inverse(p, 2*a.Y)
	}
	slope = mod(p, slope)
	x := mod(p, slope*slope-a.X-b.X)
	return Point{X: x, Y: mod(p, slope*(a.X-x)-a.Y)}
}
