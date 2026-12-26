// Package simonscone has the programs of N20, Chapter 12: curves of least
// weighted length in the quarter plane, the field of the Simons cone, and the
// first eigenvalue of the second variation on a ring of a cone.
package simonscone

import (
	"container/heap"
	"math"
	"math/big"
)

// Diagonal returns the cost of the diagonal from (1, 1) to 0 with the weight
// (uv)^k.
func Diagonal(k int) float64 { return math.Sqrt2 / float64(2*k+1) }

// Density returns the density at the vertex of the cone over the product of
// two spheres of dimension k.
func Density(k int) float64 {
	s := float64(k+1) * ball(k+1)
	return s * s / (math.Pow(2, float64(k)) * float64(2*k+1) * ball(2*k+1))
}

// ball returns the volume of the unit ball of dimension n.
func ball(n int) float64 {
	h := float64(n) / 2
	return math.Pow(math.Pi, h) / math.Gamma(h+1)
}

// Nodes and weights of Gauss and Legendre on [0, 1], exact for polynomials of
// degree at most 7.
var gauss = [4][2]float64{
	{0.5 - 0.8611363115940526/2, 0.3478548451374538 / 2},
	{0.5 - 0.3399810435848563/2, 0.6521451548625461 / 2},
	{0.5 + 0.3399810435848563/2, 0.6521451548625461 / 2},
	{0.5 + 0.8611363115940526/2, 0.3478548451374538 / 2},
}

// region segment

// Point is a point (u, v) of the closed quarter plane.
type Point struct{ U, V float64 }

// Segment returns the integral of (uv)^k along the segment from p to q.
// It is exact up to rounding for k <= 3.
func Segment(p, q Point, k int) float64 {
	sum := 0.0
	for _, g := range gauss {
		u := p.U + g[0]*(q.U-p.U)
		v := p.V + g[0]*(q.V-p.V)
		sum += g[1] * math.Pow(u*v, float64(k))
	}
	return sum * math.Hypot(q.U-p.U, q.V-p.V)
}

// endregion

type item struct {
	i, j int
	cost float64
}

type queue []item

func (q queue) Len() int           { return len(q) }
func (q queue) Less(a, b int) bool { return q[a].cost < q[b].cost }
func (q queue) Swap(a, b int)      { q[a], q[b] = q[b], q[a] }
func (q *queue) Push(x any)        { *q = append(*q, x.(item)) }
func (q *queue) Pop() any {
	old := *q
	x := old[len(old)-1]
	*q = old[:len(old)-1]
	return x
}

func gcd(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	return max(a, -a)
}

// region grid

// GridLeast returns the least cost of a path from (1, 1) to an axis on the
// grid with step 1/n in the unit square. A step of a path moves by at most
// reach cells in each direction. The second value is the end point.
func GridLeast(k, n, reach int) (float64, Point) {
	at := func(i, j int) Point {
		return Point{float64(i) / float64(n), float64(j) / float64(n)}
	}
	best := make([]float64, (n+1)*(n+1))
	for i := range best {
		best[i] = math.Inf(1)
	}
	q := &queue{{n, n, 0}}
	for q.Len() > 0 {
		x := heap.Pop(q).(item)
		if x.i == 0 || x.j == 0 {
			return x.cost, at(x.i, x.j)
		}
		if x.cost > best[x.i*(n+1)+x.j] {
			continue
		}
		for di := -reach; di <= reach; di++ {
			for dj := -reach; dj <= reach; dj++ {
				i, j := x.i+di, x.j+dj
				if gcd(di, dj) != 1 || i < 0 || j < 0 || i > n || j > n {
					continue
				}
				c := x.cost + Segment(at(x.i, x.j), at(i, j), k)
				if c < best[i*(n+1)+j] {
					best[i*(n+1)+j] = c
					heap.Push(q, item{i, j, c})
				}
			}
		}
	}
	return math.Inf(1), Point{}
}

// endregion

// region shoot

// Shoot follows the curve of a minimal hypersurface from (1, 0) up to its
// first point on the diagonal, or up to the arc length limit. It scales the
// curve so that this point is (1, 1), and returns the cost and the end (a, 0).
func Shoot(k int, h, limit float64) (cost, a float64, ok bool) {
	kf := float64(k)
	f := func(y [4]float64) [4]float64 {
		sin, cos := math.Sincos(y[2])
		return [4]float64{cos, sin, kf * (cos/y[1] - sin/y[0]),
			math.Pow(y[0]*y[1], kf)}
	}
	// The first terms of the power series at the axis.
	e := h / 10
	y := [4]float64{1 + kf*e*e/(2*(kf+1)), e, math.Pi/2 - kf*e/(kf+1),
		math.Pow(e, kf+1) / (kf + 1)}
	for s := e; s < limit; {
		step := h * math.Max(math.Min(1, 20*y[1]), s)
		z := rk4(f, y, step)
		if z[0] <= z[1] {
			t := (y[0] - y[1]) / ((y[0] - y[1]) - (z[0] - z[1]))
			u := y[0] + t*(z[0]-y[0])
			c := y[3] + t*(z[3]-y[3])
			return c / math.Pow(u, 2*kf+1), 1 / u, true
		}
		y, s = z, s+step
	}
	return 0, 0, false
}

// endregion

func rk4(f func([4]float64) [4]float64, y [4]float64, h float64) [4]float64 {
	add := func(a, b [4]float64, c float64) [4]float64 {
		for i := range a {
			a[i] += c * b[i]
		}
		return a
	}
	k1 := f(y)
	k2 := f(add(y, k1, h/2))
	k3 := f(add(y, k2, h/2))
	k4 := f(add(y, k3, h))
	return add(add(add(add(y, k1, h/6), k2, h/3), k3, h/3), k4, h/6)
}

// region divergence

// Numerator returns |grad f|^3 div(xi) for the field of the Simons cone as an
// exact fraction, at a point with the squares u2 = |x|^2 and v2 = |y|^2.
func Numerator(u2, v2 *big.Rat, k int64) *big.Rat {
	r := func(n int64) *big.Rat { return big.NewRat(n, 1) }
	mul := func(a, b *big.Rat) *big.Rat { return new(big.Rat).Mul(a, b) }
	sub := func(a, b *big.Rat) *big.Rat { return new(big.Rat).Sub(a, b) }
	s := new(big.Rat).Add(u2, v2)
	p := mul(u2, v2)
	rest := sub(mul(r(k), mul(s, s)), mul(r(3*(k+1)), p))
	return mul(mul(sub(u2, v2), s), rest)
}

// endregion

// region eigenvalue

// RingEigenvalue returns the least quotient of the second variation and the
// integral of phi^2/r^2 over functions on the ring 1 < r < R of a cone in R^n
// with |A|^2 = c/r^2 that are 0 for r = 1 and r = R. It uses cells equal
// steps in log r.
func RingEigenvalue(n int, c, R float64, cells int) float64 {
	h := math.Log(R) / float64(cells)
	weight := func(s float64) float64 { return math.Exp(float64(n-3) * s) }
	// below reports whether some eigenvalue is less than x: then a pivot of
	// the elimination for the tridiagonal matrix is negative.
	below := func(x float64) bool {
		pivot, left := math.Inf(1), 0.0
		for i := 1; i < cells; i++ {
			s := float64(i) * h
			right := weight(s+h/2) / h
			if i == 1 {
				left = weight(s-h/2) / h
			}
			pivot = left + right - (c+x)*h*weight(s) - left*left/pivot
			if pivot < 0 {
				return true
			}
			left = right
		}
		return false
	}
	lo, hi := -c-1, 1e6
	for range 100 {
		if mid := (lo + hi) / 2; below(mid) {
			hi = mid
		} else {
			lo = mid
		}
	}
	return (lo + hi) / 2
}

// endregion
