// Package swclasses computes Stiefel-Whitney classes modulo 2 of the real
// projective spaces and of the tautological bundle over the Grassmannian of
// planes, as in Chapter 2 of G11.
//
// A class in the cohomology of RP^n with coefficients in Z/2 is a slice c of
// length n+1, where c[i] is the coefficient of a^i. Products are cut off above
// the degree n, since a^(n+1) = 0.
package swclasses

import (
	"fmt"
	"strings"
)

// region classes

// Mul returns the product of two classes of RP^n, with n+1 = len(c).
func Mul(c, d []bool) []bool {
	p := make([]bool, len(c))
	for i, x := range c {
		if !x {
			continue
		}
		for j := 0; i+j < len(p) && j < len(d); j++ {
			if d[j] {
				p[i+j] = !p[i+j]
			}
		}
	}
	return p
}

// Power returns (1 + a)^e in the cohomology of RP^n, one row of
// Pascal's triangle modulo 2 at a time.
func Power(n, e int) []bool {
	c := make([]bool, n+1)
	c[0] = true
	for range e {
		for i := n; i >= 1; i-- {
			c[i] = c[i] != c[i-1]
		}
	}
	return c
}

// Tangent returns w(T RP^n) = (1 + a)^(n+1).
func Tangent(n int) []bool { return Power(n, n+1) }

// Inverse returns the class v with w v = 1, degree by degree:
// v_0 = 1 and v_i = w_1 v_(i-1) + ... + w_i v_0. It needs w[0] = true.
func Inverse(w []bool) []bool {
	v := make([]bool, len(w))
	v[0] = true
	for i := 1; i < len(w); i++ {
		for j := 1; j <= i; j++ {
			if w[j] && v[i-j] {
				v[i] = !v[i]
			}
		}
	}
	return v
}

// Top returns the largest i with c[i] set.
func Top(c []bool) int {
	for i := len(c) - 1; i >= 0; i-- {
		if c[i] {
			return i
		}
	}
	return -1
}

// NoImmersion returns the largest N such that the dual class shows that
// RP^n does not immerse in R^N: N = n + d - 1, where d is the top degree of
// the inverse of w(T RP^n).
func NoImmersion(n int) int {
	return n + Top(Inverse(Tangent(n))) - 1
}

// endregion

// Format writes a class as a sum of powers of a, such as "1 + a^2 + a^4".
func Format(c []bool) string {
	var t []string
	for i, x := range c {
		switch {
		case !x:
		case i == 0:
			t = append(t, "1")
		case i == 1:
			t = append(t, "a")
		default:
			t = append(t, fmt.Sprintf("a^%d", i))
		}
	}
	if len(t) == 0 {
		return "0"
	}
	return strings.Join(t, " + ")
}
