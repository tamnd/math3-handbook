// Package laplace computes means over spheres in R^3 and solves the five
// point equations on the unit square by relaxation. It belongs to Chapter 3
// of N9.
package laplace

import "math"

// Point is a point of R^3.
type Point [3]float64

// gauss returns the m nodes and weights of the Gauss-Legendre rule on
// [-1, 1]. The weights have the sum 2.
func gauss(m int) (nodes, weights []float64) {
	nodes, weights = make([]float64, m), make([]float64, m)
	for i := range nodes {
		t := math.Cos(math.Pi * (float64(i) + 0.75) / (float64(m) + 0.5))
		var d float64
		for range 50 {
			p, q := 1.0, 0.0 // Legendre polynomials of degree k and k-1 at t
			for k := 1; k <= m; k++ {
				a := float64(k)
				p, q = ((2*a-1)*t*p-(a-1)*q)/a, p
			}
			d = float64(m) * (t*p - q) / (t*t - 1)
			step := p / d
			t -= step
			if math.Abs(step) < 1e-15 {
				break
			}
		}
		nodes[i], weights[i] = t, 2/((1-t*t)*d*d)
	}
	return nodes, weights
}

// region mean

// Mean returns the mean of u over the sphere with center c and radius r,
// by a product rule with m heights and 2m angles.
func Mean(u func(Point) float64, c Point, r float64, m int) float64 {
	heights, weights := gauss(m)
	sum := 0.0
	for i, t := range heights {
		s := math.Sqrt(1 - t*t)
		for j := range 2 * m {
			a := math.Pi * float64(j) / float64(m)
			x := Point{c[0] + r*s*math.Cos(a), c[1] + r*s*math.Sin(a), c[2] + r*t}
			sum += weights[i] * u(x)
		}
	}
	return sum / float64(4*m) // the weights have the sum 2
}

// endregion

// Grid holds the values at the points (i/N, j/N), 0 <= i, j <= N.
type Grid [][]float64

// NewGrid returns the grid with N steps, with the values g on the boundary
// and 0 inside.
func NewGrid(n int, g func(x, y float64) float64) Grid {
	u := make(Grid, n+1)
	for i := range u {
		u[i] = make([]float64, n+1)
		for j := range u[i] {
			if i == 0 || j == 0 || i == n || j == n {
				u[i][j] = g(float64(i)/float64(n), float64(j)/float64(n))
			}
		}
	}
	return u
}

// region sweep

// Sweep does one step of relaxation with the factor omega for
// -Laplace(u) = f, and returns the largest residual that it met.
func Sweep(u Grid, f func(x, y float64) float64, omega float64) float64 {
	n := len(u) - 1
	h := 1 / float64(n)
	worst := 0.0
	for i := 1; i < n; i++ {
		for j := 1; j < n; j++ {
			mean := (u[i+1][j] + u[i-1][j] + u[i][j+1] + u[i][j-1]) / 4
			d := mean + h*h/4*f(float64(i)*h, float64(j)*h) - u[i][j]
			u[i][j] += omega * d
			worst = math.Max(worst, math.Abs(d))
		}
	}
	return worst
}

// endregion

// Solve repeats Sweep until the largest residual is at most tol, and
// returns the number of sweeps. It stops after limit sweeps.
func Solve(u Grid, f func(x, y float64) float64, omega, tol float64, limit int) int {
	for k := 1; k <= limit; k++ {
		if Sweep(u, f, omega) <= tol {
			return k
		}
	}
	return limit
}

// MaxError returns the largest |u - v| over the grid points.
func MaxError(u Grid, v func(x, y float64) float64) float64 {
	n, worst := len(u)-1, 0.0
	for i := range u {
		for j := range u[i] {
			d := u[i][j] - v(float64(i)/float64(n), float64(j)/float64(n))
			worst = math.Max(worst, math.Abs(d))
		}
	}
	return worst
}

// BestFactor returns the factor with the fewest sweeps among
// 1.00, 1.01, ..., 1.99 for the square with one hot side, and that number.
func BestFactor(n int, tol float64) (omega float64, sweeps int) {
	sweeps = math.MaxInt
	for k := 100; k < 200; k++ {
		w := float64(k) / 100
		if s := Solve(NewGrid(n, HotSide), Zero, w, tol, 100000); s < sweeps {
			omega, sweeps = w, s
		}
	}
	return omega, sweeps
}

// Zero is the function 0.
func Zero(x, y float64) float64 { return 0 }

// One is the function 1.
func One(x, y float64) float64 { return 1 }

// HotSide is 1 on the side y = 1 and 0 on the other sides. The corners do
// not enter the five point equations.
func HotSide(x, y float64) float64 {
	if y == 1 {
		return 1
	}
	return 0
}
