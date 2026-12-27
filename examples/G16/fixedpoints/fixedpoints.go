// Package fixedpoints computes with small symplectic maps of the torus T^2
// that are given by a function V(x', y), with the discrete action of a
// product of such maps, and with the critical points of this action. These
// are the fixed points of the product that a closed path in the plane joins
// to themselves.
package fixedpoints

import (
	"math"
	"sort"
)

// region step

// A Jet holds the value and the derivatives of a function V(x', y).
type Jet struct{ V, X, Y, XX, XY, YY float64 }

// A Step is a small map (x, y) -> (x', y') of the plane, given by V with
// x' - x = V_y(x', y) and y' - y = -V_x(x', y).
type Step func(x, y float64) Jet

// Map applies the step. It solves the first equation by iteration.
func (s Step) Map(x, y float64) (float64, float64) {
	x1 := x
	for i := 0; i < 200; i++ {
		next := x + s(x1, y).Y
		if math.Abs(next-x1) < 1e-16 {
			break
		}
		x1 = next
	}
	return x1, y - s(x1, y).X
}

// endregion

// Shears returns the step x' = x + a sin 2 pi(y + p), then
// y' = y - b sin 2 pi(x' + q).
func Shears(a, p, b, q float64) Step {
	const c = 2 * math.Pi
	return func(x, y float64) Jet {
		sx, cx := math.Sincos(c * (x + q))
		sy, cy := math.Sincos(c * (y + p))
		return Jet{V: -(a*cy + b*cx) / c, X: b * sx, Y: a * sy,
			XX: b * c * cx, YY: a * c * cy}
	}
}

// Path applies the steps one after the other to (x, y). It returns the
// N + 1 points of the path.
func Path(steps []Step, x, y float64) (xs, ys []float64) {
	xs, ys = append(xs, x), append(ys, y)
	for _, s := range steps {
		x, y = s.Map(x, y)
		xs, ys = append(xs, x), append(ys, y)
	}
	return
}

// region action

// Action returns the discrete action of the closed broken path with the
// corners (x[j], y[j]), j = 0, ..., N-1.
func Action(steps []Step, x, y []float64) float64 {
	a := 0.0
	for j, s := range steps {
		k := (j + 1) % len(steps)
		a += y[j]*(x[k]-x[j]) - s(x[k], y[j]).V
	}
	return a
}

// endregion

// Derivatives returns the gradient and the Hessian of the action in the
// order x[0], ..., x[N-1], y[0], ..., y[N-1].
func Derivatives(steps []Step, x, y []float64) ([]float64, [][]float64) {
	n := len(steps)
	g, h := make([]float64, 2*n), make([][]float64, 2*n)
	for i := range h {
		h[i] = make([]float64, 2*n)
	}
	for j, s := range steps {
		k := (j + 1) % n
		v := s(x[k], y[j])
		g[n+j] += x[k] - x[j] - v.Y
		g[k] += y[j] - v.X
		g[j] -= y[j]
		h[k][k] -= v.XX
		h[n+j][n+j] -= v.YY
		h[k][n+j] += 1 - v.XY
		h[n+j][k] += 1 - v.XY
		h[j][n+j]--
		h[n+j][j]--
	}
	return g, h
}

// Solve solves m u = b by elimination with pivots. It reports false if a
// pivot is too small.
func Solve(m [][]float64, b []float64) ([]float64, bool) {
	n := len(b)
	a := make([][]float64, n)
	for i := range a {
		a[i] = append(append([]float64{}, m[i]...), b[i])
	}
	for c := 0; c < n; c++ {
		p := c
		for r := c; r < n; r++ {
			if math.Abs(a[r][c]) > math.Abs(a[p][c]) {
				p = r
			}
		}
		if math.Abs(a[p][c]) < 1e-12 {
			return nil, false
		}
		a[c], a[p] = a[p], a[c]
		for r := c + 1; r < n; r++ {
			f := a[r][c] / a[c][c]
			for i := c; i <= n; i++ {
				a[r][i] -= f * a[c][i]
			}
		}
	}
	u := make([]float64, n)
	for r := n - 1; r >= 0; r-- {
		u[r] = a[r][n]
		for i := r + 1; i < n; i++ {
			u[r] -= a[r][i] * u[i]
		}
		u[r] /= a[r][r]
	}
	return u, true
}

// Eigenvalues returns the eigenvalues of a symmetric matrix in increasing
// order, by the rotations of Jacobi.
func Eigenvalues(m [][]float64) []float64 {
	n := len(m)
	a := make([][]float64, n)
	for i := range a {
		a[i] = append([]float64{}, m[i]...)
	}
	for sweep := 0; sweep < 60; sweep++ {
		off := 0.0
		for p := 0; p < n; p++ {
			for q := p + 1; q < n; q++ {
				off += a[p][q] * a[p][q]
				if a[p][q] == 0 {
					continue
				}
				t := 0.5 * math.Atan2(2*a[p][q], a[q][q]-a[p][p])
				s, c := math.Sincos(t)
				for i := 0; i < n; i++ {
					u, v := a[i][p], a[i][q]
					a[i][p], a[i][q] = c*u-s*v, s*u+c*v
				}
				for i := 0; i < n; i++ {
					u, v := a[p][i], a[q][i]
					a[p][i], a[q][i] = c*u-s*v, s*u+c*v
				}
			}
		}
		if off < 1e-28 {
			break
		}
	}
	e := make([]float64, n)
	for i := range e {
		e[i] = a[i][i]
	}
	sort.Float64s(e)
	return e
}

// A Point is a critical point of the discrete action: the first corner of
// the path in the unit square, the value, the index, and the determinant
// of the derivative of the product minus the identity.
type Point struct {
	X, Y, Value float64
	Index       int
	Det         float64
}

// region newton

// Critical starts Newton's method at the paths of the m^2 points
// (i/m, j/m) and returns the critical points of the action that it finds.
func Critical(steps []Step, m int) []Point {
	n := len(steps)
	var found []Point
	for i := 0; i < m*m; i++ {
		x, y := Path(steps, float64(i/m)/float64(m), float64(i%m)/float64(m))
		x, y = x[:n], y[:n]
		for try := 0; try < 80; try++ {
			g, h := Derivatives(steps, x, y)
			d, ok := Solve(h, g)
			if !ok {
				break
			}
			t := math.Min(1, 0.2/(size(d)+1e-300))
			for j := range x {
				x[j] -= t * d[j]
				y[j] -= t * d[n+j]
			}
			if size(d) < 1e-13 {
				break
			}
		}
		if g, _ := Derivatives(steps, x, y); size(g) < 1e-11 {
			found = add(found, describe(steps, x, y))
		}
	}
	return found
}

// endregion

// size returns the largest absolute value of a coordinate.
func size(v []float64) float64 {
	s := 0.0
	for _, a := range v {
		s = math.Max(s, math.Abs(a))
	}
	return s
}

// add puts p at its place by the value, if no point near it is there.
func add(ps []Point, p Point) []Point {
	near := func(a, b float64) bool { return math.Abs(a-b-math.Round(a-b)) < 1e-6 }
	for _, q := range ps {
		if near(p.X, q.X) && near(p.Y, q.Y) {
			return ps
		}
	}
	ps = append(ps, p)
	sort.Slice(ps, func(i, j int) bool { return ps[i].Value < ps[j].Value })
	return ps
}

func describe(steps []Step, x, y []float64) Point {
	_, h := Derivatives(steps, x, y)
	p := Point{X: frac(x[0]), Y: frac(y[0]), Value: Action(steps, x, y)}
	for _, e := range Eigenvalues(h) {
		if e < 0 {
			p.Index++
		}
	}
	a, b, c, d := Differential(steps, x[0], y[0])
	p.Det = (a-1)*(d-1) - b*c
	return p
}

func frac(a float64) float64 {
	a -= math.Floor(a)
	if a > 1-1e-9 {
		return 0
	}
	return a
}

// Differential returns the matrix (a, b; c, d) of the derivative of the
// product of the steps at (x, y).
func Differential(steps []Step, x, y float64) (a, b, c, d float64) {
	a, d = 1, 1
	for _, s := range steps {
		x1, y1 := s.Map(x, y)
		v := s(x1, y)
		// dx' (1 - V_xy) = dx + V_yy dy, dy' = dy (1 - V_xy) - V_xx dx'.
		r := 1 / (1 - v.XY)
		e, f := r, r*v.YY
		g, h := -v.XX*e, 1-v.XY-v.XX*f
		a, b, c, d = e*a+f*c, e*b+f*d, g*a+h*c, g*b+h*d
		x, y = x1, y1
	}
	return
}

// region three

// Three returns f(x, y) = sin(pi x) sin(pi y) sin(pi(x + y)), a function on
// the torus with three critical points, and its derivatives.
func Three(x, y float64) Jet {
	const p = math.Pi
	c := p * p
	return Jet{
		V:  math.Sin(p*x) * math.Sin(p*y) * math.Sin(p*(x+y)),
		X:  p * math.Sin(p*y) * math.Sin(p*(2*x+y)),
		Y:  p * math.Sin(p*x) * math.Sin(p*(x+2*y)),
		XX: 2 * c * math.Sin(p*y) * math.Cos(p*(2*x+y)),
		YY: 2 * c * math.Sin(p*x) * math.Cos(p*(x+2*y)),
		XY: c * math.Sin(2*p*(x+y)),
	}
}

// endregion

// Scale multiplies a function by a number.
func Scale(e float64, f Step) Step {
	return func(x, y float64) Jet {
		j := f(x, y)
		return Jet{e * j.V, e * j.X, e * j.Y, e * j.XX, e * j.XY, e * j.YY}
	}
}

// FieldIndex counts the turns of the gradient of f along the circle of the
// radius r around (x, y).
func FieldIndex(f Step, x, y, r float64) int {
	const m = 2000
	total, last := 0.0, 0.0
	for i := 0; i <= m; i++ {
		s, c := math.Sincos(2 * math.Pi * float64(i) / m)
		j := f(x+r*c, y+r*s)
		a := math.Atan2(j.Y, j.X)
		if i > 0 {
			d := a - last
			total += d - 2*math.Pi*math.Round(d/(2*math.Pi))
		}
		last = a
	}
	return int(math.Round(total / (2 * math.Pi)))
}

// Flow follows the field X_H = (H_y, -H_x) for the time t with m steps of
// the method of Runge and Kutta. The third value is the integral of
// y dx - H dt along the orbit.
func Flow(h Step, x, y, t float64, m int) (float64, float64, float64) {
	d := t / float64(m)
	s := 0.0
	field := func(x, y float64) (float64, float64, float64) {
		j := h(x, y)
		return j.Y, -j.X, y*j.Y - j.V
	}
	for i := 0; i < m; i++ {
		a1, b1, c1 := field(x, y)
		a2, b2, c2 := field(x+d/2*a1, y+d/2*b1)
		a3, b3, c3 := field(x+d/2*a2, y+d/2*b2)
		a4, b4, c4 := field(x+d*a3, y+d*b3)
		x += d / 6 * (a1 + 2*a2 + 2*a3 + a4)
		y += d / 6 * (b1 + 2*b2 + 2*b3 + b4)
		s += d / 6 * (c1 + 2*c2 + 2*c3 + c4)
	}
	return x, y, s
}
