// Package integral computes integrals of simple functions in exact rational
// arithmetic, and compares a Lebesgue sum with a Riemann sum, as in N6
// Chapter 5 (alg:lint-simple and alg:lint-level-sum).
//
// A simple function on the line is given by a form: a list of terms c * 1_E,
// where each set E is a finite union of intervals [a, b) with rational ends.
// Lebesgue measure gives the interval [a, b) the length b - a.
package integral

import (
	"math"
	"math/big"
	"sort"
)

// Interval is the half-open interval [A, B) with rational ends, A <= B.
type Interval struct{ A, B *big.Rat }

// Term is c * 1_E, where E is the union of the intervals Set, which must not
// overlap.
type Term struct {
	C   *big.Rat
	Set []Interval
}

// Measure returns the Lebesgue measure of a union of intervals that do not
// overlap: the sum of their lengths.
func Measure(set []Interval) *big.Rat {
	m := new(big.Rat)
	for _, iv := range set {
		m.Add(m, new(big.Rat).Sub(iv.B, iv.A))
	}
	return m
}

// FormIntegral returns the sum of c * m(E) over the terms of a form.
func FormIntegral(form []Term) *big.Rat {
	// region form
	s := new(big.Rat)
	for _, t := range form {
		s.Add(s, new(big.Rat).Mul(t.C, Measure(t.Set)))
	}
	return s
	// endregion
}

// Level is one value of a simple function and the measure of the set where
// the function takes it.
type Level struct {
	Value, Measure *big.Rat
}

// contains reports whether the piece [a, b) lies in the union set.
func contains(set []Interval, a, b *big.Rat) bool {
	for _, iv := range set {
		if iv.A.Cmp(a) <= 0 && b.Cmp(iv.B) <= 0 {
			return true
		}
	}
	return false
}

// Refine cuts the line at all the ends of the intervals of the form, finds
// the value of the function on each piece of this common refinement, and
// collects the pieces with the same value. The result is the standard form,
// restricted to the union of the sets of the form, with the values in
// increasing order. The value 0 is left out, since it adds nothing to the
// integral.
func Refine(form []Term) []Level {
	// region refine
	var cuts []*big.Rat
	for _, t := range form {
		for _, iv := range t.Set {
			cuts = append(cuts, iv.A, iv.B)
		}
	}
	sort.Slice(cuts, func(i, j int) bool { return cuts[i].Cmp(cuts[j]) < 0 })
	byValue := map[string]*Level{}
	for i := 0; i+1 < len(cuts); i++ {
		a, b := cuts[i], cuts[i+1]
		if a.Cmp(b) == 0 {
			continue
		}
		v := new(big.Rat)
		for _, t := range form {
			if contains(t.Set, a, b) {
				v.Add(v, t.C)
			}
		}
		if v.Sign() == 0 {
			continue
		}
		l, ok := byValue[v.RatString()]
		if !ok {
			l = &Level{Value: v, Measure: new(big.Rat)}
			byValue[v.RatString()] = l
		}
		l.Measure.Add(l.Measure, new(big.Rat).Sub(b, a))
	}
	// endregion
	out := make([]Level, 0, len(byValue))
	for _, l := range byValue {
		out = append(out, *l)
	}
	sort.Slice(out, func(i, j int) bool { return out[i].Value.Cmp(out[j].Value) < 0 })
	return out
}

// LevelIntegral returns the sum of value * measure over the levels.
func LevelIntegral(levels []Level) *big.Rat {
	s := new(big.Rat)
	for _, l := range levels {
		s.Add(s, new(big.Rat).Mul(l.Value, l.Measure))
	}
	return s
}

// LebesgueSum cuts the range of f into slabs of height 2^-n, estimates the
// measure of the preimage of each slab from the M midpoints of equal cells of
// [0, 1], and returns the sum of the bottom of each slab times this measure.
func LebesgueSum(f func(float64) float64, n, m int) float64 {
	// region levels
	h := math.Ldexp(1, -n) // the height 2^-n of a slab
	count := map[int]int{} // slab k = [k h, (k + 1) h) -> number of cells
	for i := 0; i < m; i++ {
		x := (float64(i) + 0.5) / float64(m)
		count[int(math.Floor(f(x)/h))]++
	}
	sum := 0.0
	for k, c := range count {
		sum += float64(k) * h * float64(c) / float64(m)
	}
	return sum
	// endregion
}

// RiemannSum returns the midpoint Riemann sum of f with M equal cells of
// [0, 1].
func RiemannSum(f func(float64) float64, m int) float64 {
	sum := 0.0
	for i := 0; i < m; i++ {
		sum += f((float64(i) + 0.5) / float64(m))
	}
	return sum / float64(m)
}
