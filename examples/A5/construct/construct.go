// Package construct computes with constructible numbers, as in Chapter 3 of
// A5. A number given as a nested expression in rational numbers, the four
// operations and square roots is evaluated, and the square roots it needs are
// listed in the order of a tower of quadratic extensions, which bounds its
// degree over Q by a power of 2. The package also tests which regular
// polygons can be constructed, by Euler's phi function and by the Fermat
// primes.
package construct

import (
	"fmt"
	"math"
	"math/big"
	"math/cmplx"
)

// Expr is an expression built from rational numbers by the four operations
// and square roots.
type Expr interface {
	// Eval returns the value as a complex number. A square root of a
	// negative or complex number is the principal one.
	Eval() complex128
	// String returns the expression in the usual notation.
	String() string
}

// Num is a rational constant.
type Num struct{ R *big.Rat }

// Bin is a sum, difference, product or quotient; Op is one of + - * /.
type Bin struct {
	Op   byte
	L, R Expr
}

// Sqrt is the square root of an expression.
type Sqrt struct{ X Expr }

// N returns the integer constant a.
func N(a int64) Num { return Num{big.NewRat(a, 1)} }

// Q returns the rational constant a/b.
func Q(a, b int64) Num { return Num{big.NewRat(a, b)} }

func Add(l, r Expr) Bin { return Bin{'+', l, r} }
func Sub(l, r Expr) Bin { return Bin{'-', l, r} }
func Mul(l, r Expr) Bin { return Bin{'*', l, r} }
func Div(l, r Expr) Bin { return Bin{'/', l, r} }

func (n Num) Eval() complex128 {
	f, _ := n.R.Float64()
	return complex(f, 0)
}

func (n Num) String() string { return n.R.RatString() }

func (b Bin) Eval() complex128 {
	l, r := b.L.Eval(), b.R.Eval()
	switch b.Op {
	case '+':
		return l + r
	case '-':
		return l - r
	case '*':
		return l * r
	case '/':
		return l / r
	}
	panic(fmt.Sprintf("construct: unknown operation %q", b.Op))
}

func (b Bin) String() string {
	return "(" + b.L.String() + " " + string(b.Op) + " " + b.R.String() + ")"
}

func (s Sqrt) Eval() complex128 { return cmplx.Sqrt(s.X.Eval()) }

func (s Sqrt) String() string { return "sqrt" + "(" + s.X.String() + ")" }

// rationalSquareRoot reports whether the rational number q is the square of
// a rational number.
func rationalSquareRoot(q *big.Rat) bool {
	if q.Sign() < 0 {
		return false
	}
	for _, z := range []*big.Int{q.Num(), q.Denom()} {
		s := new(big.Int).Sqrt(z)
		if new(big.Int).Mul(s, s).Cmp(z) != 0 {
			return false
		}
	}
	return true
}

// region tower
// Tower lists the radicands of the square roots that e needs, inner ones
// first, so that the i-th square root lies in the field generated over Q by
// the ones before it. A radicand that is the square of a rational number
// needs no step, and a radicand met twice is listed once. The degree of e
// over Q divides 2^k, where k is the length of the list.
func Tower(e Expr) []string {
	var out []string
	seen := map[string]bool{}
	var walk func(Expr)
	walk = func(e Expr) {
		switch x := e.(type) {
		case Bin:
			walk(x.L)
			walk(x.R)
		case Sqrt:
			walk(x.X)
			if n, ok := x.X.(Num); ok && rationalSquareRoot(n.R) {
				return
			}
			if s := x.X.String(); !seen[s] {
				seen[s] = true
				out = append(out, s)
			}
		}
	}
	walk(e)
	return out
}

// DegreeBound returns 2^k for the k steps of Tower(e).
func DegreeBound(e Expr) int { return 1 << len(Tower(e)) }

// endregion tower

// Phi is Euler's phi function: the number of k in 1..n coprime to n.
func Phi(n int) int {
	r := n
	for p := 2; p*p <= n; p++ {
		if n%p == 0 {
			for n%p == 0 {
				n /= p
			}
			r -= r / p
		}
	}
	if n > 1 {
		r -= r / n
	}
	return r
}

// PowerOfTwo reports whether n is 1, 2, 4, 8, ...
func PowerOfTwo(n int) bool { return n > 0 && n&(n-1) == 0 }

// FermatPrime reports whether p is a prime of the form 2^m + 1. Then m is
// itself a power of 2, and p is one of 3, 5, 17, 257, 65537 if p < 2^32.
func FermatPrime(p int) bool {
	if p < 3 || !PowerOfTwo(p-1) {
		return false
	}
	for d := 2; d*d <= p; d++ {
		if p%d == 0 {
			return false
		}
	}
	return true
}

// region polygon
// Constructible reports whether the regular n-gon passes the test of
// Gauss: n is a power of 2 times a product of distinct Fermat primes.
func Constructible(n int) bool {
	if n < 3 {
		return false
	}
	for n%2 == 0 {
		n /= 2
	}
	for p := 3; n > 1; p += 2 {
		if n%p != 0 {
			continue
		}
		n /= p
		if n%p == 0 || !FermatPrime(p) {
			return false
		}
	}
	return true
}

// endregion polygon

// Cos2PiOver returns 2cos(2 pi k/n), the number whose degree decides the
// regular n-gon.
func Cos2PiOver(k, n int) float64 { return 2 * math.Cos(2*math.Pi*float64(k)/float64(n)) }
