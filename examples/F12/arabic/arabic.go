// Package arabic holds the computations of F12, Chapter 6. It lists the six types of equation of
// al-Khwarizmi and the twenty-five types of Khayyam, applies the rules for the three compound types,
// finds the point where Khayyam's parabola and circle meet, tests the condition of Sharaf al-Din al-Tusi
// for a cube and a number equal to roots, and redoes two computations of al-Kashi: the polygon with
// 3*2^28 sides and the fixed point iteration for sin 1 degree. The polygon uses big floats, and the
// iteration runs once with exact rationals and once with float64 decimals.
package arabic

import (
	"math"
	"math/big"
	"strings"
)

// Term is a kind of term of an equation: a number, roots (x), squares (x^2) or cubes (x^3).
type Term int

// The four kinds of terms, in the order of their degree.
const (
	Number Term = iota
	Root
	Square
	Cube
)

var termNames = [...]string{"number", "roots", "squares", "cube"}

func (t Term) String() string { return termNames[t] }

// Type is an equation whose two sides are sums of terms with positive coefficients. Left holds the term
// of highest degree, so that each type has one form.
type Type struct {
	Left, Right []Term
}

// Terms returns the number of terms of the type.
func (t Type) Terms() int { return len(t.Left) + len(t.Right) }

// Degree returns the highest degree of a term of the type.
func (t Type) Degree() int { return int(t.Left[len(t.Left)-1]) }

func side(ts []Term) string {
	words := make([]string, len(ts))
	for i := range ts {
		words[i] = ts[len(ts)-1-i].String() // highest degree first
	}
	return strings.Join(words, " and ")
}

func (t Type) String() string { return side(t.Left) + " = " + side(t.Right) }

// Types lists the types whose terms have degree at most deg. A type is an unordered pair of disjoint,
// nonempty sets of terms. Each term goes to the left side, to the right side or nowhere; both sides must
// be nonempty, and the term of highest degree goes to the left, which counts each pair once. The list is
// sorted by the number of terms.
func Types(deg int) []Type {
	var out []Type
	n := deg + 1
	codes := 1
	for i := 0; i < n; i++ {
		codes *= 3
	}
	for k := 2; k <= n; k++ { // the number of terms
		for code := 0; code < codes; code++ {
			// region types
			var left, right []Term
			c := code
			for i := 0; i < n; i++ { // term i goes left (1), right (2) or nowhere (0)
				switch c % 3 {
				case 1:
					left = append(left, Term(i))
				case 2:
					right = append(right, Term(i))
				}
				c /= 3
			}
			if len(left) == 0 || len(right) == 0 || len(left)+len(right) != k {
				continue
			}
			if right[len(right)-1] > left[len(left)-1] {
				continue // the same pair with the sides exchanged
			}
			out = append(out, Type{left, right})
			// endregion
		}
	}
	return out
}

// Count returns (3^n - 2*2^n + 1)/2, the number of unordered pairs of disjoint nonempty subsets of a set
// with n elements.
func Count(n int) int {
	p3, p2 := 1, 1
	for i := 0; i < n; i++ {
		p3 *= 3
		p2 *= 2
	}
	return (p3 - 2*p2 + 1) / 2
}

// SquaresRoots returns the positive root of x^2 + bx = c for b, c > 0: halve the roots, square the half,
// add the number, take the root and subtract the half.
func SquaresRoots(b, c float64) float64 {
	h := b / 2
	return math.Sqrt(h*h+c) - h
}

// SquaresNumber returns the positive roots of x^2 + c = bx for b, c > 0 in increasing order: two roots
// when (b/2)^2 > c, one when (b/2)^2 = c, and none when (b/2)^2 < c.
func SquaresNumber(b, c float64) []float64 {
	// region rules
	h := b / 2   // halve the roots
	d := h*h - c // square the half and take away the number
	switch {
	case d < 0:
		return nil // the problem is impossible
	case d == 0:
		return []float64{h} // the root is the half
	}
	r := math.Sqrt(d)
	return []float64{h - r, h + r} // subtract the root, or add it
	// endregion
}

// RootsNumber returns the positive root of bx + c = x^2 for b, c > 0.
func RootsNumber(b, c float64) float64 {
	h := b / 2
	return math.Sqrt(h*h+c) + h
}

// Khayyam returns the point (x, y) with x > 0 where the parabola x^2 = py and the circle x^2 + y^2 = qx
// meet, for p, q > 0. Its abscissa is the positive root of x^3 + p^2 x = p^2 q, which the program finds
// by bisection on (0, q): the cubic is negative at 0 and equals q^3 > 0 at q.
func Khayyam(p, q float64) (x, y float64) {
	// region khayyam
	f := func(t float64) float64 { return t*t*t + p*p*t - p*p*q }
	lo, hi := 0.0, q // f(0) < 0 < f(q)
	for i := 0; i < 200 && hi-lo > 1e-16*q; i++ {
		mid := (lo + hi) / 2
		if f(mid) < 0 {
			lo = mid
		} else {
			hi = mid
		}
	}
	x = (lo + hi) / 2
	return x, x * x / p // D lies on the parabola x^2 = py
	// endregion
}

// TusiBound returns 2(b/3)^(3/2) for b > 0, the largest value of bx - x^3 for x > 0, which it takes at
// m = sqrt(b/3).
func TusiBound(b float64) (bound, m float64) {
	m = math.Sqrt(b / 3)
	return 2 * m * m * m, m
}

// TusiRoots returns the positive roots of x^3 + a = bx for a, b > 0 in increasing order: two when a is
// less than the bound, the double root m when a equals it (up to a relative error of 1e-12), and none
// when a is greater. The roots come from bisection on (0, m) and on (m, sqrt b).
func TusiRoots(a, b float64) []float64 {
	// region tusi
	bound, m := TusiBound(b) // bound = 2m^3 with m = sqrt(b/3)
	switch {
	case math.Abs(a-bound) <= 1e-12*bound:
		return []float64{m} // the double root
	case a > bound:
		return nil // no positive root
	}
	// endregion
	g := func(x float64) float64 { return b*x - x*x*x - a } // g(0) < 0 < g(m), g(sqrt b) < 0
	bisect := func(lo, hi float64, rising bool) float64 {
		for i := 0; i < 200; i++ {
			mid := (lo + hi) / 2
			if (g(mid) < 0) == rising {
				lo = mid
			} else {
				hi = mid
			}
		}
		return (lo + hi) / 2
	}
	return []float64{bisect(0, m, true), bisect(m, math.Sqrt(b), false)}
}

// Prec is the number of bits of the big floats in the computations of al-Kashi.
const Prec = 320

func newF() *big.Float { return new(big.Float).SetPrec(Prec) }

// arctanInv returns arctan(1/q) by its alternating series.
func arctanInv(q int64) *big.Float {
	sum := newF()
	x := newF().Quo(newF().SetInt64(1), newF().SetInt64(q)) // 1/q
	q2 := newF().SetInt64(q * q)
	eps := newF().SetMantExp(newF().SetInt64(1), -Prec)
	for k := int64(0); x.Cmp(eps) > 0; k++ {
		term := newF().Quo(x, newF().SetInt64(2*k+1))
		if k%2 == 0 {
			sum.Add(sum, term)
		} else {
			sum.Sub(sum, term)
		}
		x.Quo(x, q2)
	}
	return sum
}

// Pi returns pi by Machin's formula pi = 16 arctan(1/5) - 4 arctan(1/239).
func Pi() *big.Float {
	a := newF().Mul(newF().SetInt64(16), arctanInv(5))
	b := newF().Mul(newF().SetInt64(4), arctanInv(239))
	return a.Sub(a, b)
}

// Sin returns sin x for 0 <= x <= 1 by its Taylor series.
func Sin(x *big.Float) *big.Float {
	sum := newF()
	term := newF().Set(x)
	x2 := newF().Mul(x, x)
	eps := newF().SetMantExp(newF().SetInt64(1), -Prec)
	for k := int64(1); term.Cmp(eps) > 0; k += 2 {
		if (k/2)%2 == 0 {
			sum.Add(sum, term)
		} else {
			sum.Sub(sum, term)
		}
		term.Mul(term, x2)
		term.Quo(term, newF().SetInt64((k+1)*(k+2)))
	}
	return sum
}

// Degrees returns d degrees in radians.
func Degrees(d int64) *big.Float {
	r := newF().Mul(Pi(), newF().SetInt64(d))
	return r.Quo(r, newF().SetInt64(180))
}

// Polygon returns the number of sides n = 6*2^k and the perimeters of the regular n-gons inscribed in and
// circumscribed about a circle of radius 1. It starts from the hexagon with side s = 1 and c = sqrt 3,
// where c = 2cos(pi/n) is the chord of the rest of the half circle, and doubles k times by
// c' = sqrt(2 + c), s' = s/c'. This is al-Kashi's k_2n = sqrt(60(120 + k_n)) with k_n = 60c. The outer
// perimeter is 2/c times the inner one, as in his C/I = 120/k_n.
func Polygon(k int) (n int64, inner, outer *big.Float) {
	s := newF().SetInt64(1)
	c := newF().Sqrt(newF().SetInt64(3))
	n = 6
	two := newF().SetInt64(2)
	// region polygon
	for i := 0; i < k; i++ {
		c = newF().Sqrt(newF().Add(two, c)) // c' = sqrt(2 + c)
		s = newF().Quo(s, c)                // s' = s/c'
		n *= 2
	}
	inner = newF().Mul(newF().SetInt64(n), s)
	outer = newF().Quo(newF().Mul(two, inner), c) // C/I = 2/c
	// endregion
	return n, inner, outer
}

// InnerError returns pi - n sin(pi/n) and the bound pi^3/(6n^2) of the chapter for it.
func InnerError(n int64) (err, bound *big.Float) {
	pi := Pi()
	nf := newF().SetInt64(n)
	t := newF().Quo(pi, nf)
	err = newF().Sub(pi, newF().Mul(nf, Sin(t)))
	bound = newF().Mul(pi, pi)
	bound.Mul(bound, pi)
	bound.Quo(bound, newF().Mul(newF().SetInt64(6), newF().Mul(nf, nf)))
	return err, bound
}

// Sexagesimal returns the integer part of x >= 0 and its first places in base sixty, each place cut off
// (rounded down).
func Sexagesimal(x *big.Float, places int) []int64 {
	out := make([]int64, 0, places+1)
	r := newF().Set(x)
	sixty := newF().SetInt64(60)
	for i := 0; i <= places; i++ {
		d, _ := r.Int64() // the integer part, since r >= 0
		out = append(out, d)
		r.Sub(r, newF().SetInt64(d))
		r.Mul(r, sixty)
	}
	return out
}

// FromSexagesimal returns the exact value d[0] + d[1]/60 + d[2]/60^2 + ... as a rational number.
func FromSexagesimal(d []int64) *big.Rat {
	sum := new(big.Rat)
	den := big.NewInt(1)
	for _, v := range d {
		sum.Add(sum, new(big.Rat).SetFrac(big.NewInt(v), new(big.Int).Set(den)))
		den.Mul(den, big.NewInt(60))
	}
	return sum
}

// KashiStep is the map x -> (s + 4x^3)/3. Its fixed point near 0 is sin 1 degree when s = sin 3 degrees,
// by sin 3t = 3 sin t - 4 sin^3 t.
func KashiStep(s, x float64) float64 { return (s + 4*x*x*x) / 3 }

// KashiIterate returns x_0 = s/3, x_1, ..., x_steps with x_{i+1} = KashiStep(s, x_i), in float64.
func KashiIterate(s float64, steps int) []float64 {
	// region iteration
	xs := []float64{s / 3} // x_0 = s/3
	for i := 0; i < steps; i++ {
		xs = append(xs, KashiStep(s, xs[i])) // (s + 4x^3)/3
	}
	// endregion
	return xs
}

// KashiIterateRat runs the same iteration in exact rational arithmetic from a rational value s.
func KashiIterateRat(s *big.Rat, steps int) []*big.Rat {
	three, four := big.NewRat(3, 1), big.NewRat(4, 1)
	xs := []*big.Rat{new(big.Rat).Quo(s, three)}
	for i := 0; i < steps; i++ {
		x := xs[i]
		y := new(big.Rat).Mul(x, x)
		y.Mul(y, x)
		y.Mul(y, four)
		y.Add(y, s)
		y.Quo(y, three)
		xs = append(xs, y)
	}
	return xs
}
