// Package symplectic computes with maps that keep area (N10 Chapter 12).
// Standard and Orbit follow orbits of the standard map and multiply the
// Jacobian matrices along them, whose determinant must stay 1
// (alg:apm-standard-map). PeriodicOrbit finds the periodic orbits of a given
// rotation number by Newton's method on the variational equations, and
// Residue gives Greene's residue of such an orbit. Bounce is the billiard map
// in a convex table given by a closed curve (alg:apm-billiard), and
// Joachimsthal is the quantity that it keeps in an ellipse.
package symplectic

import (
	"fmt"
	"math"
)

const twoPi = 2 * math.Pi

// Mat is a 2 by 2 matrix, indexed by row and then column.
type Mat [2][2]float64

// Identity is the 2 by 2 identity matrix.
var Identity = Mat{{1, 0}, {0, 1}}

// Mul returns the product a b.
func (a Mat) Mul(b Mat) Mat {
	return Mat{
		{a[0][0]*b[0][0] + a[0][1]*b[1][0], a[0][0]*b[0][1] + a[0][1]*b[1][1]},
		{a[1][0]*b[0][0] + a[1][1]*b[1][0], a[1][0]*b[0][1] + a[1][1]*b[1][1]},
	}
}

// Det returns the determinant of a.
func (a Mat) Det() float64 { return a[0][0]*a[1][1] - a[0][1]*a[1][0] }

// Trace returns the trace of a.
func (a Mat) Trace() float64 { return a[0][0] + a[1][1] }

// Mod2Pi returns x reduced to [0, 2 pi).
func Mod2Pi(x float64) float64 {
	y := math.Mod(x, twoPi)
	if y < 0 {
		y += twoPi
	}
	if y >= twoPi {
		y = 0
	}
	return y
}

// Standard returns the image of (theta, r) under the standard map
// r' = r + K sin theta, theta' = theta + r', without reduction mod 2 pi.
func Standard(K, theta, r float64) (float64, float64) {
	r += K * math.Sin(theta)
	return theta + r, r
}

// Jacobian returns the derivative of the standard map at a point with the
// angle theta, in the coordinates (theta, r). Its determinant is 1.
func Jacobian(K, theta float64) Mat {
	c := K * math.Cos(theta)
	return Mat{{1 + c, 1}, {c, 1}}
}

// Orbit returns the first n+1 points of the orbit of (theta, r), reduced to
// the torus [0, 2 pi)^2, and the product of the Jacobian matrices along the
// first n steps, the derivative of the n-th iterate at the start.
func Orbit(K, theta, r float64, n int) ([][2]float64, Mat) {
	// region standard
	pts := make([][2]float64, 0, n+1)
	M := Identity
	theta, r = Mod2Pi(theta), Mod2Pi(r)
	pts = append(pts, [2]float64{theta, r})
	for k := 0; k < n; k++ {
		M = Jacobian(K, theta).Mul(M) // the chain rule
		theta, r = Standard(K, theta, r)
		theta, r = Mod2Pi(theta), Mod2Pi(r) // the map has period 2 pi in both
		pts = append(pts, [2]float64{theta, r})
	}
	return pts, M
	// endregion
}

// PeriodicOrbit returns the angles theta_0, ..., theta_{q-1} of a periodic
// orbit of the standard map with rotation number p/q, reduced to [0, 2 pi):
// the angles of the lift satisfy theta_{k+1} - 2 theta_k + theta_{k-1} =
// K sin theta_k with theta_{k+q} = theta_k + 2 pi p. Newton's method starts
// from the angles c + 2 pi p k/q; c = 0 and c = pi give the two orbits of
// Birkhoff. It works with the offsets from these angles, which stay small,
// so that the large angles of the lift do not cost precision. The radii are
// r_k = theta_k - theta_{k-1} modulo 2 pi.
func PeriodicOrbit(K float64, p, q int, c float64) ([]float64, error) {
	base := make([]float64, q) // c + 2 pi p k/q, reduced modulo 2 pi
	for k := range base {
		base[k] = Mod2Pi(c + twoPi*float64((p*k)%q)/float64(q))
	}
	phi := make([]float64, q) // the offsets; their second differences are exact
	e := make([]float64, q)
	extra := 0
	for it := 0; it < 80; it++ {
		emax := 0.0
		for k := range phi {
			next, prev := phi[(k+1)%q], phi[(k+q-1)%q]
			e[k] = next - 2*phi[k] + prev - K*math.Sin(base[k]+phi[k])
			emax = math.Max(emax, math.Abs(e[k]))
		}
		if emax < 1e-12 {
			extra++ // a few more steps take the error down to rounding
			if extra > 3 {
				th := make([]float64, q)
				for k := range th {
					th[k] = Mod2Pi(base[k] + phi[k])
				}
				return th, nil
			}
		}
		a := make([][]float64, q)
		for k := range a {
			a[k] = make([]float64, q)
			a[k][k] = -2 - K*math.Cos(base[k]+phi[k])
			a[k][(k+1)%q]++
			a[k][(k+q-1)%q]++
		}
		d, err := solve(a, e)
		if err != nil {
			return nil, err
		}
		for k := range phi {
			phi[k] -= d[k]
		}
	}
	return nil, fmt.Errorf("no periodic orbit of type %d/%d found at K = %g", p, q, K)
}

// solve solves a x = b by Gaussian elimination with partial pivoting; it
// overwrites a.
func solve(a [][]float64, b []float64) ([]float64, error) {
	n := len(b)
	x := append([]float64(nil), b...)
	for j := 0; j < n; j++ {
		piv := j
		for i := j + 1; i < n; i++ {
			if math.Abs(a[i][j]) > math.Abs(a[piv][j]) {
				piv = i
			}
		}
		if a[piv][j] == 0 {
			return nil, fmt.Errorf("singular matrix")
		}
		a[j], a[piv] = a[piv], a[j]
		x[j], x[piv] = x[piv], x[j]
		for i := j + 1; i < n; i++ {
			f := a[i][j] / a[j][j]
			if f == 0 {
				continue
			}
			for k := j; k < n; k++ {
				a[i][k] -= f * a[j][k]
			}
			x[i] -= f * x[j]
		}
	}
	for j := n - 1; j >= 0; j-- {
		for k := j + 1; k < n; k++ {
			x[j] -= a[j][k] * x[k]
		}
		x[j] /= a[j][j]
	}
	return x, nil
}

// Residue returns Greene's residue (2 - tr M)/4 of a periodic orbit with the
// angles th, where M is the product of the Jacobian matrices around it. The
// orbit is elliptic when 0 < R < 1 and hyperbolic when R < 0 or R > 1.
func Residue(K float64, th []float64) float64 {
	M := Identity
	for _, t := range th {
		M = Jacobian(K, t).Mul(M)
	}
	return (2 - M.Trace()) / 4
}

// IsMinimum reports whether the periodic orbit with the angles th is a strict
// local minimum of the action W, the sum of h(theta_k, theta_{k+1}) over one
// period with h(theta, theta') = (theta' - theta)^2/2 - K cos theta: whether
// the Hessian of W, with 2 + K cos theta_k on the diagonal and -1 beside it
// and in the corners, is positive definite. It tries a Cholesky
// factorization, which succeeds exactly for positive definite matrices.
func IsMinimum(K float64, th []float64) bool {
	q := len(th)
	a := make([][]float64, q)
	for k := range a {
		a[k] = make([]float64, q)
	}
	for k := range a {
		a[k][k] += 2 + K*math.Cos(th[k])
		a[k][(k+1)%q]--
		a[k][(k+q-1)%q]--
	}
	for j := 0; j < q; j++ {
		d := a[j][j]
		for k := 0; k < j; k++ {
			d -= a[j][k] * a[j][k]
		}
		if d <= 0 {
			return false
		}
		a[j][j] = math.Sqrt(d)
		for i := j + 1; i < q; i++ {
			s := a[i][j]
			for k := 0; k < j; k++ {
				s -= a[i][k] * a[j][k]
			}
			a[i][j] = s / a[j][j]
		}
	}
	return true
}

// Diophantine returns the least value of q^2 |omega - p/q| over the
// fractions p/q with 1 <= q <= Q, and the q where it occurs.
func Diophantine(omega float64, Q int) (float64, int) {
	best, at := math.Inf(1), 0
	for q := 1; q <= Q; q++ {
		x := float64(q) * omega
		d := math.Abs(x - math.Round(x))
		if v := float64(q) * d; v < best {
			best, at = v, q
		}
	}
	return best, at
}

// Curve is a closed convex curve in the plane, traversed counterclockwise as
// the parameter runs over one period.
type Curve interface {
	Point(t float64) (x, y float64)
	Tangent(t float64) (dx, dy float64)
	Period() float64
}

// Ellipse is the curve (A cos t, B sin t).
type Ellipse struct{ A, B float64 }

// Point returns the point with the parameter t.
func (e Ellipse) Point(t float64) (float64, float64) { return e.A * math.Cos(t), e.B * math.Sin(t) }

// Tangent returns the derivative of Point at t.
func (e Ellipse) Tangent(t float64) (float64, float64) { return -e.A * math.Sin(t), e.B * math.Cos(t) }

// Period returns 2 pi.
func (e Ellipse) Period() float64 { return twoPi }

// Stadium is the boundary of the set of points within R of the segment from
// (-L, 0) to (L, 0), with the arc length t as parameter, starting at (L, -R).
type Stadium struct{ L, R float64 }

// Period returns the length 4L + 2 pi R.
func (s Stadium) Period() float64 { return 4*s.L + twoPi*s.R }

func (s Stadium) piece(t float64) (x, y, dx, dy float64) {
	t = math.Mod(t, s.Period())
	if t < 0 {
		t += s.Period()
	}
	arc := math.Pi * s.R
	switch {
	case t < arc: // the right half circle
		phi := -math.Pi/2 + t/s.R
		return s.L + s.R*math.Cos(phi), s.R * math.Sin(phi), -math.Sin(phi), math.Cos(phi)
	case t < arc+2*s.L: // the top segment, from right to left
		return s.L - (t - arc), s.R, -1, 0
	case t < 2*arc+2*s.L: // the left half circle
		phi := math.Pi/2 + (t-arc-2*s.L)/s.R
		return -s.L + s.R*math.Cos(phi), s.R * math.Sin(phi), -math.Sin(phi), math.Cos(phi)
	default: // the bottom segment, from left to right
		return -s.L + (t - 2*arc - 2*s.L), -s.R, 1, 0
	}
}

// Point returns the point at arc length t.
func (s Stadium) Point(t float64) (float64, float64) {
	x, y, _, _ := s.piece(t)
	return x, y
}

// Tangent returns the unit tangent at arc length t.
func (s Stadium) Tangent(t float64) (float64, float64) {
	_, _, dx, dy := s.piece(t)
	return dx, dy
}

// Bounce returns the next point of a billiard orbit: from the point with the
// parameter t, a ball leaves with the unit velocity (vx, vy), which points
// into the table. Bounce returns the parameter of the point where it hits
// the curve, reduced to one period, and the velocity after the reflection.
func Bounce(c Curve, t, vx, vy float64) (float64, float64, float64) {
	// region billiard
	x0, y0 := c.Point(t)
	P := c.Period()
	// side(s) > 0 while c(t+s) lies to the right of the ray, <= 0 after it
	side := func(s float64) float64 {
		x, y := c.Point(t + s)
		return ((x-x0)*vy - (y-y0)*vx) / s
	}
	const scan = 64
	lo, hi := 0.0, P
	for j := 1; j < scan; j++ {
		if side(P*float64(j)/scan) <= 0 {
			hi = P * float64(j) / scan
			break
		}
		lo = P * float64(j) / scan
	}
	for i := 0; i < 200; i++ { // bisection down to the last bit
		mid := (lo + hi) / 2
		if mid <= lo || mid >= hi {
			break
		}
		if side(mid) > 0 {
			lo = mid
		} else {
			hi = mid
		}
	}
	t2 := math.Mod(t+(lo+hi)/2, P)
	tx, ty := c.Tangent(t2)
	n := math.Hypot(tx, ty)
	tx, ty = tx/n, ty/n
	d := vx*tx + vy*ty // reflect: keep the tangential part, reverse the normal part
	return t2, 2*d*tx - vx, 2*d*ty - vy
	// endregion
}

// Joachimsthal returns <A x, v> = x vx/a^2 + y vy/b^2 for the point x with
// the parameter t of the ellipse e and the unit velocity v leaving it. The
// billiard map keeps it.
func Joachimsthal(e Ellipse, t, vx, vy float64) float64 {
	return math.Cos(t)*vx/e.A + math.Sin(t)*vy/e.B
}

// Inward returns the unit vector that makes the angle alpha in (0, pi) with
// the tangent of c at t, turning to the inside of the table.
func Inward(c Curve, t, alpha float64) (float64, float64) {
	tx, ty := c.Tangent(t)
	n := math.Hypot(tx, ty)
	tx, ty = tx/n, ty/n
	ca, sa := math.Cos(alpha), math.Sin(alpha)
	return ca*tx - sa*ty, sa*tx + ca*ty
}

// Caustic returns the parameter lambda = a^2 b^2 J^2 of the confocal conic
// x^2/(a^2 - lambda) + y^2/(b^2 - lambda) = 1 that every chord of a billiard
// orbit in the ellipse e with the Joachimsthal integral J touches. The conic
// is an ellipse when lambda < b^2 and a hyperbola when b^2 < lambda < a^2.
func Caustic(e Ellipse, J float64) float64 { return e.A * e.A * e.B * e.B * J * J }

// Tangency returns <Bx,v>^2 - <Bv,v>(<Bx,x> - 1) with B = diag(1/(a^2 -
// lambda), 1/(b^2 - lambda)), which vanishes exactly when the line through
// (x, y) with the direction v touches the conic of Caustic.
func Tangency(e Ellipse, lambda, x, y, vx, vy float64) float64 {
	p, q := 1/(e.A*e.A-lambda), 1/(e.B*e.B-lambda)
	bxv := p*x*vx + q*y*vy
	return bxv*bxv - (p*vx*vx+q*vy*vy)*(p*x*x+q*y*y-1)
}
