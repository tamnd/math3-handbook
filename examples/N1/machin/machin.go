// Package machin computes the decimal digits of pi from Machin's formula
// pi/4 = 4 arctan(1/5) - arctan(1/239), for N1, Chapter 15 (alg:machin).
// It works with integers of math/big scaled by S = 10^(n+g), where n is the
// number of digits and g is the number of guard digits, and it proves its own
// result: it returns digits only when the error bound shows that they are
// the digits of pi.
package machin

import (
	"errors"
	"math/big"
)

// ArctanInv returns an integer a and the number of terms k with
// |a - S*arctan(1/m)| < k + 1, for an integer m >= 2 and S > 0.
//
// The loop keeps t = floor(S/m^(2j+1)), since floor(floor(x)/b) = floor(x/b)
// for an integer b >= 1, so each term floor(t/(2j+1)) is the exact term
// S/((2j+1) m^(2j+1)) of the arctan series rounded down, with an error in
// [0, 1). The loop stops when t = 0, that is when S/m^(2k+1) < 1. The terms
// of the series alternate in sign and decrease, so by the alternating series
// test the tail from the term k on is less than 1 in absolute value. The k
// rounding errors and the tail give the bound k + 1.
func ArctanInv(m int64, scale *big.Int) (a *big.Int, k int64) {
	// region arctan
	m2 := big.NewInt(m * m)
	t := new(big.Int).Quo(scale, big.NewInt(m)) // t = floor(S/m)
	a = new(big.Int)
	term := new(big.Int)
	for k = 0; t.Sign() > 0; k++ {
		term.Quo(t, big.NewInt(2*k+1)) // floor(S/((2k+1) m^(2k+1)))
		if k%2 == 0 {
			a.Add(a, term)
		} else {
			a.Sub(a, term)
		}
		t.Quo(t, m2) // t = floor(S/m^(2k+3))
	}
	// endregion
	return a, k
}

// Result is the output of Pi.
type Result struct {
	Digits string // "3" followed by the first n decimal digits of pi
	K5     int64  // number of terms of the series for arctan(1/5)
	K239   int64  // number of terms of the series for arctan(1/239)
	Bound  int64  // E: |P - S*pi| < E, in units of 1/S
}

// ErrUndecided means that the error bound does not decide the last digit;
// more guard digits are needed.
var ErrUndecided = errors.New("machin: the bound does not decide the digits")

// Pi returns floor(10^n * pi) as a decimal string, computed with g guard
// digits. With P = 16 a5 - 4 a239 we have |P - S*pi| < E, where
// E = 16(K5 + 1) + 4(K239 + 1). So 10^n * pi lies strictly between
// (P - E)/10^g and (P + E)/10^g, and when these two numbers have the same
// integer part, it is floor(10^n * pi).
func Pi(n, g int) (Result, error) {
	// region pi
	ten := big.NewInt(10)
	scale := new(big.Int).Exp(ten, big.NewInt(int64(n+g)), nil) // S
	a5, k5 := ArctanInv(5, scale)
	a239, k239 := ArctanInv(239, scale)
	p := new(big.Int).Mul(a5, big.NewInt(16))
	p.Sub(p, new(big.Int).Mul(a239, big.NewInt(4))) // P = 16 a5 - 4 a239
	e := 16*(k5+1) + 4*(k239+1)                     // E
	guard := new(big.Int).Exp(ten, big.NewInt(int64(g)), nil)
	lo := new(big.Int).Sub(p, big.NewInt(e))
	hi := new(big.Int).Add(p, big.NewInt(e))
	lo.Div(lo, guard) // floor((P - E)/10^g)
	hi.Div(hi, guard) // floor((P + E)/10^g)
	if lo.Cmp(hi) != 0 {
		return Result{}, ErrUndecided
	}
	// endregion
	return Result{Digits: lo.String(), K5: k5, K239: k239, Bound: e}, nil
}
