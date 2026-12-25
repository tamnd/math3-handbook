// Package green evaluates Poisson's integral over the unit sphere of R^3
// and fits charges outside a region to boundary values. It belongs to
// Chapter 4 of N9.
package green

import "math"

// Point is a point of R^3.
type Point [3]float64

// gauss returns the m nodes and weights of the Gauss-Legendre rule on
// [0, 1]. The weights have the sum 1.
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
		nodes[i], weights[i] = (1+t)/2, 1/((1-t*t)*d*d)
	}
	return nodes, weights
}

// dist2 returns the square of the distance of x and y.
func dist2(x, y Point) float64 {
	a, b, c := x[0]-y[0], x[1]-y[1], x[2]-y[2]
	return a*a + b*b + c*c
}

// region poisson

// Poisson returns Poisson's integral of g over the unit sphere at the point
// x with |x| < 1. It uses m heights in each half of the sphere and 2m angles.
func Poisson(g func(Point) float64, x Point, m int) float64 {
	heights, weights := gauss(m)
	top := 1 - dist2(x, Point{})
	sum := 0.0
	for i, h := range heights {
		for _, t := range []float64{h, -h} {
			s := math.Sqrt(1 - t*t)
			for j := range 2 * m {
				a := math.Pi * (float64(j) + 0.5) / float64(m)
				y := Point{s * math.Cos(a), s * math.Sin(a), t}
				d := dist2(x, y)
				sum += weights[i] * g(y) * top / (d * math.Sqrt(d))
			}
		}
	}
	return sum / float64(4*m)
}

// endregion

// HotHalf is 1 on the upper half of the sphere and 0 on the lower half.
func HotHalf(y Point) float64 {
	if y[2] > 0 {
		return 1
	}
	return 0
}

// HotHalfAxis is the closed form of Poisson's integral of HotHalf at the
// height h on the axis, 0 < |h| < 1.
func HotHalfAxis(h float64) float64 {
	return (1 + (1-(1-h*h)/math.Sqrt(1+h*h))/h) / 2
}

// Phi is the potential 1/(4 pi |x-y|) at x of a unit charge at y.
func Phi(x, y Point) float64 {
	return 1 / (4 * math.Pi * math.Sqrt(dist2(x, y)))
}

// Spread returns k points, spread almost evenly over the ellipsoid with the
// semi-axes scale*axes and the center 0.
func Spread(k int, axes Point, scale float64) []Point {
	golden := math.Pi * (3 - math.Sqrt(5))
	points := make([]Point, k)
	for i := range points {
		t := 1 - (2*float64(i)+1)/float64(k)
		s := math.Sqrt(1 - t*t)
		a := golden * float64(i)
		points[i] = Point{
			scale * axes[0] * s * math.Cos(a),
			scale * axes[1] * s * math.Sin(a),
			scale * axes[2] * t,
		}
	}
	return points
}

// region charges

// Fit returns the charges q at the points sources for which the sum of the
// squares of the errors sum_j q[j] Phi(x, sources[j]) - g(x) over the
// points x is smallest.
func Fit(g func(Point) float64, points, sources []Point) []float64 {
	a := make([][]float64, len(points)) // the last column is g
	for i, x := range points {
		a[i] = make([]float64, len(sources)+1)
		for j, y := range sources {
			a[i][j] = Phi(x, y)
		}
		a[i][len(sources)] = g(x)
	}
	return leastSquares(a)
}

// Potential returns the potential at x of the charges q at sources.
func Potential(q []float64, sources []Point, x Point) float64 {
	sum := 0.0
	for j, y := range sources {
		sum += q[j] * Phi(x, y)
	}
	return sum
}

// MaxError returns the largest |u - g| over the points, where u is the
// potential of the charges.
func MaxError(g func(Point) float64, q []float64, sources, points []Point) float64 {
	worst := 0.0
	for _, x := range points {
		worst = math.Max(worst, math.Abs(Potential(q, sources, x)-g(x)))
	}
	return worst
}

// endregion

// leastSquares solves the least squares problem whose matrix is a without
// its last column and whose right side is the last column. It changes a. It
// uses reflections, so it does not form the normal equations.
func leastSquares(a [][]float64) []float64 {
	rows, n := len(a), len(a[0])-1
	for k := range n {
		norm := 0.0
		for i := k; i < rows; i++ {
			norm = math.Hypot(norm, a[i][k])
		}
		if a[k][k] > 0 {
			norm = -norm
		}
		v := make([]float64, rows)
		vv := 0.0
		for i := k; i < rows; i++ {
			v[i] = a[i][k]
			if i == k {
				v[i] -= norm
			}
			vv += v[i] * v[i]
		}
		if vv == 0 {
			continue
		}
		for j := k; j <= n; j++ {
			dot := 0.0
			for i := k; i < rows; i++ {
				dot += v[i] * a[i][j]
			}
			for i := k; i < rows; i++ {
				a[i][j] -= 2 * dot / vv * v[i]
			}
		}
	}
	q := make([]float64, n)
	for k := n - 1; k >= 0; k-- {
		q[k] = a[k][n]
		for j := k + 1; j < n; j++ {
			q[k] -= a[k][j] * q[j]
		}
		q[k] /= a[k][k]
	}
	return q
}
