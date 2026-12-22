// Package metrics computes with Riemannian metrics that are given by a
// function: the length of a polygon, the distance by shortest paths on a grid
// (alg:rmet-length-grid), a reduced basis of a plane lattice (alg:rmet-lattice)
// and the volume of complex projective space by a random sum.
package metrics

import (
	"container/heap"
	"math"
	"math/rand"
)

// Point is a point of the plane, or a vector.
type Point [2]float64

// Metric gives the components E = g11, F = g12, G = g22 of a metric on a part
// of the plane at the point p.
type Metric func(p Point) (E, F, G float64)

// Norm returns the length of the vector v at the point p.
func (g Metric) Norm(p, v Point) float64 {
	e, f, h := g(p)
	return math.Sqrt(e*v[0]*v[0] + 2*f*v[0]*v[1] + h*v[1]*v[1])
}

// Area returns the density sqrt(EG - F^2) at p.
func (g Metric) Area(p Point) float64 {
	e, f, h := g(p)
	return math.Sqrt(e*h - f*f)
}

// Euclid is the flat metric of the plane.
func Euclid(p Point) (E, F, G float64) { return 1, 0, 1 }

// HalfPlane is the metric (dx^2 + dy^2)/y^2 of the upper half-plane.
func HalfPlane(p Point) (E, F, G float64) {
	c := 1 / (p[1] * p[1])
	return c, 0, c
}

// Ball is the metric 4(dx^2 + dy^2)/(1 - x^2 - y^2)^2 of the unit disc.
func Ball(p Point) (E, F, G float64) {
	c := 2 / (1 - p[0]*p[0] - p[1]*p[1])
	return c * c, 0, c * c
}

// Stereo is the round metric 4(du^2 + dv^2)/(1 + u^2 + v^2)^2 of the unit
// sphere in a stereographic chart.
func Stereo(p Point) (E, F, G float64) {
	c := 2 / (1 + p[0]*p[0] + p[1]*p[1])
	return c * c, 0, c * c
}

// HalfPlaneDistance is the distance arcosh(1 + |p - q|^2/(2 p_y q_y)).
func HalfPlaneDistance(p, q Point) float64 {
	dx, dy := p[0]-q[0], p[1]-q[1]
	return math.Acosh(1 + (dx*dx+dy*dy)/(2*p[1]*q[1]))
}

// Length returns the length of the polygon with the given corners, by the
// midpoint rule with n parts on each side.
func Length(g Metric, corners []Point, n int) float64 {
	sum := 0.0
	for i := 1; i < len(corners); i++ {
		p, q := corners[i-1], corners[i]
		v := Point{(q[0] - p[0]) / float64(n), (q[1] - p[1]) / float64(n)}
		for k := 0; k < n; k++ {
			s := float64(k) + 0.5
			sum += g.Norm(Point{p[0] + s*v[0], p[1] + s*v[1]}, v)
		}
	}
	return sum
}

// Revolution returns the metric (a + b cos v)^2 du^2 + b^2 dv^2 of the torus of
// revolution with the radii a > b.
func Revolution(a, b float64) Metric {
	return func(p Point) (E, F, G float64) {
		c := a + b*math.Cos(p[1])
		return c * c, 0, b * b
	}
}

// Curve samples the curve c on [a, b] at n + 1 points.
func Curve(c func(t float64) Point, a, b float64, n int) []Point {
	pts := make([]Point, n+1)
	for k := range pts {
		pts[k] = c(a + (b-a)*float64(k)/float64(n))
	}
	return pts
}

// Steps returns the steps (a, b) with |a|, |b| <= m and gcd(a, b) = 1.
func Steps(m int) [][2]int {
	var s [][2]int
	for a := -m; a <= m; a++ {
		for b := -m; b <= m; b++ {
			if gcd(a, b) == 1 {
				s = append(s, [2]int{a, b})
			}
		}
	}
	return s
}

func gcd(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	if a < 0 {
		return -a
	}
	return a
}

// Grid is a grid of (NX + 1)(NY + 1) points with the corner (X, Y) and the
// mesh width H. Two points are joined if their difference is a coprime step of
// size at most M.
type Grid struct {
	X, Y, H   float64
	NX, NY, M int
}

// At returns the point with the indices i and j.
func (gr Grid) At(i, j int) Point {
	return Point{gr.X + float64(i)*gr.H, gr.Y + float64(j)*gr.H}
}

type item struct {
	d float64
	k int
}
type queue []item

func (q queue) Len() int           { return len(q) }
func (q queue) Less(i, j int) bool { return q[i].d < q[j].d }
func (q queue) Swap(i, j int)      { q[i], q[j] = q[j], q[i] }
func (q *queue) Push(x any)        { *q = append(*q, x.(item)) }
func (q *queue) Pop() any {
	old := *q
	x := old[len(old)-1]
	*q = old[:len(old)-1]
	return x
}

// Distance returns the length of a shortest path in the grid from the point
// with the indices p to the point with the indices q, and the path.
// The weight of an edge is its length by the midpoint rule with one part.
func (gr Grid) Distance(g Metric, p, q [2]int) (float64, []Point) {
	return gr.Shortest(func(x, y Point) float64 {
		mid := Point{(x[0] + y[0]) / 2, (x[1] + y[1]) / 2}
		return g.Norm(mid, Point{y[0] - x[0], y[1] - x[1]})
	}, p, q)
}

// Shortest is Distance with a given weight of the edge from x to y.
func (gr Grid) Shortest(weight func(x, y Point) float64, p, q [2]int) (float64, []Point) {
	w := gr.NX + 1
	dist := make([]float64, w*(gr.NY+1))
	from := make([]int, len(dist))
	for k := range dist {
		dist[k], from[k] = math.Inf(1), -1
	}
	start, goal := p[1]*w+p[0], q[1]*w+q[0]
	dist[start] = 0
	pq := &queue{{0, start}}
	steps := Steps(gr.M)
	for pq.Len() > 0 {
		top := heap.Pop(pq).(item)
		if top.k == goal {
			break
		}
		if top.d > dist[top.k] {
			continue
		}
		i, j := top.k%w, top.k/w
		for _, s := range steps {
			a, b := i+s[0], j+s[1]
			if a < 0 || a > gr.NX || b < 0 || b > gr.NY {
				continue
			}
			d := top.d + weight(gr.At(i, j), gr.At(a, b))
			if k := b*w + a; d < dist[k] {
				dist[k], from[k] = d, top.k
				heap.Push(pq, item{d, k})
			}
		}
	}
	var path []Point
	for k := goal; k >= 0; k = from[k] {
		path = append([]Point{gr.At(k%w, k/w)}, path...)
	}
	return dist[goal], path
}

// Reduce returns a reduced basis of the lattice with the basis a, b: a is a
// shortest nonzero vector, b is a shortest vector outside the line of a, and
// 0 <= 2<a, b> <= |a|^2 <= |b|^2.
func Reduce(a, b Point) (Point, Point) {
	for {
		if dot(b, b) < dot(a, a) {
			a, b = b, a
		}
		m := math.Round(dot(a, b) / dot(a, a))
		c := Point{b[0] - m*a[0], b[1] - m*a[1]}
		if dot(c, c) >= dot(b, b) {
			break
		}
		b = c
	}
	if dot(a, b) < 0 {
		b = Point{-b[0], -b[1]}
	}
	return a, b
}

func dot(a, b Point) float64 { return a[0]*b[0] + a[1]*b[1] }

// FubiniStudy returns the matrix of the Fubini-Study metric of CP^n in the
// chart w -> [1, w] at w, in the coordinates (Re w1, Im w1, Re w2, ...). The
// horizontal part of the vector (0, v) at z = (1, w)/r is what is left of
// (0, v)/r after the part along z over the complex numbers is taken away.
func FubiniStudy(w []complex128) [][]float64 {
	n := len(w)
	r2 := 1.0
	for _, c := range w {
		r2 += real(c)*real(c) + imag(c)*imag(c)
	}
	z := make([]complex128, n+1)
	z[0] = complex(1/math.Sqrt(r2), 0)
	for j, c := range w {
		z[j+1] = c / complex(math.Sqrt(r2), 0)
	}
	hor := make([][]complex128, 2*n)
	for a := range hor {
		v := make([]complex128, n+1)
		if a%2 == 0 {
			v[a/2+1] = complex(1/math.Sqrt(r2), 0)
		} else {
			v[a/2+1] = complex(0, 1/math.Sqrt(r2))
		}
		var s complex128
		for j := range v {
			s += conj(z[j]) * v[j]
		}
		for j := range v {
			v[j] -= s * z[j]
		}
		hor[a] = v
	}
	g := make([][]float64, 2*n)
	for a := range g {
		g[a] = make([]float64, 2*n)
		for b := range g[a] {
			for j := 0; j <= n; j++ {
				g[a][b] += real(conj(hor[a][j]) * hor[b][j])
			}
		}
	}
	return g
}

func conj(z complex128) complex128 { return complex(real(z), -imag(z)) }

// Det returns the determinant of the matrix m by elimination.
func Det(m [][]float64) float64 {
	n := len(m)
	a := make([][]float64, n)
	for i := range m {
		a[i] = append([]float64(nil), m[i]...)
	}
	d := 1.0
	for c := 0; c < n; c++ {
		p := c
		for r := c + 1; r < n; r++ {
			if math.Abs(a[r][c]) > math.Abs(a[p][c]) {
				p = r
			}
		}
		if a[p][c] == 0 {
			return 0
		}
		if p != c {
			a[p], a[c] = a[c], a[p]
			d = -d
		}
		d *= a[c][c]
		for r := c + 1; r < n; r++ {
			t := a[r][c] / a[c][c]
			for k := c; k < n; k++ {
				a[r][k] -= t * a[c][k]
			}
		}
	}
	return d
}

// SphereVolume returns the volume of the unit sphere S^k.
func SphereVolume(k int) float64 {
	h := float64(k+1) / 2
	return 2 * math.Pow(math.Pi, h) / math.Gamma(h)
}

// ProjectiveVolume estimates the volume of CP^n from the density
// sqrt(det g) of the chart w -> [1, w] at random points w = tan(t) e, with t
// uniform in (0, pi/2) and e uniform on the unit sphere of C^n.
func ProjectiveVolume(n, samples int, seed int64) float64 {
	rng := rand.New(rand.NewSource(seed))
	sum := 0.0
	for s := 0; s < samples; s++ {
		t := rng.Float64() * math.Pi / 2
		w := make([]complex128, n)
		r := 0.0
		for j := range w {
			w[j] = complex(rng.NormFloat64(), rng.NormFloat64())
			r += real(w[j])*real(w[j]) + imag(w[j])*imag(w[j])
		}
		for j := range w {
			w[j] *= complex(math.Tan(t)/math.Sqrt(r), 0)
		}
		jac := math.Pow(math.Tan(t), float64(2*n-1)) / (math.Cos(t) * math.Cos(t))
		sum += math.Sqrt(Det(FubiniStudy(w))) * jac
	}
	return sum / float64(samples) * math.Pi / 2 * SphereVolume(2*n-1)
}

// Hopf is the Hopf map (2 z1 conj(z2), |z1|^2 - |z2|^2) from the unit sphere
// S^3 onto the unit sphere S^2.
func Hopf(z1, z2 complex128) [3]float64 {
	w := 2 * z1 * conj(z2)
	return [3]float64{real(w), imag(w), real(z1)*real(z1) + imag(z1)*imag(z1) - real(z2)*real(z2) - imag(z2)*imag(z2)}
}
