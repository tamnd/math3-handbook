// Package quadint computes in the quadratic integer rings Z[√d], as in
// Chapter 3 of A4. An element a + b√d is a pair of int64 coefficients. The
// package gives the ring operations, the conjugate and the norm
// N(a + b√d) = a² - db², the test for units, exact division, the units up to
// a bound on the coefficients, and, for d < 0, the elements of a given norm
// and all factorizations of an element into two non-units. Chapter 4 of A4
// imports the package for the rings Z[i] and Z[√-5].
//
// The coefficients are int64, and the package does not test for overflow.
// The norms and products in the tests stay far below 2^63.
package quadint

import (
	"fmt"
	"math"
	"sort"
	"strings"
)

// Ring is the ring Z[√d] for an integer d that is not a square.
type Ring struct {
	D int64
}

// Elem is the element A + B√d of a ring Z[√d].
type Elem struct {
	A, B int64
}

// New returns the ring Z[√d]. It panics when d is a square, d = 0 and d = 1
// included, since then Z[√d] is Z.
func New(d int64) Ring {
	if d >= 0 {
		if r := isqrt(d); r*r == d {
			panic(fmt.Sprintf("quadint: %d is a square", d))
		}
	}
	return Ring{D: d}
}

// isqrt returns the largest r >= 0 with r*r <= n, for n >= 0. It starts from
// the floating point root and corrects it, comparing r with n/r so that no
// product overflows.
func isqrt(n int64) int64 {
	if n < 2 {
		return n
	}
	r := int64(math.Sqrt(float64(n)))
	for r > n/r {
		r--
	}
	for r+1 <= n/(r+1) {
		r++
	}
	return r
}

// IsSquare reports whether n is the square of an integer.
func IsSquare(n int64) bool {
	if n < 0 {
		return false
	}
	r := isqrt(n)
	return r*r == n
}

// Int returns the element a = a + 0√d.
func Int(a int64) Elem { return Elem{A: a} }

// Add returns x + y.
func (r Ring) Add(x, y Elem) Elem { return Elem{x.A + y.A, x.B + y.B} }

// Sub returns x - y.
func (r Ring) Sub(x, y Elem) Elem { return Elem{x.A - y.A, x.B - y.B} }

// Neg returns -x.
func (r Ring) Neg(x Elem) Elem { return Elem{-x.A, -x.B} }

// Mul returns xy = (ac + dbe) + (ae + bc)√d for x = a + b√d, y = c + e√d.
func (r Ring) Mul(x, y Elem) Elem {
	return Elem{x.A*y.A + r.D*x.B*y.B, x.A*y.B + x.B*y.A}
}

// Pow returns x^n for n >= 0, by repeated squaring.
func (r Ring) Pow(x Elem, n int) Elem {
	p := Int(1)
	for ; n > 0; n /= 2 {
		if n%2 == 1 {
			p = r.Mul(p, x)
		}
		x = r.Mul(x, x)
	}
	return p
}

// region norm

// Conj returns the conjugate a - b√d of x = a + b√d.
func (r Ring) Conj(x Elem) Elem { return Elem{x.A, -x.B} }

// Norm returns N(x) = x * Conj(x) = a² - db².
func (r Ring) Norm(x Elem) int64 { return x.A*x.A - r.D*x.B*x.B }

// IsUnit reports whether x is a unit: N(x) = ±1, with inverse ±Conj(x).
func (r Ring) IsUnit(x Elem) bool {
	n := r.Norm(x)
	return n == 1 || n == -1
}

// endregion

// Inverse returns the inverse of a unit x, and false when x is not a unit.
func (r Ring) Inverse(x Elem) (Elem, bool) {
	switch r.Norm(x) {
	case 1:
		return r.Conj(x), true
	case -1:
		return r.Neg(r.Conj(x)), true
	}
	return Elem{}, false
}

// Div returns q with x = q*y when y divides x in Z[√d], and false otherwise.
// It uses x/y = x Conj(y) / N(y): y divides x exactly when N(y) divides both
// coefficients of x Conj(y). It returns false for y = 0.
func (r Ring) Div(x, y Elem) (Elem, bool) {
	n := r.Norm(y)
	if n == 0 {
		return Elem{}, false
	}
	t := r.Mul(x, r.Conj(y))
	if t.A%n != 0 || t.B%n != 0 {
		return Elem{}, false
	}
	return Elem{t.A / n, t.B / n}, true
}

// String writes x as "a + b√d", leaving out zero parts and the coefficient 1,
// as "2", "√-5", "1 - √-5" or "-3 + 2√2".
func (r Ring) String(x Elem) string {
	root := fmt.Sprintf("√%d", r.D)
	if r.D == -1 {
		root = "i"
	}
	if x.B == 0 {
		return fmt.Sprint(x.A)
	}
	var sb strings.Builder
	b := x.B
	if x.A != 0 {
		sb.WriteString(fmt.Sprint(x.A))
		if b < 0 {
			sb.WriteString(" - ")
			b = -b
		} else {
			sb.WriteString(" + ")
		}
	}
	switch b {
	case 1:
	case -1:
		sb.WriteString("-")
	default:
		sb.WriteString(fmt.Sprint(b))
	}
	sb.WriteString(root)
	return sb.String()
}

// Units returns the units a + b√d with |b| <= bound, sorted by |b| and then
// by a and b. For d < 0 there are only ±1, and ±i when d = -1. For d > 0 a
// unit with a given b has a² = db² ± 1, so the search tests two numbers for
// squares for each b.
func (r Ring) Units(bound int64) []Elem {
	var out []Elem
	add := func(a, b int64) {
		out = append(out, Elem{a, b})
		if a != 0 {
			out = append(out, Elem{-a, b})
		}
	}
	for b := int64(0); b <= bound; b++ {
		for _, s := range []int64{1, -1} {
			m := r.D*b*b + s // a² = db² + N with N = s
			if !IsSquare(m) {
				continue
			}
			a := isqrt(m)
			add(a, b)
			if b != 0 {
				add(a, -b)
			}
		}
		if r.D < 0 && -r.D*b*b > 1 {
			break // a² + |d|b² = 1 needs |d|b² <= 1
		}
	}
	sort.Slice(out, func(i, j int) bool {
		x, y := out[i], out[j]
		if abs(x.B) != abs(y.B) {
			return abs(x.B) < abs(y.B)
		}
		if x.A != y.A {
			return x.A < y.A
		}
		return x.B < y.B
	})
	return out
}

// FundamentalUnit returns, for d > 0, the least unit a + b√d that is
// greater than 1, found among the units with 1 <= b <= bound. Such a unit has
// a >= 1 and b >= 1 (Proposition prop:idom-sqrt2-units for d = 2). It
// returns false for d < 0 and when no unit is found within the bound.
func (r Ring) FundamentalUnit(bound int64) (Elem, bool) {
	if r.D < 0 {
		return Elem{}, false
	}
	for b := int64(1); b <= bound; b++ {
		for _, s := range []int64{-1, 1} {
			m := r.D*b*b + s
			if m > 0 && IsSquare(m) {
				return Elem{isqrt(m), b}, true
			}
		}
	}
	return Elem{}, false
}

func abs(a int64) int64 {
	if a < 0 {
		return -a
	}
	return a
}

// OfNorm returns, for d < 0, all elements a + b√d with norm n, that is, with
// a² + |d|b² = n. There are finitely many, since |b| <= sqrt(n/|d|). It
// panics for d > 0, where an element of norm n has infinitely many
// associates.
func (r Ring) OfNorm(n int64) []Elem {
	if r.D > 0 {
		panic("quadint: OfNorm needs d < 0")
	}
	var out []Elem
	e := -r.D
	for b := int64(0); e*b*b <= n; b++ {
		m := n - e*b*b
		if !IsSquare(m) {
			continue
		}
		a := isqrt(m)
		for _, sa := range []int64{1, -1} {
			for _, sb := range []int64{1, -1} {
				x := Elem{sa * a, sb * b}
				if (a == 0 && sa < 0) || (b == 0 && sb < 0) {
					continue
				}
				out = append(out, x)
			}
		}
	}
	return out
}

// Canon returns the associate of x that the package uses as the
// representative of its class: for d = -1 the one of the four associates
// x, ix, -x, -ix with a > 0 and b >= 0, and for d < -1 the one of x, -x with
// a > 0, or a = 0 and b > 0. It returns x for d > 0 and for x = 0.
func (r Ring) Canon(x Elem) Elem {
	if r.D > 0 || x == (Elem{}) {
		return x
	}
	cands := []Elem{x, r.Neg(x)}
	if r.D == -1 {
		i := Elem{0, 1}
		cands = append(cands, r.Mul(i, x), r.Neg(r.Mul(i, x)))
	}
	for _, c := range cands {
		if c.A > 0 && (r.D < -1 || c.B >= 0) {
			return c
		}
	}
	for _, c := range cands {
		if c.A == 0 && c.B > 0 {
			return c
		}
	}
	return x
}

// Factorizations returns, for d < 0, the factorizations x = y*z of a nonzero
// x into two non-units, with each pair listed once up to order and units.
// It follows alg:idom-factor-norm: N(y) divides N(x) with 1 < N(y) < N(x),
// and the candidates y are the finitely many elements of such a norm. In each
// pair, y is the representative Canon(y) and z = x/y, so that y*z = x.
func (r Ring) Factorizations(x Elem) [][2]Elem {
	n := r.Norm(x)
	if r.D > 0 || n == 0 {
		panic("quadint: Factorizations needs d < 0 and x != 0")
	}
	seen := map[[2]Elem]bool{}
	var out [][2]Elem
	// region factor
	for m := int64(2); m*m <= n; m++ { // N(y) <= N(z), so N(y)^2 <= N(x)
		if n%m != 0 {
			continue
		}
		for _, y := range r.OfNorm(m) {
			z, ok := r.Div(x, y)
			if !ok {
				continue // N(y) | N(x), but y does not divide x
			}
			cy, cz := r.Canon(y), r.Canon(z)
			key := [2]Elem{cy, cz}
			if less(cz, cy) {
				key = [2]Elem{cz, cy}
			}
			if seen[key] {
				continue
			}
			seen[key] = true
			q, _ := r.Div(x, cy)
			out = append(out, [2]Elem{cy, q})
		}
	}
	// endregion
	return out
}

func less(x, y Elem) bool {
	if x.A != y.A {
		return x.A < y.A
	}
	return x.B < y.B
}
