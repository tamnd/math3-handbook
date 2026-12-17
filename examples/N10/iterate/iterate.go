// Package iterate computes orbits of maps (N10 Chapter 1). Orbit lists the
// first points of an orbit, Cobweb gives the corners of a cobweb diagram
// (alg:orb-cobweb), Floyd finds the preperiod and the period of an orbit
// that is eventually periodic (alg:orb-orbit), and PL counts the solutions
// of f^n(x) = x of a continuous piecewise linear map from its laps, in
// exact rational arithmetic (alg:orb-periodic-count). Later chapters of N10
// import the package.
package iterate

import (
	"errors"
	"math/big"
	"sort"
)

// Orbit returns x0, f(x0), ..., f^n(x0).
func Orbit(f func(float64) float64, x0 float64, n int) []float64 {
	out := make([]float64, n+1)
	out[0] = x0
	for k := 1; k <= n; k++ {
		out[k] = f(out[k-1])
	}
	return out
}

// Cobweb returns the corners of the cobweb diagram of n steps from x0: the
// point (x0, 0), then (x_k, x_{k+1}) on the graph and (x_{k+1}, x_{k+1}) on
// the diagonal for k = 0, ..., n-1.
func Cobweb(f func(float64) float64, x0 float64, n int) [][2]float64 {
	// region cobweb
	pts := [][2]float64{{x0, 0}}
	x := x0
	for k := 0; k < n; k++ {
		y := f(x)
		pts = append(pts, [2]float64{x, y}, [2]float64{y, y})
		x = y
	}
	return pts
	// endregion cobweb
}

// ErrNoCycle reports that Floyd found no repetition within the allowed
// number of steps.
var ErrNoCycle = errors.New("iterate: no repetition found")

// Floyd returns the preperiod mu and the period lambda of the orbit of x0:
// the smallest mu with f^mu(x0) periodic, and the prime period of that
// point. It uses Floyd's tortoise and hare and stores no orbit, so it needs
// points that compare exactly, such as the rationals of Frac. At most
// maxSteps steps of the hare are taken.
func Floyd[T comparable](f func(T) T, x0 T, maxSteps int) (mu, lambda int, err error) {
	// region floyd
	slow, fast := f(x0), f(f(x0))
	for k := 1; slow != fast; k++ {
		if k > maxSteps {
			return 0, 0, ErrNoCycle
		}
		slow, fast = f(slow), f(f(fast))
	}
	// Now f^k(x0) = f^{2k}(x0), so lambda divides k. Restart one pointer
	// at x0 and move both by one step: they meet at f^mu(x0).
	slow = x0
	for slow != fast {
		slow, fast = f(slow), f(fast)
		mu++
	}
	lambda = 1
	for fast = f(slow); slow != fast; fast = f(fast) {
		lambda++
	}
	return mu, lambda, nil
	// endregion floyd
}

// Frac is the rational P/Q in [0, 1] with 0 <= P <= Q, Q > 0 and the
// fraction in lowest terms, so that equal numbers are equal values.
type Frac struct{ P, Q int64 }

func gcd(a, b int64) int64 {
	for b != 0 {
		a, b = b, a%b
	}
	return a
}

// NewFrac returns p/q in lowest terms.
func NewFrac(p, q int64) Frac {
	g := gcd(p, q)
	return Frac{p / g, q / g}
}

// Doubling is the doubling map x -> 2x mod 1 on the rationals of [0, 1).
func Doubling(x Frac) Frac { return NewFrac(2*x.P%x.Q, x.Q) }

// Tent is the tent map x -> 1 - |2x - 1| on the rationals of [0, 1].
func Tent(x Frac) Frac {
	if 2*x.P <= x.Q {
		return NewFrac(2*x.P, x.Q)
	}
	return NewFrac(2*(x.Q-x.P), x.Q)
}

// PL is a continuous piecewise linear map of an interval: the graph is the
// polygon through the points (X[i], Y[i]), with X increasing. The intervals
// [X[i], X[i+1]] on which it is linear are its laps when consecutive slopes
// differ.
type PL struct{ X, Y []*big.Rat }

// NewPL builds a PL map from integer numerators over a common denominator d.
func NewPL(d int64, xs, ys []int64) PL {
	m := PL{}
	for i := range xs {
		m.X = append(m.X, big.NewRat(xs[i], d))
		m.Y = append(m.Y, big.NewRat(ys[i], d))
	}
	return m
}

// Eval returns m(x) for x in the domain of m.
func (m PL) Eval(x *big.Rat) *big.Rat {
	i := sort.Search(len(m.X)-1, func(i int) bool { return m.X[i+1].Cmp(x) >= 0 })
	if i == len(m.X)-1 {
		i--
	}
	// y = Y[i] + (x - X[i]) (Y[i+1] - Y[i]) / (X[i+1] - X[i])
	t := new(big.Rat).Sub(x, m.X[i])
	t.Mul(t, new(big.Rat).Sub(m.Y[i+1], m.Y[i]))
	t.Quo(t, new(big.Rat).Sub(m.X[i+1], m.X[i]))
	return t.Add(t, m.Y[i])
}

// Then returns the composite g after m, the map x -> g(m(x)). The values of
// m must lie in the domain of g. The corners of the composite are the
// corners of m and the points where m crosses a corner of g.
func (m PL) Then(g PL) PL {
	var xs []*big.Rat
	for i := 0; i+1 < len(m.X); i++ {
		xs = append(xs, m.X[i])
		y0, y1 := m.Y[i], m.Y[i+1]
		var cut []*big.Rat
		for _, b := range g.X {
			if (y0.Cmp(b) < 0 && b.Cmp(y1) < 0) || (y1.Cmp(b) < 0 && b.Cmp(y0) < 0) {
				// x = X[i] + (b - y0) (X[i+1] - X[i]) / (y1 - y0)
				t := new(big.Rat).Sub(b, y0)
				t.Mul(t, new(big.Rat).Sub(m.X[i+1], m.X[i]))
				t.Quo(t, new(big.Rat).Sub(y1, y0))
				cut = append(cut, t.Add(t, m.X[i]))
			}
		}
		sort.Slice(cut, func(a, b int) bool { return cut[a].Cmp(cut[b]) < 0 })
		xs = append(xs, cut...)
	}
	xs = append(xs, m.X[len(m.X)-1])
	out := PL{X: xs}
	for _, x := range xs {
		out.Y = append(out.Y, g.Eval(m.Eval(x)))
	}
	return out
}

// Iterate returns m^n for n >= 1; the values of m must lie in its domain.
func (m PL) Iterate(n int) PL {
	r := m
	for k := 1; k < n; k++ {
		r = r.Then(m)
	}
	return r
}

// Laps returns the number of maximal intervals on which m is linear.
func (m PL) Laps() int {
	laps := 1
	for i := 1; i+1 < len(m.X); i++ {
		s0 := new(big.Rat).Quo(new(big.Rat).Sub(m.Y[i], m.Y[i-1]), new(big.Rat).Sub(m.X[i], m.X[i-1]))
		s1 := new(big.Rat).Quo(new(big.Rat).Sub(m.Y[i+1], m.Y[i]), new(big.Rat).Sub(m.X[i+1], m.X[i]))
		if s0.Cmp(s1) != 0 {
			laps++
		}
	}
	return laps
}

// ErrInfinite reports that a whole lap lies on the diagonal.
var ErrInfinite = errors.New("iterate: a lap lies on the diagonal")

// FixedPoints returns the solutions of m(x) = x, in increasing order. On a
// lap the difference m(x) - x is linear, so it vanishes at a corner, at one
// point between two corners where it changes sign, or on the whole lap.
func (m PL) FixedPoints() ([]*big.Rat, error) {
	// region fixed
	n := len(m.X)
	d := make([]*big.Rat, n)
	for i := range m.X {
		d[i] = new(big.Rat).Sub(m.Y[i], m.X[i])
	}
	var out []*big.Rat
	for i := 0; i < n; i++ {
		if d[i].Sign() == 0 {
			if i+1 < n && d[i+1].Sign() == 0 {
				return nil, ErrInfinite
			}
			out = append(out, m.X[i])
		}
		if i+1 < n && d[i].Sign()*d[i+1].Sign() < 0 {
			// x = X[i] + d_i (X[i+1] - X[i]) / (d_i - d_{i+1})
			t := new(big.Rat).Sub(m.X[i+1], m.X[i])
			t.Mul(t, d[i])
			t.Quo(t, new(big.Rat).Sub(d[i], d[i+1]))
			out = append(out, t.Add(t, m.X[i]))
		}
	}
	return out, nil
	// endregion fixed
}

// CountPeriodic returns the number of solutions of m^n(x) = x for
// n = 1, ..., nmax (alg:orb-periodic-count).
func (m PL) CountPeriodic(nmax int) ([]int, error) {
	var out []int
	r := m
	for n := 1; n <= nmax; n++ {
		if n > 1 {
			r = r.Then(m)
		}
		fp, err := r.FixedPoints()
		if err != nil {
			return nil, err
		}
		out = append(out, len(fp))
	}
	return out, nil
}

// PrimeCounts turns the numbers c[n-1] of solutions of f^n(x) = x into the
// numbers of points of prime period n, by subtracting the points whose prime
// period is a proper divisor of n.
func PrimeCounts(c []int) []int {
	p := make([]int, len(c))
	for n := 1; n <= len(c); n++ {
		p[n-1] = c[n-1]
		for d := 1; d < n; d++ {
			if n%d == 0 {
				p[n-1] -= p[d-1]
			}
		}
	}
	return p
}
