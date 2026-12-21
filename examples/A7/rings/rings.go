// Package rings computes the numbers that the page "The rings of this book" prints for the rings that run through A7:
// the units, nilpotents and idempotents of Z/n, the fibres of the quadratic rings over the primes of Z, their units
// and class numbers, the Hilbert functions of the plane, the cone and the twisted cubic, the Hilbert-Samuel functions
// of plane curves at the origin, square roots in the p-adic integers, and inverses in the power series ring.
package rings

import "math/big"

// This file serves A7, front matter, "The rings of this book".

// PrimeFactors returns the distinct primes that divide n >= 1, in increasing order.
func PrimeFactors(n int) []int {
	var ps []int
	for p := 2; p*p <= n; p++ {
		if n%p == 0 {
			ps = append(ps, p)
			for n%p == 0 {
				n /= p
			}
		}
	}
	if n > 1 {
		ps = append(ps, n)
	}
	return ps
}

// PrimePowers returns the largest powers of the primes that divide n: the moduli of the factors of Z/n in the
// Chinese remainder theorem, as 12 = 4 * 3.
func PrimePowers(n int) []int {
	var qs []int
	for _, p := range PrimeFactors(n) {
		q := 1
		for n%p == 0 {
			n /= p
			q *= p
		}
		qs = append(qs, q)
	}
	return qs
}

func gcd(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	if a < 0 {
		return -a
	}
	return a
}

// Units returns the units of Z/n, the residues prime to n.
func Units(n int) []int {
	var us []int
	for a := 0; a < n; a++ {
		if gcd(a, n) == 1 {
			us = append(us, a)
		}
	}
	return us
}

// Nilpotents returns the nilpotent elements of Z/n: the residues a with a^k = 0 for some k.
func Nilpotents(n int) []int {
	var ns []int
	for a := 0; a < n; a++ {
		x := a % n
		for k := 0; k < 64 && x != 0; k++ {
			x = x * a % n
		}
		if x == 0 {
			ns = append(ns, a)
		}
	}
	return ns
}

// Idempotents returns the idempotents of Z/n, the residues e with e^2 = e.
func Idempotents(n int) []int {
	var es []int
	for e := 0; e < n; e++ {
		if e*e%n == e%n {
			es = append(es, e)
		}
	}
	return es
}

// Point is a prime of a quadratic ring Z[x]/(x^2 + bx + c) over a prime p of Z: Root is the root of x^2 + bx + c
// modulo p that the prime contains, or -1 for an inert prime, and Double says that the root is a double root, so
// that the fibre has a nilpotent.
type Point struct {
	Root   int
	Double bool
}

// Fibre returns the primes of Z[x]/(x^2 + bx + c) over the prime p. They are the primes (p, x - r), one for each
// root r of x^2 + bx + c modulo p, or the one prime (p) when there is no root.
func Fibre(b, c, p int) []Point {
	var pts []Point
	for r := 0; r < p; r++ {
		if ((r*r+b*r+c)%p+p)%p == 0 {
			// r is a double root when it is also a root of the derivative 2x + b.
			pts = append(pts, Point{r, ((2*r+b)%p+p)%p == 0})
		}
	}
	if len(pts) == 0 {
		return []Point{{-1, false}}
	}
	return pts
}

// NormForm is the binary quadratic form a x^2 + b xy + c y^2. The norm of x + yi in Z[i] is x^2 + y^2, the norm of
// x + y√-5 in Z[√-5] is x^2 + 5y^2, and the norm of x + yω in Z[ω], with ω = (1 + √-3)/2, is x^2 + xy + y^2.
type NormForm struct{ A, B, C int }

// Represent returns the pairs (x, y) with a x^2 + b xy + c y^2 = n, for a positive definite form.
func (f NormForm) Represent(n int) [][2]int {
	var out [][2]int
	for x := -n; x <= n; x++ {
		for y := -n; y <= n; y++ {
			if f.A*x*x+f.B*x*y+f.C*y*y == n {
				out = append(out, [2]int{x, y})
			}
		}
	}
	return out
}

// ClassNumber returns the number of reduced primitive positive definite forms a x^2 + b xy + c y^2 of discriminant
// d = b^2 - 4ac < 0: those with |b| <= a <= c, and b >= 0 when |b| = a or a = c. It is the order of the class group
// of the quadratic ring of discriminant d.
func ClassNumber(d int) int {
	h := 0
	for a := 1; 3*a*a <= -d; a++ {
		for b := -a + 1; b <= a; b++ {
			if (b*b-d)%(4*a) != 0 {
				continue
			}
			c := (b*b - d) / (4 * a)
			if c < a || (c == a && b < 0) {
				continue
			}
			if gcd(gcd(a, b), c) == 1 {
				h++
			}
		}
	}
	return h
}

// Monomial is the exponent vector of a monomial.
type Monomial []int

func divides(m, n Monomial) bool {
	for i := range m {
		if m[i] > n[i] {
			return false
		}
	}
	return true
}

// monomials returns the monomials of degree d in v variables.
func monomials(v, d int) []Monomial {
	if v == 1 {
		return []Monomial{{d}}
	}
	var out []Monomial
	for a := d; a >= 0; a-- {
		for _, m := range monomials(v-1, d-a) {
			out = append(out, append(Monomial{a}, m...))
		}
	}
	return out
}

// Standard returns the number of monomials of degree d in v variables that no generator divides. For a monomial
// ideal it is the value at d of the Hilbert function of the quotient ring; for any homogeneous ideal it is the value
// of the quotient by its initial ideal, which is the same.
func Standard(v, d int, gens []Monomial) int {
	n := 0
	for _, m := range monomials(v, d) {
		ok := true
		for _, g := range gens {
			if divides(g, m) {
				ok = false
				break
			}
		}
		if ok {
			n++
		}
	}
	return n
}

// TwistedCubicHilbert returns the dimension of the forms of degree d on the twisted cubic: the number of distinct
// monomials s^(3d - j) t^j that the monomials of degree d in x, y, z, w give under x = s^3, y = s^2 t, z = s t^2 and
// w = t^3. It is the value at d of the Hilbert function of k[x, y, z, w] modulo the ideal of the curve.
func TwistedCubicHilbert(d int) int {
	seen := map[int]bool{}
	for _, m := range monomials(4, d) {
		seen[m[1]+2*m[2]+3*m[3]] = true
	}
	return len(seen)
}

// Poly2 is a polynomial in x and y with integer coefficients, as a map from the exponents (i, j) of x^i y^j.
type Poly2 map[[2]int]int64

// SamuelLength returns the length of k[x, y]/(f, (x, y)^n) over k = Q, for f with f(0, 0) = 0. It is the value at n of
// the Hilbert-Samuel function of the local ring of the curve f = 0 at the origin. The program counts the monomials of
// degree less than n and subtracts the rank of the multiples x^i y^j f, cut at degree n.
func SamuelLength(f Poly2, n int) int {
	index := map[[2]int]int{}
	for d := 0; d < n; d++ {
		for i := 0; i <= d; i++ {
			index[[2]int{i, d - i}] = len(index)
		}
	}
	var rows [][]*big.Rat
	for e := range index {
		row := make([]*big.Rat, len(index))
		for k := range row {
			row[k] = new(big.Rat)
		}
		for m, a := range f {
			if k, ok := index[[2]int{m[0] + e[0], m[1] + e[1]}]; ok {
				row[k].SetInt64(a)
			}
		}
		rows = append(rows, row)
	}
	return len(index) - rank(rows)
}

func rank(rows [][]*big.Rat) int {
	r := 0
	if len(rows) == 0 {
		return 0
	}
	for col := 0; col < len(rows[0]) && r < len(rows); col++ {
		piv := -1
		for i := r; i < len(rows); i++ {
			if rows[i][col].Sign() != 0 {
				piv = i
				break
			}
		}
		if piv < 0 {
			continue
		}
		rows[r], rows[piv] = rows[piv], rows[r]
		for i := r + 1; i < len(rows); i++ {
			if rows[i][col].Sign() == 0 {
				continue
			}
			q := new(big.Rat).Quo(rows[i][col], rows[r][col])
			for k := col; k < len(rows[i]); k++ {
				rows[i][k].Sub(rows[i][k], new(big.Rat).Mul(q, rows[r][k]))
			}
		}
		r++
	}
	return r
}

// SqrtLifts returns the square roots of a modulo p, p^2, ..., p^k that lift r: each is the one residue modulo p^j
// that is congruent to the one before modulo p^(j-1) and whose square is a modulo p^j. These are the first digits of
// a square root of a in the p-adic integers, by Hensel's lemma. It returns nil if some step has no lift or two.
func SqrtLifts(a, p, r, k int64) []int64 {
	out := []int64{r}
	q := p
	for j := int64(2); j <= k; j++ {
		next := q * p
		var found []int64
		for t := int64(0); t < p; t++ {
			x := r + t*q
			if ((x*x-a)%next+next)%next == 0 {
				found = append(found, x)
			}
		}
		if len(found) != 1 {
			return nil
		}
		r, q = found[0], next
		out = append(out, r)
	}
	return out
}

// SeriesInverse returns the first n coefficients of the inverse of the power series a in Z[[x]], whose constant term
// must be 1 or -1, which are the units of Z.
func SeriesInverse(a []int64, n int) []int64 {
	b := make([]int64, n)
	b[0] = a[0] // 1/a[0] = a[0] for a[0] = 1 or -1
	for k := 1; k < n; k++ {
		var s int64
		for i := 1; i <= k && i < len(a); i++ {
			s += a[i] * b[k-i]
		}
		b[k] = -a[0] * s
	}
	return b
}
