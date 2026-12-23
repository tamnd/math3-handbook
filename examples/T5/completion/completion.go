// Package completion computes in the rings Z_p and F_p[[t]] to a given number of digits.
//
// An element is the list of its first digits s_0, s_1, ..., s_{n-1}, for the uniformizer p or t. One type serves both
// rings: the only difference is that sums of digits are carried in Z_p and reduced modulo p in F_p[[t]].
package completion

import "errors"

// region ring
// Ring is Z_p if Carry is true and F_p[[t]] if it is false.
type Ring struct {
	P     int
	Carry bool
}

// Elem holds the first digits of an element. Its length is the precision.
type Elem []int

// digits turns a list of sums, one for each power of the uniformizer, into digits.
func (r Ring) digits(sums []int) Elem {
	x, carry := make(Elem, len(sums)), 0
	for n, s := range sums {
		s += carry
		x[n] = ((s % r.P) + r.P) % r.P
		if r.Carry {
			carry = (s - x[n]) / r.P
		}
	}
	return x
}

// Mul returns the product to the smaller of the two precisions.
func (r Ring) Mul(x, y Elem) Elem {
	sums := make([]int, min(len(x), len(y)))
	for i := range sums {
		for j := range len(sums) - i {
			sums[i+j] += x[i] * y[j]
		}
	}
	return r.digits(sums)
}

// endregion

// Add returns the sum to the smaller of the two precisions.
func (r Ring) Add(x, y Elem) Elem {
	sums := make([]int, min(len(x), len(y)))
	for i := range sums {
		sums[i] = x[i] + y[i]
	}
	return r.digits(sums)
}

// Neg returns -x.
func (r Ring) Neg(x Elem) Elem {
	sums := make([]int, len(x))
	for i := range sums {
		sums[i] = -x[i]
	}
	return r.digits(sums)
}

// Int returns the integer a with n digits.
func (r Ring) Int(a, n int) Elem {
	sums := make([]int, n)
	sums[0] = a
	return r.digits(sums)
}

// invMod returns the inverse of a modulo the prime p by a search, or 0 if there is none.
func invMod(a, p int) int {
	for b := 1; b < p; b++ {
		if a*b%p == 1 {
			return b
		}
	}
	return 0
}

// region inverse
// Inverse returns 1/u to the precision of u. Each round doubles the number of correct digits.
func (r Ring) Inverse(u Elem) (Elem, error) {
	if len(u) == 0 || u[0] == 0 {
		return nil, errors.New("not a unit")
	}
	w := Elem{invMod(u[0], r.P)}
	for len(w) < len(u) {
		n := min(2*len(w), len(u))
		w = append(w, make(Elem, n-len(w))...)
		uw := r.Mul(u[:n], w)
		w = r.Mul(w, r.Add(r.Int(2, n), r.Neg(uw)))
	}
	return w, nil
}

// endregion

// SquareRoot returns the root of y^2 = x with the first digit s, to the precision of x, for p odd. It finds one digit
// in each step, by a linear congruence modulo p. The digit s must be a square root of x[0] modulo p, and not 0.
func (r Ring) SquareRoot(x Elem, s int) (Elem, error) {
	inv := invMod(2*s%r.P, r.P)
	if len(x) == 0 || inv == 0 || s*s%r.P != x[0] {
		return nil, errors.New("no root with this first digit")
	}
	y := make(Elem, len(x))
	y[0] = s
	for n := 1; n < len(x); n++ {
		rest := r.Add(x[:n+1], r.Neg(r.Mul(y[:n+1], y[:n+1])))
		y[n] = rest[n] * inv % r.P
	}
	return y, nil
}

// Period returns the smallest m >= 1 and then the smallest start N such that x[i+m] = x[i] for all i >= N in the list,
// where the periodic part must fill at least half of the list. It returns 0, 0 if there is none.
func Period(x Elem) (m, start int) {
	for m = 1; m <= len(x)/4; m++ {
		start = len(x) - m
		for start > 0 && x[start-1] == x[start-1+m] {
			start--
		}
		if start <= len(x)/2 {
			return m, start
		}
	}
	return 0, 0
}
