// Package zeta counts the ideals of a number field by their norms and finds
// class numbers from values of L-functions, for Chapter 10 of T2.
package zeta

import (
	"math"

	"github.com/tamnd/math3-handbook/examples/T2/quadratic"
	"github.com/tamnd/math3-handbook/examples/T2/splitting"
)

// Prime reports whether n is a prime number.
func Prime(n int64) bool {
	for q := int64(2); q*q <= n; q++ {
		if n%q == 0 {
			return false
		}
	}
	return n > 1
}

// roots returns the number of different roots of f modulo the prime p > 2.
// It is the degree of the gcd of f and x^p - x.
func roots(f splitting.Poly, p int64) int {
	pow, sq := splitting.Poly{1}, splitting.Poly{0, 1}
	for n := p; n > 0; n /= 2 {
		if n%2 == 1 {
			_, pow = pow.Mul(sq).DivMod(f, p)
		}
		_, sq = sq.Mul(sq).DivMod(f, p)
	}
	a, b := f.Mod(p), pow.Sub(splitting.Poly{0, 1}).Mod(p)
	for len(b) > 0 {
		_, r := a.DivMod(b, p)
		a, b = b, r
	}
	return a.Deg()
}

// norms returns the norms q <= x of the prime ideals over p in Z[a], where
// a is a root of f and Z[a] is a ring of integers. A prime p with p^2 > x
// has only norms q = p there, one for each root of f modulo p.
func norms(f splitting.Poly, p, x int64) []int64 {
	var list []int64
	if p > 2 && p > x/p {
		for range roots(f, p) {
			list = append(list, p)
		}
		return list
	}
	factors, _ := splitting.Over(f, p)
	for _, c := range factors {
		q := int64(1)
		for range c.H.Deg() {
			if q *= p; q > x {
				break
			}
		}
		if q <= x {
			list = append(list, q)
		}
	}
	return list
}

// region ideals

// Ideals returns a list a in which a[m] is the number of ideals of norm m
// for 1 <= m <= x, in the ring Z[a] = O_K given by the root a of f.
func Ideals(f splitting.Poly, x int64) []int64 {
	a := make([]int64, x+1)
	a[1] = 1 // the ideal (1)
	for p := int64(2); p <= x; p++ {
		if !Prime(p) {
			continue
		}
		for _, q := range norms(f, p, x) {
			for m := int64(1); q*m <= x; m++ {
				a[q*m] += a[m]
			}
		}
	}
	return a
}

// endregion

// Count returns the number of ideals of norm at most x.
func Count(f splitting.Poly, x int64) int64 {
	n := int64(0)
	for _, c := range Ideals(f, x) {
		n += c
	}
	return n
}

// region classnumber

// ClassNumber returns the class number of the imaginary quadratic field of
// discriminant d, from the sum of a chi_d(a) for 0 < a < |d|.
func ClassNumber(d int64) int64 {
	w := int64(2)
	switch d {
	case -3:
		w = 6
	case -4:
		w = 4
	}
	sum := int64(0)
	for a := int64(1); a < -d; a++ {
		sum += a * int64(quadratic.Chi(d, a))
	}
	return -w * sum / (2 * -d) // the division is exact
}

// endregion

// HalfSum returns the sum of chi_d(a) for 0 < a < |d|/2.
func HalfSum(d int64) int64 {
	sum := int64(0)
	for a := int64(1); 2*a < max(d, -d); a++ {
		sum += int64(quadratic.Chi(d, a))
	}
	return sum
}

// LogSum returns -1/2 times the sum of chi_d(a) log sin(pi a/d) for
// 0 < a < d. For a fundamental discriminant d > 0 it is h log(epsilon).
func LogSum(d int64) float64 {
	sum := 0.0
	for a := int64(1); a < d; a++ {
		if c := quadratic.Chi(d, a); c != 0 {
			sum += float64(c) * math.Log(math.Sin(math.Pi*float64(a)/float64(d)))
		}
	}
	return -sum / 2
}

// Partial returns the sum of chi_d(m)/m for 1 <= m <= x.
func Partial(d, x int64) float64 {
	period := max(d, -d)
	chi := make([]float64, period)
	for a := int64(1); a < period; a++ {
		chi[a] = float64(quadratic.Chi(d, a))
	}
	sum := 0.0
	for m := x; m >= 1; m-- {
		sum += chi[m%period] / float64(m)
	}
	return sum
}

// Residue returns the number 2^r1 (2 pi)^r2 h R/(w sqrt |d|).
func Residue(r1, r2 int, h, regulator, w, d float64) float64 {
	return math.Pow(2, float64(r1)) * math.Pow(2*math.Pi, float64(r2)) * h * regulator / (w * math.Sqrt(math.Abs(d)))
}
