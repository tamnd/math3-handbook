// Package periods integrates differentials along paths, the algorithms of G6
// Chapter 3. RealPeriod and ImagPeriod give two periods of dx/y on a curve
// y^2 = (x - e1)(x - e2)(x - e3) with real roots by the arithmetic-geometric
// mean (alg:sdf-agm). Loop integrates f(x, y) dx on a curve y^2 = h(x) along
// the lift of a closed polygon by Gauss-Legendre quadrature
// (alg:sdf-loop-integral).
package periods

import (
	"errors"
	"math"
	"math/cmplx"
)

// region agm

// AGM returns the arithmetic-geometric mean of a >= b > 0.
func AGM(a, b float64) float64 {
	for i := 0; i < 64 && a-b > 1e-15*a; i++ {
		a, b = (a+b)/2, math.Sqrt(a*b)
	}
	return (a + b) / 2
}

// RealPeriod returns twice the integral of dx/y from e1 to infinity on
// y^2 = (x - e1)(x - e2)(x - e3) with e1 > e2 > e3.
func RealPeriod(e1, e2, e3 float64) float64 {
	return 2 * math.Pi / AGM(math.Sqrt(e1-e3), math.Sqrt(e1-e2))
}

// ImagPeriod returns the number T > 0 such that i T is twice the integral of
// dx/y from e2 to e1, up to sign.
func ImagPeriod(e1, e2, e3 float64) float64 {
	return 2 * math.Pi / AGM(math.Sqrt(e1-e3), math.Sqrt(e2-e3))
}

// endregion

// Gauss returns the nodes, in increasing order, and the weights of the n-point
// Gauss-Legendre rule on [-1, 1], by Newton's method on the polynomial P_n.
func Gauss(n int) (x, w []float64) {
	x, w = make([]float64, n), make([]float64, n)
	for i := range x {
		t := -math.Cos(math.Pi * (float64(i) + 0.75) / (float64(n) + 0.5))
		var dp float64
		for k := 0; k < 100; k++ {
			p0, p1 := 1.0, t
			for j := 2; j <= n; j++ {
				p0, p1 = p1, (float64(2*j-1)*t*p1-float64(j-1)*p0)/float64(j)
			}
			dp = float64(n) * (t*p1 - p0) / (t*t - 1)
			step := p1 / dp
			t -= step
			if math.Abs(step) < 1e-15 {
				break
			}
		}
		x[i], w[i] = t, 2/((1-t*t)*dp*dp)
	}
	return x, w
}

// ErrBranch reports that y^2 = h(x) could not be followed along the polygon.
var ErrBranch = errors.New("periods: polygon too close to a root of h, or too few parts")

// region loop

// Loop integrates f(x, y) dx on y^2 = h(x) along the closed polygon c, lifted
// to start at the point (c[0], y0). Each side is cut into parts pieces, with
// an 8-point Gauss-Legendre rule on each. It returns the integral and the
// value of y at the end, which is y0 if the lift is closed.
func Loop(f func(x, y complex128) complex128, h func(x complex128) complex128,
	y0 complex128, c []complex128, parts int) (sum, y complex128, err error) {
	node, weight := Gauss(8)
	y = y0
	follow := func(x complex128) bool { // move y to the nearer root over x
		r := cmplx.Sqrt(h(x))
		if cmplx.Abs(r-y) > cmplx.Abs(r+y) {
			r = -r
		}
		ok := cmplx.Abs(r-y) < cmplx.Abs(r+y)/2
		y = r
		return ok
	}
	for i, a := range c {
		step := (c[(i+1)%len(c)] - a) / complex(float64(parts), 0)
		for k := 0; k < parts; k++ {
			mid := a + step*complex(float64(k)+0.5, 0)
			for j, t := range node {
				x := mid + step*complex(t/2, 0)
				if !follow(x) {
					return 0, 0, ErrBranch
				}
				sum += f(x, y) * step * complex(weight[j]/2, 0)
			}
		}
		if !follow(c[(i+1)%len(c)]) {
			return 0, 0, ErrBranch
		}
	}
	return sum, y, nil
}

// endregion
