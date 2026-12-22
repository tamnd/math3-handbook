// Package classgroup computes class groups of number fields for Chapter 6 of
// T2. The primes of norm at most the Minkowski bound generate the group, and
// elements of small norm give relations among them. The Smith form of the
// relation matrix gives a group that maps onto the class group. For quadratic
// fields the package also counts the classes, and this proves the answer. It
// also solves x^2 + d = y^3 by the theorem of the chapter.
package classgroup

import (
	"math"
	"slices"

	"github.com/tamnd/math3-handbook/examples/A3/smith"
	"github.com/tamnd/math3-handbook/examples/T2/ideals"
)

// Bound returns the Minkowski bound (4/pi)^r2 n!/n^n sqrt|d| of a number field
// of degree n with r2 pairs of complex embeddings and discriminant d.
func Bound(n, r2 int, d int64) float64 {
	b := math.Pow(4/math.Pi, float64(r2)) * math.Sqrt(math.Abs(float64(d)))
	for k := 1; k <= n; k++ {
		b *= float64(k) / float64(n)
	}
	return b
}

// primeBase returns p when m is a power p^f of a prime p with f >= 1, and 0
// otherwise.
func primeBase(m int64) int64 {
	for p := int64(2); p <= m; p++ {
		if m%p == 0 {
			for m%p == 0 {
				m /= p
			}
			if m == 1 {
				return p
			}
			return 0
		}
	}
	return 0
}

// inside reports whether the ideal a is contained in the ideal b, that is,
// whether b divides a.
func inside(a, b ideals.Ideal) bool {
	for _, x := range a {
		if !b.Has(x) {
			return false
		}
	}
	return true
}

// Primes returns the prime ideals of r with norm at most bound, in the order
// of their norms. An ideal of norm p^f is prime when no prime of smaller norm
// p^g contains it.
func Primes(r ideals.Ring, bound float64) []ideals.Ideal {
	var out []ideals.Ideal
	for m := int64(2); float64(m) <= bound; m++ {
		p := primeBase(m)
		if p == 0 {
			continue
		}
		for _, a := range r.OfNorm(m) {
			if !slices.ContainsFunc(out, func(q ideals.Ideal) bool {
				return q.Norm()%p == 0 && inside(a, q)
			}) {
				out = append(out, a)
			}
		}
	}
	return out
}

// Factor returns the exponents of the primes ps in the ideal a, and reports
// whether a is the product of these prime powers.
func Factor(r ideals.Ring, a ideals.Ideal, ps []ideals.Ideal) ([]int64, bool) {
	e := make([]int64, len(ps))
	for i, p := range ps {
		for inside(a, p) {
			a = r.Quo(a, p) // a = p c gives the quotient c
			e[i]++
		}
	}
	return e, a.Norm() == 1
}

// elements calls f for every nonzero element whose coordinates lie between
// -size and size.
func elements(n int, size int64, f func(ideals.Elem)) {
	x := make(ideals.Elem, n)
	var fill func(i int)
	fill = func(i int) {
		if i == n {
			if slices.ContainsFunc(x, func(c int64) bool { return c != 0 }) {
				f(slices.Clone(x))
			}
			return
		}
		for c := -size; c <= size; c++ {
			x[i] = c
			fill(i + 1)
		}
	}
	fill(0)
}

// region group

// Group returns the primes of norm at most bound, the relations that the
// elements with coordinates at most size give, and the invariant factors
// d_1 | d_2 | ... of Z^k modulo the relations. free is the rank of the free
// part, and it is 0 when enough relations were found. The class group is a
// quotient of this group, so the product of the factors is an upper bound
// for the class number.
func Group(r ideals.Ring, bound float64, size int64) (ps []ideals.Ideal, rel [][]int64, free int, factors []int64) {
	ps = Primes(r, bound)
	if len(ps) == 0 {
		return ps, nil, 0, nil // no generators: the group is trivial
	}
	elements(r.N(), size, func(x ideals.Elem) {
		if e, ok := Factor(r, r.New(x), ps); ok && !slices.ContainsFunc(rel, func(f []int64) bool { return slices.Equal(e, f) }) {
			rel = append(rel, e)
		}
	})
	if len(rel) == 0 {
		return ps, rel, len(ps), nil
	}
	free, big := smith.Structure(smith.FromInts(rel))
	for _, d := range big {
		factors = append(factors, d.Int64())
	}
	return ps, rel, free, factors
}

// endregion

// Unit returns the unit x + y sqrt d > 1 of Z[sqrt d], for squarefree d > 1.
// The convergent x/y of sqrt d before the end of the first period of its
// continued fraction solves x^2 - d y^2 = 1 or -1, as in T1. Only the size
// of the unit is needed.
func Unit(d int64) float64 {
	a0 := isqrt(d)
	m, q, a := int64(0), int64(1), a0
	x0, x1, y0, y1 := int64(1), a0, int64(0), int64(1)
	for a != 2*a0 {
		m = a*q - m
		q = (d - m*m) / q
		a = (a0 + m) / q
		x0, x1 = x1, a*x1+x0
		y0, y1 = y1, a*y1+y0
	}
	return float64(x0) + float64(y0)*math.Sqrt(float64(d))
}

// isqrt returns the integer part of the square root of n, and -1 for n < 0.
func isqrt(n int64) int64 {
	if n < 0 {
		return -1
	}
	s := int64(math.Sqrt(float64(n)))
	for s*s > n {
		s--
	}
	for (s+1)*(s+1) <= n {
		s++
	}
	return s
}

// region principal

// Principal reports whether the ideal a of the integers of a quadratic field
// is principal. Let n = N(a), let disc = t^2 - 4m be the discriminant and let
// g = u + v w be a generator. For disc < 0, 4n = (2u + tv)^2 - disc v^2
// bounds v. For disc > 0, a power of the unit e > 1 moves g so that
// sqrt(n/e) <= |g| < sqrt(n e). Then |g'| = n/|g| is in the same range, and
// |v| sqrt(disc) = |g - g'| < 2 sqrt(n e).
func Principal(r ideals.Ring, a ideals.Ideal, e float64) bool {
	m, t := r.F[0], -r.F[1]
	disc, n := t*t-4*m, a.Norm()
	for v := int64(0); ; v++ {
		if disc < 0 && -disc*v*v > 4*n || disc > 0 && float64(v)*math.Sqrt(float64(disc)) >= 2*math.Sqrt(float64(n)*e) {
			return false
		}
		for _, s := range []int64{-4 * n, 4 * n} { // (2u + tv)^2 = disc v^2 + 4 N(g)
			w := isqrt(disc*v*v + s)
			if w < 0 || w*w != disc*v*v+s || (w-t*v)%2 != 0 {
				continue
			}
			if a.Has(ideals.Elem{(w - t*v) / 2, v}) || a.Has(ideals.Elem{(-w - t*v) / 2, v}) {
				return true
			}
		}
	}
}

// endregion

// Classes returns one ideal for each class of the quadratic field Q(sqrt d),
// d squarefree, from the ideals of norm at most its Minkowski bound. By the
// finiteness theorem every class has such an ideal, so the length of the
// result is the class number. Two ideals a and b are in one class when a
// times the conjugate of b is principal, since b times its conjugate is (N b).
func Classes(d int64) []ideals.Ideal {
	r := ideals.Quadratic(d)
	disc, r2 := d, 1
	if (d%4+4)%4 != 1 {
		disc = 4 * d
	}
	e := 0.0
	if d > 0 {
		r2, e = 0, Unit(d)
	}
	var reps []ideals.Ideal
	for n := int64(1); float64(n) <= Bound(2, r2, disc); n++ {
		for _, a := range r.OfNorm(n) {
			if !slices.ContainsFunc(reps, func(b ideals.Ideal) bool { return Principal(r, r.Prod(a, r.Conj(b)), e) }) {
				reps = append(reps, a)
			}
		}
	}
	return reps
}

// region cubes

// Cubes returns the solutions x >= 0, y of x^2 + d = y^3 that come from
// d = 3a^2 + 1 or d = 3a^2 - 1, for squarefree d > 1: y = a^2 + d and
// x = |a(a^2 - 3d)|. It reports whether the list is complete by thm:fcls-cubes,
// that is, whether d is not 3 modulo 4 and 3 does not divide the class number
// of Q(sqrt -d).
func Cubes(d int64) (sol [][2]int64, complete bool) {
	for a := int64(1); 3*a*a-1 <= d; a++ {
		if d == 3*a*a+1 || d == 3*a*a-1 {
			x := a * (a*a - 3*d)
			sol = append(sol, [2]int64{max(x, -x), a*a + d})
		}
	}
	return sol, d%4 != 3 && len(Classes(-d))%3 != 0
}

// endregion

// Search returns the solutions x >= 0, y <= ymax of x^2 + d = y^3, by trying
// every y.
func Search(d, ymax int64) [][2]int64 {
	var sol [][2]int64
	for y := int64(1); y <= ymax; y++ {
		if x := isqrt(y*y*y - d); x >= 0 && x*x == y*y*y-d {
			sol = append(sol, [2]int64{x, y})
		}
	}
	return sol
}
