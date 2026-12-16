package divide

import (
	"fmt"
	"strings"
)

// Base is the base of the digits of Mul: each int holds four decimal
// digits, and the least significant digit comes first.
const Base = 10000

// School returns the coefficients of the product of the polynomials a and
// b with len(a)*len(b) products of digits.
func School(a, b []int) []int {
	if len(a) == 0 || len(b) == 0 {
		return nil
	}
	c := make([]int, len(a)+len(b)-1)
	for i, x := range a {
		for j, y := range b {
			c[i+j] += x * y
		}
	}
	return c
}

func addPoly(a0, a1 []int) []int {
	s := make([]int, max(len(a0), len(a1)))
	for i, v := range a0 {
		s[i] += v
	}
	for i, v := range a1 {
		s[i] += v
	}
	return s
}

// Karatsuba returns the coefficients of the product of a and b, which
// have the same length. Below the length cut it uses the school method.
// region karatsuba
func Karatsuba(a, b []int, cut int) []int {
	n := len(a)
	if n <= max(cut, 1) {
		return School(a, b)
	}
	h := n / 2
	a0, a1, b0, b1 := a[:h], a[h:], b[:h], b[h:]
	z0 := Karatsuba(a0, b0, cut)
	z2 := Karatsuba(a1, b1, cut)
	z1 := Karatsuba(addPoly(a0, a1), addPoly(b0, b1), cut)
	c := make([]int, 2*n-1)
	for i, v := range z0 { // z0 + (z1 - z0 - z2) B^h + z2 B^2h
		c[i] += v
		c[i+h] -= v
	}
	for i, v := range z2 {
		c[i+2*h] += v
		c[i+h] -= v
	}
	for i, v := range z1 {
		c[i+h] += v
	}
	return c
}

// endregion

// KaratsubaProducts returns the number of digit products that Karatsuba
// makes with cut = 1 on two numbers of n digits.
func KaratsubaProducts(n int) int {
	if n <= 1 {
		return n
	}
	h := n / 2
	return KaratsubaProducts(h) + 2*KaratsubaProducts(n-h)
}

// Carry turns coefficients into digits in base b, and drops the leading
// zeros. The coefficients must not be negative.
func Carry(c []int, b int) []int {
	d := make([]int, 0, len(c)+2)
	carry := 0
	for _, v := range c {
		v += carry
		d = append(d, v%b)
		carry = v / b
	}
	for carry > 0 {
		d = append(d, carry%b)
		carry /= b
	}
	for len(d) > 1 && d[len(d)-1] == 0 {
		d = d[:len(d)-1]
	}
	return d
}

// Mul multiplies two numbers given as digits in base 10^4 with Karatsuba's
// method and the cut 32.
func Mul(x, y []int) []int {
	n := max(len(x), len(y))
	a, b := make([]int, n), make([]int, n)
	copy(a, x)
	copy(b, y)
	return Carry(Karatsuba(a, b, 32), Base)
}

// Digits returns the digits of a decimal string in base 10^w, the least
// significant first, for w = 1 or w = 4.
func Digits(s string, w int) []int {
	var d []int
	for end := len(s); end > 0; end -= w {
		v := 0
		for _, ch := range s[max(0, end-w):end] {
			v = 10*v + int(ch-'0')
		}
		d = append(d, v)
	}
	return d
}

// String writes digits in base 10^w as a decimal string.
func String(d []int, w int) string {
	var sb strings.Builder
	fmt.Fprintf(&sb, "%d", d[len(d)-1])
	for i := len(d) - 2; i >= 0; i-- {
		fmt.Fprintf(&sb, "%0*d", w, d[i])
	}
	return sb.String()
}
