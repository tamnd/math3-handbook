package splitting

import "math"

// Rotation is the operator A(x_1, x_2) = (-x_2, x_1) of the plane.
func Rotation(x Vec) Vec { return Vec{-x[1], x[0]} }

// RotationResolvent is (I + lambda A)^{-1} for the rotation A, the matrix (1, lambda; -lambda, 1)/(1 + lambda^2).
func RotationResolvent(x Vec, lambda float64) Vec {
	d := 1 + lambda*lambda
	return Vec{(x[0] + lambda*x[1]) / d, (-lambda*x[0] + x[1]) / d}
}

// ExplicitSteps returns the n + 1 points x_k = x_{k-1} - lambda A x_{k-1} for the rotation A.
func ExplicitSteps(x0 Vec, lambda float64, n int) []Vec {
	xs := []Vec{x0}
	x := x0
	for k := 0; k < n; k++ {
		x = Axpy(x, -lambda, Rotation(x))
		xs = append(xs, x)
	}
	return xs
}

// SoftThreshold is the resolvent of the subdifferential of the absolute value, applied to each coordinate:
// x_i - t sign(x_i) when |x_i| > t, and 0 else.
func SoftThreshold(x Vec, t float64) Vec {
	y := make(Vec, len(x))
	for i, v := range x {
		switch {
		case v > t:
			y[i] = v - t
		case v < -t:
			y[i] = v + t
		}
	}
	return y
}

// LineProjection returns the projection onto the line through 0 with the angle theta to the first axis.
func LineProjection(theta float64) Map {
	c, s := math.Cos(theta), math.Sin(theta)
	return func(x Vec) Vec {
		t := c*x[0] + s*x[1]
		return Vec{t * c, t * s}
	}
}

// DiskProjection is the projection onto the closed unit disk. It does not depend on the step, as the resolvent of
// the normal cone.
func DiskProjection(x Vec, _ float64) Vec {
	if r := Norm(x); r > 1 {
		return Vec{x[0] / r, x[1] / r}
	}
	return x
}

// FBGradient is the gradient Q(x - c), with Q = diag(1, 4) and c = (2, 1), of the problem of the text: minimize
// ((x_1 - 2)^2 + 4 (x_2 - 1)^2)/2 over the unit disk. It has the Lipschitz constant 4, so it is 1/4-co-coercive.
func FBGradient(x Vec) Vec { return Vec{x[0] - 2, 4 * (x[1] - 1)} }

// FBSolution returns the minimizer of the problem of FBGradient: the point (2/(1 + mu), 4/(4 + mu)) of norm 1, with
// the multiplier mu > 0 found by bisection.
func FBSolution() (Vec, float64) {
	point := func(mu float64) Vec { return Vec{2 / (1 + mu), 4 / (4 + mu)} }
	lo, hi := 0.0, 10.0
	for i := 0; i < 200; i++ {
		mid := (lo + hi) / 2
		if Norm(point(mid)) > 1 {
			lo = mid
		} else {
			hi = mid
		}
	}
	mu := (lo + hi) / 2
	return point(mu), mu
}

// Galerkin solves -D^2 u + u^3 = h on (0, 1) with u(0) = u(1) = 0 and a constant h in the span of
// sin(k pi x), k = 1, ..., n, by Newton's method on the Galerkin equations. It returns the coefficients.
// The integrals are midpoint sums with m points, and the load term is integrated exactly.
func Galerkin(h float64, n, m int) Vec {
	c := make(Vec, n)
	s := make([][]float64, m) // s[q][k] = sin((k+1) pi x_q)
	for q := range s {
		xq := (float64(q) + 0.5) / float64(m)
		s[q] = make([]float64, n)
		for k := 0; k < n; k++ {
			s[q][k] = math.Sin(float64(k+1) * math.Pi * xq)
		}
	}
	w := 1 / float64(m)
	for it := 0; it < 50; it++ {
		r := make(Vec, n)
		jac := make([][]float64, n)
		for j := range jac {
			jac[j] = make([]float64, n)
			kp := float64(j+1) * math.Pi
			// the integral of sin(k pi x)^2 is 1/2, and the integral of h sin(k pi x) is h (1 - cos(k pi))/(k pi)
			r[j] = c[j]*kp*kp/2 - h*(1-math.Cos(kp))/kp
			jac[j][j] = kp * kp / 2
		}
		for q := range s {
			u := 0.0
			for k := 0; k < n; k++ {
				u += c[k] * s[q][k]
			}
			for j := 0; j < n; j++ {
				r[j] += w * u * u * u * s[q][j]
				for l := 0; l < n; l++ {
					jac[j][l] += w * 3 * u * u * s[q][j] * s[q][l]
				}
			}
		}
		d := solve(jac, r)
		c = Axpy(c, -1, d)
		if Norm(d) < 1e-14 {
			break
		}
	}
	return c
}

// FiniteDifference solves -D^2 u + u^3 = h with u(0) = u(1) = 0 on a grid with n inner points by Newton's method,
// and returns u at the inner points. The tridiagonal systems are solved by elimination.
func FiniteDifference(h float64, n int) []float64 {
	dx := 1 / float64(n+1)
	u := make([]float64, n)
	for it := 0; it < 50; it++ {
		a, b, c, r := make([]float64, n), make([]float64, n), make([]float64, n), make([]float64, n)
		for i := 0; i < n; i++ {
			left, right := 0.0, 0.0
			if i > 0 {
				left = u[i-1]
			}
			if i+1 < n {
				right = u[i+1]
			}
			r[i] = (2*u[i]-left-right)/(dx*dx) + u[i]*u[i]*u[i] - h
			a[i], b[i], c[i] = -1/(dx*dx), 2/(dx*dx)+3*u[i]*u[i], -1/(dx*dx)
		}
		for i := 1; i < n; i++ { // forward elimination
			f := a[i] / b[i-1]
			b[i] -= f * c[i-1]
			r[i] -= f * r[i-1]
		}
		d := make([]float64, n)
		d[n-1] = r[n-1] / b[n-1]
		for i := n - 2; i >= 0; i-- {
			d[i] = (r[i] - c[i]*d[i+1]) / b[i]
		}
		size := 0.0
		for i := range u {
			u[i] -= d[i]
			size = math.Max(size, math.Abs(d[i]))
		}
		if size < 1e-13 {
			break
		}
	}
	return u
}

// solve solves the linear system a x = r by Gaussian elimination with partial pivots. It changes a and r.
func solve(a [][]float64, r Vec) Vec {
	n := len(r)
	for p := 0; p < n; p++ {
		best := p
		for i := p + 1; i < n; i++ {
			if math.Abs(a[i][p]) > math.Abs(a[best][p]) {
				best = i
			}
		}
		a[p], a[best] = a[best], a[p]
		r[p], r[best] = r[best], r[p]
		for i := p + 1; i < n; i++ {
			f := a[i][p] / a[p][p]
			for j := p; j < n; j++ {
				a[i][j] -= f * a[p][j]
			}
			r[i] -= f * r[p]
		}
	}
	x := make(Vec, n)
	for i := n - 1; i >= 0; i-- {
		s := r[i]
		for j := i + 1; j < n; j++ {
			s -= a[i][j] * x[j]
		}
		x[i] = s / a[i][i]
	}
	return x
}
