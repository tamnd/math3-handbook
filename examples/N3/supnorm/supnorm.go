// Package supnorm computes certified bounds on the sup norm of a Lipschitz
// function on an interval, as in N3 Chapter 7 (alg:nsp-certified-sup). The
// values on a grid give a lower bound. The Lipschitz constant bounds the
// function between two grid points, and so gives an upper bound.
package supnorm

import "math"

// Bound is a certified pair Lower <= sup|f| <= Upper. Arg is a point of the
// grid where |f| takes the value Lower, and Evals counts the calls of f.
type Bound struct {
	Lower, Upper, Arg float64
	Evals             int
}

// Grid bounds the sup norm of f on [a, b], where lip is a Lipschitz constant
// of f, from the values of f at the n + 1 points a + ih, h = (b - a)/n. On a
// cell [x, x + h] with |f(x)| = u and |f(x + h)| = v, each point t has
// |f(t)| <= u + lip(t - x) and |f(t)| <= v + lip(x + h - t), and the smaller
// of the two is at most (u + v + lip h)/2.
func Grid(f func(float64) float64, a, b, lip float64, n int) Bound {
	h := (b - a) / float64(n)
	prev := math.Abs(f(a))
	r := Bound{Lower: prev, Upper: prev, Arg: a, Evals: 1}
	// region grid
	for i := 1; i <= n; i++ {
		x := a + float64(i)*h
		if i == n {
			x = b
		}
		v := math.Abs(f(x))
		r.Evals++
		if v > r.Lower {
			r.Lower, r.Arg = v, x
		}
		if c := (prev + v + lip*h) / 2; c > r.Upper {
			r.Upper = c
		}
		prev = v
	}
	// endregion
	return r
}

// cell is a piece [l, r] of the interval with the values u = |f(l)| and
// v = |f(r)|.
type cell struct{ l, r, u, v float64 }

// Adaptive bounds the sup norm of f on [a, b] with Upper - Lower <= tol. It
// splits a cell in two only while the bound (u + v + lip(r - l))/2 of the
// cell exceeds the best value found so far by more than tol. A cell is
// dropped once its bound is at most Lower + tol, and Lower only grows, so
// each dropped cell keeps below the final Lower + tol.
func Adaptive(f func(float64) float64, a, b, lip, tol float64) Bound {
	fa, fb := math.Abs(f(a)), math.Abs(f(b))
	r := Bound{Lower: fa, Arg: a, Evals: 2}
	if fb > fa {
		r.Lower, r.Arg = fb, b
	}
	r.Upper = r.Lower
	stack := []cell{{a, b, fa, fb}}
	for len(stack) > 0 {
		c := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		up := (c.u + c.v + lip*(c.r-c.l)) / 2
		if up <= r.Lower+tol {
			if up > r.Upper {
				r.Upper = up
			}
			continue
		}
		m := (c.l + c.r) / 2
		fm := math.Abs(f(m))
		r.Evals++
		if fm > r.Lower {
			r.Lower, r.Arg = fm, m
		}
		stack = append(stack, cell{c.l, m, c.u, fm}, cell{m, c.r, fm, c.v})
	}
	if r.Upper < r.Lower {
		r.Upper = r.Lower
	}
	return r
}
