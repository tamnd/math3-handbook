// Package jacobian measures the image of a square under a nonlinear map and
// the volume of the unit ball, as in N6 Chapter 11 (alg:cvar-image-area and
// alg:cvar-ball-volume).
//
// The map is phi(x, y) = (x^2 - y^2, 2xy), the square of the complex number
// x + iy, on the square Q = [0.5, 1.5] x [0, 1]. Its Jacobian determinant is
// 4(x^2 + y^2), and phi is one-to-one on Q. ImageArea counts the points of a
// fine grid that lie in phi(Q). Quadrature integrates |det D phi| over Q by
// the midpoint rule. The change of variables formula says that the two agree
// in the limit, with the value 17/3.
//
// BallVolume gives the volume of the unit ball of R^n by the recurrence
// omega_n = 2 pi omega_{n-2} / n. BallVolumeMC estimates it by sampling
// points of the cube [-1, 1]^n.
package jacobian

import "math"

// Square bounds of Q = [X0, X1] x [Y0, Y1].
const (
	X0, X1 = 0.5, 1.5
	Y0, Y1 = 0.0, 1.0
)

// Phi returns phi(x, y) = (x^2 - y^2, 2xy).
func Phi(x, y float64) (float64, float64) { return x*x - y*y, 2 * x * y }

// Det returns the Jacobian determinant of phi at (x, y).
func Det(x, y float64) float64 { return 4 * (x*x + y*y) }

// InImage reports whether (u, v) lies in phi(Q). The point is in phi(Q)
// exactly when its square root with positive real part lies in Q.
func InImage(u, v float64) bool {
	r := math.Hypot(u, v)
	x := math.Sqrt((r + u) / 2)
	y := math.Sqrt(math.Max(r-u, 0) / 2)
	if v < 0 {
		y = -y
	}
	return X0 <= x && x <= X1 && Y0 <= y && y <= Y1
}

// ImageArea returns the area of phi(Q) estimated by the midpoints of an
// n x n grid over the box [-0.75, 2.25] x [0, 3], which holds phi(Q).
func ImageArea(n int) float64 {
	const u0, v0, side = -0.75, 0.0, 3.0
	h := side / float64(n)
	count := 0
	// region area
	for i := range n {
		for j := range n {
			u := u0 + (float64(i)+0.5)*h
			v := v0 + (float64(j)+0.5)*h
			if InImage(u, v) {
				count++
			}
		}
	}
	// endregion
	return float64(count) * h * h
}

// Quadrature returns the midpoint rule for the integral of |det D phi| over Q
// with an n x n grid of cells.
func Quadrature(n int) float64 {
	hx, hy := (X1-X0)/float64(n), (Y1-Y0)/float64(n)
	s := 0.0
	for i := range n {
		for j := range n {
			x := X0 + (float64(i)+0.5)*hx
			y := Y0 + (float64(j)+0.5)*hy
			s += math.Abs(Det(x, y))
		}
	}
	return s * hx * hy
}

// BallVolume returns the volume omega_n of the unit ball of R^n, n >= 0.
func BallVolume(n int) float64 {
	// region ball
	w := [2]float64{1, 2} // omega_0 and omega_1
	for k := 2; k <= n; k++ {
		w[k%2] = 2 * math.Pi * w[k%2] / float64(k)
	}
	// endregion
	return w[n%2]
}

// BallVolumeMC estimates omega_n with the given number of points, uniform
// in [-1, 1]^n, from the linear congruential generator of Knuth's MMIX with
// the given seed, so that the results do not depend on the version of Go.
func BallVolumeMC(n, samples int, seed uint64) float64 {
	x := seed
	inside := 0
	for range samples {
		s := 0.0
		for range n {
			x = x*6364136223846793005 + 1442695040888963407
			t := 2*float64(x>>11)/(1<<53) - 1
			s += t * t
		}
		if s < 1 {
			inside++
		}
	}
	return math.Ldexp(float64(inside)/float64(samples), n)
}
