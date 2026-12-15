// Package squares writes numbers as sums of two and of four squares, with the
// Gaussian integers, for Chapter 6 of T1.
package squares

import (
	"github.com/tamnd/math3-handbook/examples/T1/modarith"
	"github.com/tamnd/math3-handbook/examples/T1/qres"
)

// Gauss is the Gaussian integer A + Bi. The products below stay in int64 when
// the norms are below 2^62.
type Gauss struct{ A, B int64 }

// Mul returns z w.
func (z Gauss) Mul(w Gauss) Gauss {
	return Gauss{z.A*w.A - z.B*w.B, z.A*w.B + z.B*w.A}
}

// Sub returns z - w.
func (z Gauss) Sub(w Gauss) Gauss { return Gauss{z.A - w.A, z.B - w.B} }

// Norm returns N(z) = A^2 + B^2.
func (z Gauss) Norm() int64 { return z.A*z.A + z.B*z.B }

// nearest returns the integer nearest to u/n for n > 0, rounding halves up.
func nearest(u, n int64) int64 {
	q := (2*u + n) / (2 * n)
	if (2*u+n)%(2*n) != 0 && 2*u+n < 0 {
		q-- // Go rounds toward zero; we want the floor
	}
	return q
}

// Quo returns the Gaussian integer nearest to z/w, for w != 0.
func Quo(z, w Gauss) Gauss {
	n := w.Norm()
	u := z.Mul(Gauss{w.A, -w.B}) // z/w = u/n
	return Gauss{nearest(u.A, n), nearest(u.B, n)}
}

// GCD returns a gcd of z and w by Euclid's algorithm in Z[i].
func GCD(z, w Gauss) Gauss {
	// region gcd
	for w != (Gauss{}) {
		k := Quo(z, w)            // the lattice point nearest to z/w
		z, w = w, z.Sub(k.Mul(w)) // the remainder has norm at most N(w)/2
	}
	return z
	// endregion
}

// TwoSquares returns x >= y >= 0 with x^2 + y^2 = p for a prime p = 2 or
// p ≡ 1 (mod 4) below 2^31, and false for other primes.
func TwoSquares(p uint64) (x, y uint64, ok bool) {
	if p == 2 {
		return 1, 1, true
	}
	if p%4 != 1 {
		return 0, 0, false
	}
	c := qres.LeastNonresidue(p)
	a := modarith.PowMod(c, (p-1)/4, p) // a^2 ≡ -1 (mod p)
	g := GCD(Gauss{int64(p), 0}, Gauss{int64(a), 1})
	x, y = uint64(abs(g.A)), uint64(abs(g.B))
	if x < y {
		x, y = y, x
	}
	return x, y, x*x+y*y == p
}

// TwoSquaresEuclid returns the same pair as TwoSquares by the integer
// shortcut: Euclid's algorithm on p and the root a < p/2 of -1, stopped at
// the first remainder below the square root of p.
func TwoSquaresEuclid(p uint64) (x, y uint64, ok bool) {
	if p == 2 {
		return 1, 1, true
	}
	if p%4 != 1 {
		return 0, 0, false
	}
	a := modarith.PowMod(qres.LeastNonresidue(p), (p-1)/4, p)
	if 2*a > p {
		a = p - a
	}
	r0, r1 := p, a
	for r1*r1 > p {
		r0, r1 = r1, r0%r1
	}
	x = r1
	y = isqrt(p - x*x)
	if x < y {
		x, y = y, x
	}
	return x, y, x*x+y*y == p
}

// R2 counts the pairs (x, y) of integers with x^2 + y^2 = n, by search.
func R2(n uint64) uint64 {
	var count uint64 // the pairs with x, y >= 0, each with its signs
	for x := uint64(0); x*x <= n; x++ {
		y := isqrt(n - x*x)
		if y*y != n-x*x {
			continue
		}
		switch {
		case x == 0 && y == 0:
			count++
		case x == 0 || y == 0:
			count += 2 // the signs of the nonzero coordinate
		default:
			count += 4
		}
	}
	return count
}

// R2Formula returns 4 times the sum of chi(d) over the divisors d of n >= 1.
func R2Formula(n uint64) uint64 {
	var s int64
	for d := uint64(1); d*d <= n; d++ {
		if n%d != 0 {
			continue
		}
		s += chi(d)
		if e := n / d; e != d {
			s += chi(e)
		}
	}
	return uint64(4 * s)
}

func chi(d uint64) int64 {
	switch d % 4 {
	case 1:
		return 1
	case 3:
		return -1
	}
	return 0
}

// FourSquares returns a >= b >= c >= d >= 0 with a^2 + b^2 + c^2 + d^2 = n,
// by search.
func FourSquares(n uint64) [4]uint64 {
	// region four
	for a := isqrt(n); ; a-- {
		for b := min(a, isqrt(n-a*a)); ; b-- {
			m := n - a*a - b*b // left for c^2 + d^2, with c >= d
			for c := min(b, isqrt(m)); 2*c*c >= m; c-- {
				d := isqrt(m - c*c)
				if d*d == m-c*c {
					return [4]uint64{a, b, c, d}
				}
				if c == 0 {
					break
				}
			}
			if b == 0 {
				break
			}
		}
	}
	// endregion
}

// Least returns the least number of squares with sum n.
func Least(n uint64) int {
	if y := isqrt(n); y*y == n {
		return 1
	}
	if R2(n) > 0 {
		return 2
	}
	for a := uint64(0); 3*a*a <= n; a++ {
		if R2(n-a*a) > 0 {
			return 3
		}
	}
	return 4
}

func abs(a int64) int64 {
	if a < 0 {
		return -a
	}
	return a
}

func isqrt(n uint64) uint64 {
	r := uint64(0)
	for bit := uint64(1) << 31; bit > 0; bit >>= 1 {
		if t := r | bit; t*t <= n {
			r = t
		}
	}
	return r
}
