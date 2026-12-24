// Package morse finds the critical points of a trigonometric polynomial on
// the torus, and builds a discrete gradient on a surface made of squares.
package morse

import (
	"errors"
	"math"
)

// Term is the function Amp*cos(J*x + K*y + Phase).
type Term struct {
	J, K       int
	Amp, Phase float64
}

// TrigPoly is a sum of terms, a function on the torus (R/2πZ)².
type TrigPoly []Term

// Critical is a critical point with its value and index.
type Critical struct {
	X, Y, Value float64
	Index       int
}

// Value returns f(x, y).
func (f TrigPoly) Value(x, y float64) float64 {
	s := 0.0
	for _, t := range f {
		s += t.Amp * math.Cos(float64(t.J)*x+float64(t.K)*y+t.Phase)
	}
	return s
}

// jet returns the gradient (g1, g2) and the Hessian matrix (a, b; b, c).
func (f TrigPoly) jet(x, y float64) (g1, g2, a, b, c float64) {
	for _, t := range f {
		j, k := float64(t.J), float64(t.K)
		sin, cos := math.Sincos(j*x + k*y + t.Phase)
		g1 -= t.Amp * j * sin
		g2 -= t.Amp * k * sin
		a -= t.Amp * j * j * cos
		b -= t.Amp * j * k * cos
		c -= t.Amp * k * k * cos
	}
	return
}

// bounds returns a bound for the norm of the Hessian and a Lipschitz
// constant of the Hessian.
func (f TrigPoly) bounds() (b2, l3 float64) {
	for _, t := range f {
		n := math.Hypot(float64(t.J), float64(t.K))
		b2 += math.Abs(t.Amp) * n * n
		l3 += math.Abs(t.Amp) * n * n * n
	}
	return
}

// smin returns the smaller absolute value of the eigenvalues of (a, b; b, c).
func smin(a, b, c float64) float64 {
	return math.Abs(math.Abs(a+c)/2 - math.Hypot((a-c)/2, b))
}

// index returns the number of negative eigenvalues of (a, b; b, c).
func index(a, b, c float64) int {
	switch {
	case a*c-b*b < 0:
		return 1
	case a+c < 0:
		return 2
	}
	return 0
}

// ErrDegenerate reports that the subdivision did not end.
var ErrDegenerate = errors.New("morse: a critical point is degenerate or nearly so")

// region critical

// CriticalPoints returns all critical points of f on the torus. It fails if
// a square of the given depth passes neither test.
func (f TrigPoly) CriticalPoints(depth int) ([]Critical, error) {
	b2, l3 := f.bounds()
	var list []Critical
	var search func(x, y, h float64, depth int) error
	search = func(x, y, h float64, depth int) error {
		r := h * math.Sqrt2
		g1, g2, a, b, c := f.jet(x, y)
		if math.Hypot(g1, g2) > b2*r {
			return nil // no critical point in the square
		}
		if smin(a, b, c) > 6*l3*r {
			det := a*c - b*b
			step := func(u, v float64) (float64, float64) {
				g1, g2, _, _, _ := f.jet(u, v)
				return u - (c*g1-b*g2)/det, v - (a*g2-b*g1)/det
			}
			u, v := step(x, y)
			if math.Hypot(u-x, v-y) > 1.5*r {
				return nil
			}
			for i := 0; i < 50; i++ {
				u, v = step(u, v)
			}
			list = add(list, Critical{u, v, f.Value(u, v), index(a, b, c)})
			return nil
		}
		if depth == 0 {
			return ErrDegenerate
		}
		for _, s := range [4][2]float64{{-1, -1}, {-1, 1}, {1, -1}, {1, 1}} {
			if err := search(x+s[0]*h/2, y+s[1]*h/2, h/2, depth-1); err != nil {
				return err
			}
		}
		return nil
	}
	err := search(math.Pi, math.Pi, math.Pi, depth)
	return list, err
}

// endregion

// add appends p unless the list has this point of the torus already.
func add(list []Critical, p Critical) []Critical {
	const eps = 1e-7
	for _, q := range list {
		dx := math.Remainder(p.X-q.X, 2*math.Pi)
		dy := math.Remainder(p.Y-q.Y, 2*math.Pi)
		if math.Hypot(dx, dy) < eps {
			return list
		}
	}
	return append(list, p)
}

// Count returns the numbers of critical points of index 0, 1 and 2.
func Count(list []Critical) (c [3]int) {
	for _, p := range list {
		c[p.Index]++
	}
	return
}
