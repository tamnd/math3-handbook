// Package horseshoe computes with the linear horseshoe and the Hénon map
// (N10 Chapter 9). Map and Inverse are the linear horseshoe of the square
// S = [0,1]^2, Code reads the symbols of a point and Point builds the point
// of a periodic itinerary. Henon and HenonInv are the map
// F(u, w) = (a - u^2 + b w, u) and its inverse; Radius, Floor and Threshold
// give the square Q = [-R, R]^2 and the bounds of the proof of Devaney and
// Nitecki. Orbit finds the periodic orbit of a given word by a contraction
// and polishes it by Newton's method (alg:hors-periodic), and Boxes covers
// the points that stay in Q for n steps forward and back by boxes, with
// interval arithmetic and bisection, and reads their codes (alg:hors-henon).
package horseshoe

import (
	"errors"
	"math"
)

// Map applies the linear horseshoe f to p = (x, y) in the strips
// V0 = [0, 1/3] x [0, 1] and V1 = [2/3, 1] x [0, 1]. It reports false for
// the points of the middle strip, which the bend of f sends out of S.
func Map(x, y float64) (float64, float64, bool) {
	switch {
	case x < 0 || x > 1 || y < 0 || y > 1:
		return 0, 0, false
	case x <= 1.0/3:
		return 3 * x, y / 3, true
	case x >= 2.0/3:
		return 3 - 3*x, 1 - y/3, true
	}
	return 0, 0, false
}

// Inverse applies the inverse of f to p in the horizontal strips
// H0 = [0, 1] x [0, 1/3] and H1 = [0, 1] x [2/3, 1].
func Inverse(x, y float64) (float64, float64, bool) {
	switch {
	case x < 0 || x > 1 || y < 0 || y > 1:
		return 0, 0, false
	case y <= 1.0/3:
		return x / 3, 3 * y, true
	case y >= 2.0/3:
		return 1 - x/3, 3 - 3*y, true
	}
	return 0, 0, false
}

// Code returns the symbols s_{-n}, ..., s_{n-1} of p, with s_k = j when
// f^k(p) lies in Vj, as the slice c with c[k+n] = s_k. It reports false
// when the orbit leaves S within these steps.
func Code(x, y float64, n int) ([]int, bool) {
	c := make([]int, 2*n)
	u, v := x, y
	for k := 0; k < n; k++ {
		c[n+k] = side(u)
		var ok bool
		if u, v, ok = Map(u, v); !ok {
			return nil, false
		}
	}
	u, v = x, y
	for k := 1; k <= n; k++ {
		var ok bool
		if u, v, ok = Inverse(u, v); !ok {
			return nil, false
		}
		c[n-k] = side(u)
	}
	return c, true
}

func side(x float64) int {
	if x < 0.5 {
		return 0
	}
	return 1
}

// branch is the inverse branch g_s of the tent map T: g_0(t) = t/3 and
// g_1(t) = 1 - t/3.
func branch(s int, t float64) float64 {
	if s == 0 {
		return t / 3
	}
	return 1 - t/3
}

// Point returns the point of the invariant set whose itinerary is the word
// w repeated in both directions: x has the T-itinerary w_0 w_1 ..., and y
// has the T-itinerary s_{-1} s_{-2} ... = w_{n-1} w_{n-2} ....
func Point(w []int) (float64, float64) {
	n := len(w)
	x, y := 0.0, 0.0
	for r := 0; r < 40; r++ {
		for k := n - 1; k >= 0; k-- {
			x = branch(w[k], x)
		}
		for k := 0; k < n; k++ {
			y = branch(w[k], y)
		}
	}
	return x, y
}

// Henon applies F(u, w) = (a - u^2 + b w, u).
func Henon(a, b, u, w float64) (float64, float64) {
	return a - u*u + b*w, u
}

// HenonInv applies the inverse F^{-1}(u, w) = (w, (u - a + w^2) / b).
func HenonInv(a, b, u, w float64) (float64, float64) {
	return w, (u - a + w*w) / b
}

// H applies the map of Hénon H(x, y) = (1 - a x^2 + y, b x).
func H(a, b, x, y float64) (float64, float64) {
	return 1 - a*x*x + y, b * x
}

// HInv applies the inverse H^{-1}(x, y) = (y / b, x - 1 + a y^2 / b^2).
func HInv(a, b, x, y float64) (float64, float64) {
	return y / b, x - 1 + a*y*y/(b*b)
}

// Radius returns R, the positive root of R^2 = a + (1 + |b|) R.
func Radius(a, b float64) float64 {
	beta := 1 + math.Abs(b)
	return (beta + math.Sqrt(beta*beta+4*a)) / 2
}

// Floor returns m = sqrt(a - (1 + |b|) R), the least value of |u| on the
// orbits that stay in Q, or 0 when a - (1 + |b|) R < 0.
func Floor(a, b float64) float64 {
	d := a - (1+math.Abs(b))*Radius(a, b)
	if d <= 0 {
		return 0
	}
	return math.Sqrt(d)
}

// Threshold returns (5 + 2 sqrt 5)(1 + |b|)^2 / 4, the value of a above
// which m > (1 + |b|) / 2.
func Threshold(b float64) float64 {
	beta := 1 + math.Abs(b)
	return (5 + 2*math.Sqrt(5)) * beta * beta / 4
}

// ErrSmall says that a is not above the threshold.
var ErrSmall = errors.New("horseshoe: a is not above the threshold")

// Orbit returns the periodic orbit u_0, ..., u_{n-1} of F whose signs are
// the word w: u_k < 0 when w_k = 0 and u_k > 0 when w_k = 1. The points of
// the orbit are (u_k, u_{k-1}), indices mod n. It also returns the largest
// residual |u_{k+1} - a + u_k^2 - b u_{k-1}| after the Newton steps.
func Orbit(a, b float64, w []int) ([]float64, float64, error) {
	if a <= Threshold(b) {
		return nil, 0, ErrSmall
	}
	n := len(w)
	// region periodic
	u := make([]float64, n)
	sign := func(k int) float64 {
		if w[k] == 0 {
			return -1
		}
		return 1
	}
	for k := range u {
		u[k] = sign(k) * Radius(a, b)
	}
	// the contraction T(u)_k = s_k sqrt(a - u_{k+1} + b u_{k-1})
	for it := 0; it < 60; it++ {
		v := make([]float64, n)
		for k := range v {
			v[k] = sign(k) * math.Sqrt(a-u[(k+1)%n]+b*u[(k+n-1)%n])
		}
		u = v
	}
	// Newton's method on G(u)_k = u_{k+1} - a + u_k^2 - b u_{k-1}
	for it := 0; it < 3; it++ {
		du := newton(a, b, u)
		for k := range u {
			u[k] -= du[k]
		}
	}
	// endregion periodic
	return u, residual(a, b, u), nil
}

func residual(a, b float64, u []float64) float64 {
	n, r := len(u), 0.0
	for k := range u {
		r = math.Max(r, math.Abs(u[(k+1)%n]-a+u[k]*u[k]-b*u[(k+n-1)%n]))
	}
	return r
}

// newton solves J du = G(u) for the cyclic Jacobian J with 2 u_k on the
// diagonal, 1 at (k, k+1) and -b at (k, k-1), by Gaussian elimination.
func newton(a, b float64, u []float64) []float64 {
	n := len(u)
	m := make([][]float64, n)
	for k := range m {
		m[k] = make([]float64, n+1)
		m[k][k] += 2 * u[k]
		m[k][(k+1)%n] += 1
		m[k][(k+n-1)%n] -= b
		m[k][n] = u[(k+1)%n] - a + u[k]*u[k] - b*u[(k+n-1)%n]
	}
	for c := 0; c < n; c++ {
		p := c
		for r := c + 1; r < n; r++ {
			if math.Abs(m[r][c]) > math.Abs(m[p][c]) {
				p = r
			}
		}
		m[c], m[p] = m[p], m[c]
		for r := 0; r < n; r++ {
			if r == c || m[r][c] == 0 {
				continue
			}
			f := m[r][c] / m[c][c]
			for j := c; j <= n; j++ {
				m[r][j] -= f * m[c][j]
			}
		}
	}
	x := make([]float64, n)
	for k := range x {
		x[k] = m[k][n] / m[k][k]
	}
	return x
}

// Periodic finds the points z with F^n(z) = z in Q, one for each of the
// 2^n words of length n, and returns how many distinct points it found
// (two points count as one when they agree to 1e-9).
func Periodic(a, b float64, n int) (int, error) {
	var pts [][2]float64
	for c := 0; c < 1<<n; c++ {
		w := make([]int, n)
		for k := range w {
			w[k] = c >> (n - 1 - k) & 1
		}
		u, r, err := Orbit(a, b, w)
		if err != nil {
			return 0, err
		}
		if r > 1e-9 {
			return 0, errors.New("horseshoe: Newton did not converge")
		}
		z := [2]float64{u[0], u[n-1]}
		dup := false
		for _, q := range pts {
			if math.Abs(q[0]-z[0]) < 1e-9 && math.Abs(q[1]-z[1]) < 1e-9 {
				dup = true
			}
		}
		if !dup {
			pts = append(pts, z)
		}
	}
	return len(pts), nil
}

// Interval is a closed interval [Lo, Hi].
type Interval struct{ Lo, Hi float64 }

func add(p, q Interval) Interval { return Interval{p.Lo + q.Lo, p.Hi + q.Hi} }

func scale(c float64, p Interval) Interval {
	if c >= 0 {
		return Interval{c * p.Lo, c * p.Hi}
	}
	return Interval{c * p.Hi, c * p.Lo}
}

func square(p Interval) Interval {
	l, h := p.Lo*p.Lo, p.Hi*p.Hi
	if p.Lo <= 0 && p.Hi >= 0 {
		return Interval{0, math.Max(l, h)}
	}
	return Interval{math.Min(l, h), math.Max(l, h)}
}

// Box is the rectangle U x W.
type Box struct{ U, W Interval }

// image returns a box that contains F(B), or F^{-1}(B) when back is true.
func image(a, b float64, B Box, back bool) Box {
	if back {
		return Box{B.W, scale(1/b, add(add(B.U, Interval{-a, -a}), square(B.W)))}
	}
	return Box{add(Interval{a, a}, add(scale(-1, square(B.U)), scale(b, B.W))), B.U}
}

func meets(B Box, r float64) bool {
	return B.U.Hi >= -r && B.U.Lo <= r && B.W.Hi >= -r && B.W.Lo <= r
}

// Boxes covers the set of the points z of Q with F^k(z) in Q for
// |k| <= n by boxes of side at most tol, and returns them with their codes
// s_{-n} ... s_{n-1}, the signs of the first coordinates of F^k(z). A code
// is -1 at the places where the box does not decide the sign; such a box is
// bisected further, down to the side tol/64.
func Boxes(a, b float64, n int, tol float64) ([]Box, [][]int) {
	r := Radius(a, b)
	var out []Box
	var codes [][]int
	// region boxes
	var visit func(B Box)
	visit = func(B Box) {
		c := make([]int, 2*n)
		for _, back := range []bool{false, true} {
			C := B
			for k := 0; k <= n; k++ {
				if k > 0 {
					C = image(a, b, C, back)
				}
				if !meets(C, r) {
					return
				}
				i := n + k
				if back {
					i = n - k
				}
				if i >= 0 && i < 2*n {
					c[i] = signOf(C.U)
				}
			}
		}
		side := math.Max(B.U.Hi-B.U.Lo, B.W.Hi-B.W.Lo)
		if side <= tol && (decided(c) || side <= tol/64) {
			out, codes = append(out, B), append(codes, c)
			return
		}
		if B.U.Hi-B.U.Lo >= B.W.Hi-B.W.Lo {
			mid := (B.U.Lo + B.U.Hi) / 2
			visit(Box{Interval{B.U.Lo, mid}, B.W})
			visit(Box{Interval{mid, B.U.Hi}, B.W})
		} else {
			mid := (B.W.Lo + B.W.Hi) / 2
			visit(Box{B.U, Interval{B.W.Lo, mid}})
			visit(Box{B.U, Interval{mid, B.W.Hi}})
		}
	}
	visit(Box{Interval{-r, r}, Interval{-r, r}})
	// endregion boxes
	return out, codes
}

func decided(c []int) bool {
	for _, v := range c {
		if v < 0 {
			return false
		}
	}
	return true
}

func signOf(p Interval) int {
	switch {
	case p.Hi < 0:
		return 0
	case p.Lo > 0:
		return 1
	}
	return -1
}

// Distinct returns the number of distinct codes without a -1, and the number
// of codes with one.
func Distinct(codes [][]int) (int, int) {
	seen := map[string]bool{}
	open := 0
	for _, c := range codes {
		s := make([]byte, len(c))
		bad := false
		for i, v := range c {
			if v < 0 {
				bad = true
			}
			s[i] = byte('0' + v)
		}
		if bad {
			open++
			continue
		}
		seen[string(s)] = true
	}
	return len(seen), open
}
