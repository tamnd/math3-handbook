// Package series holds truncated formal power series with rational
// coefficients, for the generating functions of D2. Chapter 7 builds it for
// the symbolic method; Chapters 8, 10, 11 and 12 use it for exponential
// generating functions, cycle indices and asymptotics.
//
// A Series of length n stands for a_0 + a_1 x + ... + a_{n-1} x^{n-1}, the
// series known modulo x^n. The functions return series of the length of
// their arguments, or of the shorter one.
package series

import (
	"fmt"
	"math/big"
)

// Series is a power series known up to x^(len-1).
type Series []*big.Rat

// Zero returns the series 0 of length n.
func Zero(n int) Series {
	s := make(Series, n)
	for i := range s {
		s[i] = new(big.Rat)
	}
	return s
}

// FromInts returns the series with the coefficients c, padded with zeros to
// the length n.
func FromInts(n int, c ...int64) Series {
	s := Zero(n)
	for i, x := range c {
		if i < n {
			s[i].SetInt64(x)
		}
	}
	return s
}

// FromBig returns the series with the integer coefficients c.
func FromBig(c []*big.Int) Series {
	s := Zero(len(c))
	for i, x := range c {
		s[i].SetInt(x)
	}
	return s
}

// One returns 1, and X returns x, as series of length n.
func One(n int) Series { return FromInts(n, 1) }
func X(n int) Series   { return FromInts(n, 0, 1) }

func minLen(a, b Series) int { return min(len(a), len(b)) }

// Add returns a + b.
func Add(a, b Series) Series {
	s := Zero(minLen(a, b))
	for i := range s {
		s[i].Add(a[i], b[i])
	}
	return s
}

// Sub returns a - b.
func Sub(a, b Series) Series {
	s := Zero(minLen(a, b))
	for i := range s {
		s[i].Sub(a[i], b[i])
	}
	return s
}

// Scale returns c a.
func Scale(c *big.Rat, a Series) Series {
	s := Zero(len(a))
	for i := range s {
		s[i].Mul(c, a[i])
	}
	return s
}

// Mul returns the product a b, by the Cauchy product of D1.
func Mul(a, b Series) Series {
	s := Zero(minLen(a, b))
	t := new(big.Rat)
	for n := range s {
		for k := 0; k <= n; k++ {
			if a[k].Sign() != 0 && b[n-k].Sign() != 0 {
				s[n].Add(s[n], t.Mul(a[k], b[n-k]))
			}
		}
	}
	return s
}

// Inv returns 1/a; the constant term of a must not be 0. The coefficients
// come from a_0 b_n + a_1 b_{n-1} + ... + a_n b_0 = [n = 0].
func Inv(a Series) Series {
	if a[0].Sign() == 0 {
		panic("series: Inv of a series with constant term 0")
	}
	b := Zero(len(a))
	b[0].Inv(a[0])
	t := new(big.Rat)
	for n := 1; n < len(a); n++ {
		for k := 1; k <= n; k++ {
			b[n].Sub(b[n], t.Mul(a[k], b[n-k]))
		}
		b[n].Mul(b[n], b[0])
	}
	return b
}

// Quo returns a/b; the constant term of b must not be 0.
func Quo(a, b Series) Series { return Mul(a, Inv(b)) }

// Deriv returns the derivative a', one term shorter than a.
func Deriv(a Series) Series {
	if len(a) == 0 {
		return a
	}
	s := Zero(len(a) - 1)
	for i := range s {
		s[i].Mul(a[i+1], new(big.Rat).SetInt64(int64(i+1)))
	}
	return s
}

// Integral returns the series with the constant term 0 whose derivative is
// a, one term longer than a.
func Integral(a Series) Series {
	s := Zero(len(a) + 1)
	for i := range a {
		s[i+1].Quo(a[i], new(big.Rat).SetInt64(int64(i+1)))
	}
	return s
}

// Exp returns exp(a); the constant term of a must be 0. With e = exp(a) we
// have e' = a' e, so n e_n = sum over k from 1 to n of k a_k e_{n-k}.
func Exp(a Series) Series {
	if a[0].Sign() != 0 {
		panic("series: Exp of a series with a constant term")
	}
	e := Zero(len(a))
	e[0].SetInt64(1)
	t := new(big.Rat)
	for n := 1; n < len(a); n++ {
		for k := 1; k <= n; k++ {
			t.Mul(a[k], e[n-k])
			e[n].Add(e[n], t.Mul(t, new(big.Rat).SetInt64(int64(k))))
		}
		e[n].Quo(e[n], new(big.Rat).SetInt64(int64(n)))
	}
	return e
}

// Log returns log(a); the constant term of a must be 1. It is the integral
// of a'/a with the constant term 0.
func Log(a Series) Series {
	if a[0].Cmp(big.NewRat(1, 1)) != 0 {
		panic("series: Log of a series whose constant term is not 1")
	}
	return Integral(Quo(Deriv(a), a[:len(a)-1]))
}

// Compose returns a(b); the constant term of b must be 0. It uses Horner's
// rule, a_0 + b (a_1 + b (a_2 + ...)).
func Compose(a, b Series) Series {
	if b[0].Sign() != 0 {
		panic("series: Compose with a series that has a constant term")
	}
	n := minLen(a, b)
	s := Zero(n)
	for i := n - 1; i >= 0; i-- {
		s = Mul(s, b[:n])
		s[0].Add(s[0], a[i])
	}
	return s
}

// Substitute returns a(x^k), the series a with x replaced by x^k.
func Substitute(a Series, k int) Series {
	s := Zero(len(a))
	for i := 0; i*k < len(a); i++ {
		s[i*k].Set(a[i])
	}
	return s
}

// Ints returns the coefficients as integers, and false if one of them is not
// an integer.
func (a Series) Ints() ([]*big.Int, bool) {
	out := make([]*big.Int, len(a))
	for i, x := range a {
		if !x.IsInt() {
			return nil, false
		}
		out[i] = new(big.Int).Set(x.Num())
	}
	return out, true
}

// String writes the first terms, as 1 + 2x + 3x^2 + O(x^3).
func (a Series) String() string {
	s := ""
	for i, c := range a {
		if c.Sign() == 0 {
			continue
		}
		term := c.RatString()
		if i > 0 && c.Cmp(big.NewRat(1, 1)) == 0 {
			term = ""
		}
		switch i {
		case 0:
		case 1:
			term += "x"
		default:
			term += fmt.Sprintf("x^%d", i)
		}
		if s != "" {
			s += " + "
		}
		s += term
	}
	if s == "" {
		s = "0"
	}
	return s + fmt.Sprintf(" + O(x^%d)", len(a))
}
