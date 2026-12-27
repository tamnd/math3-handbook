// Package contact has the computations of Chapter 8 of G16: sideways moves of a skate, Reeb flows of ellipsoids, the
// numbers tb and rot of a front, and closed characteristics on a star-shaped surface close to a sphere.
package contact

import (
	"errors"
	"math"
	"math/cmplx"
)

// region skate

// Skate is the position (X, Y) of a skate and the angle Theta of its blade with the x-axis.
type Skate struct{ X, Y, Theta float64 }

// Arc moves the skate for the time t. It glides with the speed v along the blade and turns with the speed w != 0.
func (s Skate) Arc(v, w, t float64) Skate {
	a, b := s.Theta, s.Theta+w*t
	return Skate{s.X + v/w*(math.Sin(b)-math.Sin(a)), s.Y - v/w*(math.Cos(b)-math.Cos(a)), b}
}

// Sideways does four arcs of the radius 1 and the angle t.
func (s Skate) Sideways(t float64) Skate {
	return s.Arc(1, 1, t).Arc(1, -1, t).Arc(-1, -1, t).Arc(-1, 1, t)
}

// endregion

// ArcFor is the angle t for which the four arcs of radius 1 move the skate sideways by d, for 0 <= d <= 8.
func ArcFor(d float64) float64 { return math.Acos(1 - d/4) }

// Reeb is the Reeb flow for the time t on the ellipsoid with the areas a and b.
func Reeb(a, b float64, z [2]complex128, t float64) [2]complex128 {
	return [2]complex128{
		z[0] * cmplx.Rect(1, 2*math.Pi*t/a),
		z[1] * cmplx.Rect(1, 2*math.Pi*t/b),
	}
}

// region front

// Event is one step of a front that is read from left to right. The strands are numbered from the bottom, from 0.
// A left cusp makes the strands I and I+1, a right cusp ends them, and a crossing swaps them.
type Event struct {
	Kind byte // 'L', 'R' or 'X'
	I    int
}

// Invariants returns tb and rot of a front that is one closed curve. The first left cusp is run through downward.
func Invariants(front []Event) (tb, rot int, err error) {
	steps := walk(front)
	dir := map[[2]int]int{} // event and branch: +1 for a run to the right, -1 for a run to the left
	down, up := 0, 0
	for _, s := range steps {
		dir[[2]int{s.event, s.branch}] = s.dir
		if front[s.event].Kind != 'X' && s.leaves {
			if s.branch == 0 {
				down++
			} else {
				up++
			}
		}
	}
	writhe, cusps := 0, 0
	for k, e := range front {
		a, b := dir[[2]int{k, 0}], dir[[2]int{k, 1}]
		if a == 0 || b == 0 {
			return 0, 0, errors.New("the front has more than one component")
		}
		if e.Kind == 'X' {
			writhe += a * b
		} else {
			cusps++
		}
	}
	return writhe - cusps/2, (down - up) / 2, nil
}

// endregion

// step is one passage of an event. The branch is 0 for the lower strand and 1 for the upper strand; at a crossing it
// is the place on the left side. leaves says that the walk leaves a cusp along this branch.
type step struct {
	event, branch, dir int
	leaves             bool
}

// walk follows the front from the first left cusp, first along the lower strand, until it comes back.
func walk(front []Event) []step {
	var out []step
	k, pos, dir := 0, front[0].I, 1
	out = append(out, step{0, 0, 1, true})
	for n := 0; n < 4*len(front)+4; n++ {
		k += dir
		e := front[k]
		switch {
		case e.Kind == 'X' && (pos == e.I || pos == e.I+1):
			b := pos - e.I
			if dir < 0 {
				b = 1 - b // the place on the left side
			}
			out = append(out, step{k, b, dir, false})
			pos = 2*e.I + 1 - pos
		case e.Kind == 'X':
		case (e.Kind == 'R') == (dir > 0): // the event joins the strands I and I+1 in this direction
			if pos == e.I || pos == e.I+1 {
				b := pos - e.I
				out = append(out, step{k, b, dir, false})
				pos, dir = 2*e.I+1-pos, -dir
				out = append(out, step{k, 1 - b, dir, true})
				if k == 0 {
					return out[:len(out)-1]
				}
			} else if pos > e.I+1 {
				pos -= 2
			}
		default: // the event adds two strands in this direction
			if pos >= e.I {
				pos += 2
			}
		}
	}
	return out
}

// Zigzag puts one zigzag into strand i before event k. With down it has two down cusps on a strand that runs to the
// right, and two up cusps otherwise.
func Zigzag(front []Event, k, i int, down bool) []Event {
	out := append([]Event{}, front[:k]...)
	if down {
		out = append(out, Event{'L', i}, Event{'R', i + 1})
	} else {
		out = append(out, Event{'L', i + 1}, Event{'R', i})
	}
	return append(out, front[k:]...)
}

// Unknot, RightTrefoil and LeftTrefoil are fronts of three knots.
var (
	Unknot       = []Event{{'L', 0}, {'R', 0}}
	RightTrefoil = []Event{{'L', 0}, {'L', 2}, {'X', 1}, {'X', 1}, {'X', 1}, {'R', 2}, {'R', 0}}
	LeftTrefoil  = []Event{{'L', 0}, {'L', 2}, {'X', 1}, {'X', 1}, {'X', 0}, {'X', 0}, {'R', 1}, {'R', 0}}
)

// region closed

// Closed looks for a closed characteristic of {H = 1} in R^4 near z, with the period near T for the field of H.
// It runs Gauss-Newton steps for the equations flow_T(z) = z, H(z) = 1 and (z - z0).X(z0) = 0.
func Closed(h func(Vec) float64, x func(Vec) Vec, z Vec, T float64) (Vec, float64, float64) {
	z0 := z
	res := func(u [5]float64) (r [6]float64) {
		p := Vec{u[0], u[1], u[2], u[3]}
		e, x0 := Flow(x, p, u[4]), x(z0)
		for i := range p {
			r[i] = e[i] - p[i]
			r[5] += (p[i] - z0[i]) * x0[i]
		}
		r[4] = h(p) - 1
		return r
	}
	u := [5]float64{z[0], z[1], z[2], z[3], T}
	for k := 0; k < 12; k++ {
		u = gaussNewton(res, u)
	}
	worst := 0.0
	for _, r := range res(u) {
		worst = math.Max(worst, math.Abs(r))
	}
	return Vec{u[0], u[1], u[2], u[3]}, u[4], worst
}

// endregion

// Vec is a point (q1, p1, q2, p2).
type Vec [4]float64

// Flow follows the field x for the time T with 400 steps of the classical Runge-Kutta method.
func Flow(x func(Vec) Vec, z Vec, T float64) Vec {
	const n = 400
	d := T / n
	add := func(a, b Vec, c float64) Vec {
		for i := range a {
			a[i] += c * b[i]
		}
		return a
	}
	for k := 0; k < n; k++ {
		a := x(z)
		b := x(add(z, a, d/2))
		c := x(add(z, b, d/2))
		e := x(add(z, c, d))
		for i := range z {
			z[i] += d / 6 * (a[i] + 2*b[i] + 2*c[i] + e[i])
		}
	}
	return z
}

// gaussNewton does one step for six equations in five unknowns, with central differences.
func gaussNewton(f func([5]float64) [6]float64, u [5]float64) [5]float64 {
	const e = 1e-5
	var j [6][5]float64
	r := f(u)
	for c := 0; c < 5; c++ {
		a, b := u, u
		a[c] += e
		b[c] -= e
		fa, fb := f(a), f(b)
		for i := range fa {
			j[i][c] = (fa[i] - fb[i]) / (2 * e)
		}
	}
	var m [5][6]float64
	for a := 0; a < 5; a++ {
		for i := 0; i < 6; i++ {
			for b := 0; b < 5; b++ {
				m[a][b] += j[i][a] * j[i][b]
			}
			m[a][5] -= j[i][a] * r[i]
		}
	}
	for c := 0; c < 5; c++ {
		p := c
		for i := c + 1; i < 5; i++ {
			if math.Abs(m[i][c]) > math.Abs(m[p][c]) {
				p = i
			}
		}
		m[c], m[p] = m[p], m[c]
		for i := 0; i < 5; i++ {
			if i != c {
				q := m[i][c] / m[c][c]
				for k := c; k < 6; k++ {
					m[i][k] -= q * m[c][k]
				}
			}
		}
	}
	for c := range u {
		u[c] += m[c][5] / m[c][c]
	}
	return u
}

// Quartic is the function H = pi(|z1|^2 + |z2|^2) + eps pi^2 q1^2 q2^2 with its Hamiltonian field.
func Quartic(eps float64) (func(Vec) float64, func(Vec) Vec) {
	c := eps * math.Pi * math.Pi
	h := func(z Vec) float64 {
		return math.Pi*(z[0]*z[0]+z[1]*z[1]+z[2]*z[2]+z[3]*z[3]) + c*z[0]*z[0]*z[2]*z[2]
	}
	x := func(z Vec) Vec {
		return Vec{
			2 * math.Pi * z[1], -2*math.Pi*z[0] - 2*c*z[0]*z[2]*z[2],
			2 * math.Pi * z[3], -2*math.Pi*z[2] - 2*c*z[2]*z[0]*z[0],
		}
	}
	return h, x
}

// Area is the integral of the contact form (q dp - p dq)/2 over a closed characteristic, run through against the
// field x. This is the period of the Reeb field.
func Area(x func(Vec) Vec, z Vec, T float64) float64 {
	const n = 400
	s := 0.0
	for k := 0; k < n; k++ {
		v := x(z)
		s -= (z[0]*v[1] - z[1]*v[0] + z[2]*v[3] - z[3]*v[2]) / 2 * T / n
		z = Flow(x, z, T/n)
	}
	return s
}
