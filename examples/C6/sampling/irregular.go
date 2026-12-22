package sampling

import (
	"math"
	"math/cmplx"
)

// Trig is a trigonometric polynomial with period 1. The entry c[k+K] belongs
// to the frequency k, for |k| <= K.
type Trig []complex128

// At returns the value of the polynomial at the time t.
func (c Trig) At(t float64) complex128 {
	K := len(c) / 2
	var s complex128
	for i, a := range c {
		s += a * cmplx.Exp(complex(0, 2*math.Pi*float64(i-K)*t))
	}
	return s
}

// Dist returns the L^2 norm of c - d over one period.
func (c Trig) Dist(d Trig) float64 {
	s := 0.0
	for i := range c {
		a := cmplx.Abs(c[i] - d[i])
		s += a * a
	}
	return math.Sqrt(s)
}

// StepTransform returns the coefficients, |k| <= K, of the step function that
// is y[j] from the midpoint before t[j] to the midpoint after t[j]. The times
// are increasing in [0, 1) and repeat with period 1.
func StepTransform(t []float64, y []complex128, K int) Trig {
	N := len(t)
	c := make(Trig, 2*K+1)
	for j := range t {
		left := (t[(j+N-1)%N] + t[j]) / 2
		if j == 0 {
			left -= 0.5
		}
		right := (t[j] + t[(j+1)%N]) / 2
		if j == N-1 {
			right += 0.5
		}
		for i := range c {
			w := 2 * math.Pi * float64(i-K)
			if w == 0 {
				c[i] += y[j] * complex(right-left, 0)
				continue
			}
			d := cmplx.Exp(complex(0, -w*left)) - cmplx.Exp(complex(0, -w*right))
			c[i] += y[j] * d / complex(0, w)
		}
	}
	return c
}

// Irregular returns the guesses 0, 1, ..., steps for the polynomial of degree
// K with the values y[j] at the times t[j].
func Irregular(t []float64, y []complex128, K, steps int) []Trig {
	// region irregular
	guess := make(Trig, 2*K+1)
	all := []Trig{guess}
	rest := make([]complex128, len(t))
	for range steps {
		for j := range t {
			rest[j] = y[j] - guess.At(t[j])
		}
		next := StepTransform(t, rest, K)
		for i := range next {
			next[i] += guess[i]
		}
		guess = next
		all = append(all, guess)
	}
	return all
	// endregion
}
