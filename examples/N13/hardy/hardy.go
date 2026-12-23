// Package hardy computes the norm in L^1 of the Hilbert transform of a step
// function, and cuts a table with the mean 0 into dyadic atoms.
package hardy

import "math"

// xlog returns t log |t|, with the value 0 at t = 0.
func xlog(t float64) float64 {
	if t == 0 {
		return 0
	}
	return t * math.Log(math.Abs(t))
}

// Step is the function with the value V[i] on (X[i], X[i+1]) and 0 outside.
type Step struct {
	X []float64 // increasing break points
	V []float64 // len(V) = len(X) - 1
}

// jump returns the jump of f at X[j].
func (f Step) jump(j int) float64 {
	s := 0.0
	if j < len(f.V) {
		s += f.V[j]
	}
	if j > 0 {
		s -= f.V[j-1]
	}
	return s
}

// Hilbert returns Hf(x) at a point x that is not a break point.
func (f Step) Hilbert(x float64) float64 {
	sum := 0.0
	for j, xj := range f.X {
		sum += f.jump(j) * math.Log(math.Abs(x-xj))
	}
	return sum / math.Pi
}

// Primitive returns the primitive F of Hf. If f has the integral 0, F tends
// to 0 at both ends of the line.
func (f Step) Primitive(x float64) float64 {
	sum := 0.0
	for j, xj := range f.X {
		sum += f.jump(j) * xlog(x-xj)
	}
	return sum / math.Pi
}

// grid returns the points at which we look at the sign of Hf: cells points
// inside each interval, and cells points on each side at growing distances.
func (f Step) grid(cells int) []float64 {
	var pts []float64
	first, last := f.X[0], f.X[len(f.X)-1]
	for i := cells; i >= 1; i-- {
		u := (float64(i) - 0.5) / float64(cells)
		pts = append(pts, first-(last-first)*u/(1-u))
	}
	for j := 0; j+1 < len(f.X); j++ {
		for i := 0; i < cells; i++ {
			u := (float64(i) + 0.5) / float64(cells)
			pts = append(pts, f.X[j]+u*(f.X[j+1]-f.X[j]))
		}
	}
	for i := 1; i <= cells; i++ {
		u := (float64(i) - 0.5) / float64(cells)
		pts = append(pts, last+(last-first)*u/(1-u))
	}
	return pts
}

// Zeros returns the points where Hf changes its sign, as far as the grid
// with the given number of points in each interval sees them.
func (f Step) Zeros(cells int) []float64 {
	var zeros []float64
	pts := f.grid(cells)
	for i := 0; i+1 < len(pts); i++ {
		a, b := pts[i], pts[i+1]
		positive := f.Hilbert(a) > 0
		if positive == (f.Hilbert(b) > 0) {
			continue
		}
		for step := 0; step < 100; step++ {
			mid := a + (b-a)/2
			if mid <= a || mid >= b {
				break
			}
			if (f.Hilbert(mid) > 0) == positive {
				a = mid
			} else {
				b = mid
			}
		}
		zeros = append(zeros, a)
	}
	return zeros
}

// HilbertL1 returns the norm of Hf in L^1 for a step function f with the
// integral 0. The two tails are part of the formula.
func (f Step) HilbertL1(cells int) float64 {
	// region hilbert-l1
	sum, before := 0.0, 0.0
	for _, z := range f.Zeros(cells) {
		value := f.Primitive(z)
		sum += math.Abs(value - before)
		before = value
	}
	return sum + math.Abs(before)
	// endregion
}

// Blocks returns the step function 1 on (0, 1) and -1 on (n, n+1), n >= 1.
func Blocks(n float64) Step {
	if n == 1 {
		return Step{X: []float64{0, 1, 2}, V: []float64{1, -1}}
	}
	return Step{X: []float64{0, 1, n, n + 1}, V: []float64{1, 0, -1}}
}

// Tails returns the part of the norm of Hf for f = Blocks(n) that comes from
// |x| > 2n. There Hf does not change its sign.
func Tails(n float64) float64 {
	f := Blocks(n)
	return math.Abs(f.Primitive(-2*n)) + math.Abs(f.Primitive(2*n))
}
