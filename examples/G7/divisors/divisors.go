// Package divisors computes the divisors of functions on curves y^2 = h(x) over F_p, bases of the spaces L(nO), and the
// numbers of points of smooth cubics.
package divisors

// This file serves G7, Chapter 8, "Divisors and the Riemann-Roch theorem on curves".

import "sort"

// Poly is a polynomial over F_p. The entry i is the coefficient of x^i, in
// the range 0 to p-1, and the last entry is not 0. The empty slice is 0.
type Poly []int

// Curve is the curve y^2 = h(x) over F_p, for an odd prime p and a
// polynomial h of odd degree with simple roots over the algebraic closure.
type Curve struct {
	P int
	H Poly
}

// Func is the function A(x) + B(x) y on the affine curve.
type Func struct{ A, B Poly }

// Point is a point of the affine curve with coordinates in F_p.
type Point struct{ X, Y int }

// Divisor is the divisor of a function A(x) + B(x) y. Orders holds the
// nonzero orders at the points with coordinates in F_p. Rest is the sum of
// the orders at all other affine points over the algebraic closure. AtO is
// the order at the point O at infinity.
type Divisor struct {
	Orders map[Point]int
	Rest   int
	AtO    int
}

// infinite stands for the order of the function 0.
const infinite = 1 << 20

// trim reduces the coefficients modulo p and removes zeros at the end.
func (c Curve) trim(a Poly) Poly {
	b := make(Poly, len(a))
	for i, v := range a {
		b[i] = ((v % c.P) + c.P) % c.P
	}
	for len(b) > 0 && b[len(b)-1] == 0 {
		b = b[:len(b)-1]
	}
	return b
}

// combine returns a + s b.
func (c Curve) combine(a, b Poly, s int) Poly {
	r := make(Poly, max(len(a), len(b)))
	copy(r, a)
	for i, v := range b {
		r[i] += s * v
	}
	return c.trim(r)
}

// mul returns the product a b.
func (c Curve) mul(a, b Poly) Poly {
	if len(a) == 0 || len(b) == 0 {
		return nil
	}
	r := make(Poly, len(a)+len(b)-1)
	for i, v := range a {
		for j, w := range b {
			r[i+j] = (r[i+j] + v*w) % c.P
		}
	}
	return c.trim(r)
}

// Eval returns a(x).
func (c Curve) Eval(a Poly, x int) int {
	r := 0
	for i := len(a) - 1; i >= 0; i-- {
		r = (r*x + a[i]) % c.P
	}
	return r
}

// split writes a = (x - t)^n b with b(t) not 0 and returns n and b.
func (c Curve) split(a Poly, t int) (int, Poly) {
	if len(a) == 0 {
		return infinite, nil
	}
	n := 0
	for c.Eval(a, t) == 0 {
		b := make(Poly, len(a)-1)
		carry := 0
		for i := len(a) - 1; i > 0; i-- {
			carry = (carry*t + a[i]) % c.P
			b[i-1] = carry
		}
		a, n = b, n+1
	}
	return n, a
}

// Mul returns the product of two functions, with y^2 replaced by h(x).
func (c Curve) Mul(f, g Func) Func {
	return Func{
		c.combine(c.mul(f.A, g.A), c.mul(c.mul(f.B, g.B), c.H), 1),
		c.combine(c.mul(f.A, g.B), c.mul(f.B, g.A), 1),
	}
}

// Norm returns the polynomial A^2 - B^2 h, the product of A + By and A - By.
func (c Curve) Norm(f Func) Poly {
	return c.combine(c.mul(f.A, f.A), c.mul(c.mul(f.B, f.B), c.H), -1)
}

// Over returns the points of the curve over x with coordinates in F_p.
func (c Curve) Over(x int) []Point {
	var r []Point
	for y := 0; y < c.P; y++ {
		if y*y%c.P == c.Eval(c.H, x) {
			r = append(r, Point{x, y})
		}
	}
	return r
}

// Order returns the order of f, not 0, at a point with coordinates in F_p.
func (c Curve) Order(f Func, q Point) int {
	m, a := c.split(f.A, q.X)
	n, b := c.split(f.B, q.X)
	if q.Y == 0 { // x - q.X has order 2, and y has order 1
		return min(2*m, 2*n+1)
	}
	r := min(m, n) // the common power of x - q.X
	if m != n || (c.Eval(a, q.X)+c.Eval(b, q.X)*q.Y)%c.P != 0 {
		return r
	}
	n, _ = c.split(c.Norm(f), q.X)
	return n - r
}

// region divisor

// Div returns the divisor of f, not 0.
func (c Curve) Div(f Func) Divisor {
	d := Divisor{Orders: map[Point]int{}, AtO: 2 - 2*len(f.A)} // the degree of A is len(f.A)-1
	if len(f.B) > 0 {
		d.AtO = min(d.AtO, 3-2*len(f.B)-len(c.H))
	}
	norm := c.Norm(f)
	for x := 0; x < c.P; x++ {
		var n int
		n, norm = c.split(norm, x)
		if points := c.Over(x); len(points) == 0 {
			d.Rest += n
		} else {
			for _, q := range points {
				if o := c.Order(f, q); o != 0 {
					d.Orders[q] = o
				}
			}
		}
	}
	d.Rest += len(norm) - 1 // zeros over x outside F_p
	return d
}

// endregion

// Degree returns the sum of all orders.
func (d Divisor) Degree() int {
	s := d.Rest + d.AtO
	for _, n := range d.Orders {
		s += n
	}
	return s
}

// region basis

// Monomial is the function x^I y^J, with J = 0 or 1.
type Monomial struct{ I, J, Pole int }

// Basis returns a basis of L(nO) for y^2 = h(x) with deg h = e odd. The
// functions are ordered by the order of their pole at O.
func Basis(e, n int) []Monomial {
	var r []Monomial
	for j := 0; j <= 1; j++ {
		for i := 0; 2*i+e*j <= n; i++ {
			r = append(r, Monomial{i, j, 2*i + e*j})
		}
	}
	sort.Slice(r, func(a, b int) bool { return r[a].Pole < r[b].Pole })
	return r
}

// endregion

// region count

// Counts returns, for all smooth cubics y^2 = x^3 + ax + b over F_p with
// p > 3, how often each number of points occurs. The point O is counted.
func Counts(p int) map[int]int {
	r := map[int]int{}
	for a := 0; a < p; a++ {
		for b := 0; b < p; b++ {
			if (4*a*a*a+27*b*b)%p == 0 {
				continue // x^3 + ax + b has a double root
			}
			c, n := Curve{p, Poly{b, a, 0, 1}}, 1
			for x := 0; x < p; x++ {
				n += len(c.Over(x))
			}
			r[n]++
		}
	}
	return r
}

// endregion
