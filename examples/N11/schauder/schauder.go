// Package schauder measures Hölder exponents by integrals over balls and solves
// boundary value problems by the method of continuity, for N11 Elliptic Equations.
package schauder

import "math"

// region oscillation

// Oscillation returns the root of J(g, B_r)/|B_r| for the disc B_r around 0:
// the root of the mean square distance of g to its mean. It uses the midpoint
// rule with m rings and 4m angles.
func Oscillation(g func(x, y float64) float64, r float64, m int) float64 {
	var area, sum, square float64
	for i := 0; i < m; i++ {
		s := (float64(i) + 0.5) * r / float64(m)
		for k := 0; k < 4*m; k++ {
			t := (float64(k) + 0.5) * math.Pi / float64(2*m)
			v := g(s*math.Cos(t), s*math.Sin(t))
			area += s
			sum += s * v
			square += s * v * v
		}
	}
	mean := sum / area
	return math.Sqrt(math.Max(square/area-mean*mean, 0))
}

// Exponent returns the slope of log Oscillation against log r between the
// radii 2^-k and 2^-(k+1): the Hölder exponent that this scale shows.
func Exponent(g func(x, y float64) float64, k int) float64 {
	r := math.Pow(2, -float64(k))
	return math.Log2(Oscillation(g, r, 60) / Oscillation(g, r/2, 60))
}

// endregion

// Hessian returns the function d_12 u of a function u, from its values, by a
// central difference quotient with a step of 1/1000 of the distance to 0.
func Hessian(u func(x, y float64) float64) func(x, y float64) float64 {
	return func(x, y float64) float64 {
		h := math.Hypot(x, y) / 1000
		return (u(x+h, y+h) - u(x+h, y-h) - u(x-h, y+h) + u(x-h, y-h)) / (4 * h * h)
	}
}

// Matrix is a square matrix, as a list of rows.
type Matrix [][]float64

// New returns the n by n matrix with the entries f(i, j).
func New(n int, f func(i, j int) float64) Matrix {
	m := make(Matrix, n)
	for i := range m {
		m[i] = make([]float64, n)
		for j := range m[i] {
			m[i][j] = f(i, j)
		}
	}
	return m
}

// Norm returns the norm of m as an operator for the maximum norm.
func (m Matrix) Norm() float64 {
	max := 0.0
	for _, row := range m {
		sum := 0.0
		for _, v := range row {
			sum += math.Abs(v)
		}
		max = math.Max(max, sum)
	}
	return max
}

// AddMul returns a + s m b.
func AddMul(a Matrix, s float64, m, b Matrix) Matrix {
	return New(len(a), func(i, j int) float64 {
		sum := 0.0
		for k, v := range m[i] {
			sum += v * b[k][j]
		}
		return a[i][j] + s*sum
	})
}

// Operator returns the matrix of -a D^2 u + b D u + c u on the grid x_i = ih,
// h = 1/(n+1), i = 1, ..., n, of (0, 1), with u = 0 at both ends.
func Operator(n int, a, b, c func(x float64) float64) Matrix {
	h := 1 / float64(n+1)
	return New(n, func(i, j int) float64 {
		x := float64(i+1) * h
		switch j {
		case i:
			return 2*a(x)/(h*h) + c(x)
		case i - 1:
			return -a(x)/(h*h) - b(x)/(2*h)
		case i + 1:
			return -a(x)/(h*h) + b(x)/(2*h)
		}
		return 0
	})
}

// Green returns the inverse of the matrix of -D^2: the values of the Green's
// function min(x, y) (1 - max(x, y)) on the grid, times h.
func Green(n int) Matrix {
	h := 1 / float64(n+1)
	return New(n, func(i, j int) float64 {
		x, y := float64(i+1)*h, float64(j+1)*h
		return h * math.Min(x, y) * (1 - math.Max(x, y))
	})
}

// region continuation

// Continue returns the inverse of l1 and the number of steps, from the inverse
// inv of l0. A step of the length d goes from t to t + d, with d so small that
// the operator d (l0 - l1) L_t^-1 has the norm 1/2 at most. It stops with the
// inverse at t < 1 if the steps are used up.
func Continue(l0, l1, inv Matrix, steps int) (Matrix, float64, int) {
	n := len(l0)
	zero := New(n, func(i, j int) float64 { return 0 })
	diff := New(n, func(i, j int) float64 { return l0[i][j] - l1[i][j] })
	t, k := 0.0, 0
	for ; t < 1 && k < steps; k++ {
		e := AddMul(zero, 1, diff, inv)
		d := math.Min(1-t, 1/(2*e.Norm()))
		next := inv
		for i := 0; i < 50; i++ { // the Neumann series up to the power 50
			next = AddMul(inv, d, next, e)
		}
		inv, t = next, t+d
	}
	return inv, t, k
}

// endregion
