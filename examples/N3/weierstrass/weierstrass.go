// Package weierstrass computes the functions of Weierstrass and Takagi at
// dyadic points, and the largest difference quotient of a function at a
// point over a range of scales, as in N3 Chapter 9
// (alg:baire-difference-quotients).
package weierstrass

import (
	"errors"
	"math"
)

// Dyadic is the number J / 2^M.
type Dyadic struct {
	J int64
	M uint
}

// MaxM is the largest exponent M that the functions accept. It keeps the
// integers of the computations below 2^63.
const MaxM = 50

// Float returns the value of x.
func (x Dyadic) Float() float64 {
	return math.Ldexp(float64(x.J), -int(x.M))
}

// Add returns x + y.
func (x Dyadic) Add(y Dyadic) Dyadic {
	if x.M < y.M {
		x, y = y, x
	}
	return Dyadic{x.J + y.J<<(x.M-y.M), x.M}
}

// Neg returns -x.
func (x Dyadic) Neg() Dyadic {
	return Dyadic{-x.J, x.M}
}

// mod returns the remainder of r on division by n, in [0, n).
func mod(r, n int64) int64 {
	r %= n
	if r < 0 {
		r += n
	}
	return r
}

// ErrDomain reports arguments outside the range of a function.
var ErrDomain = errors.New("weierstrass: argument out of range")

// Weierstrass returns the sum of the terms a^k cos(b^k pi x) for k < n,
// where n is the least number with a^n / (1 - a) <= tol, and the bound
// a^n / (1 - a) on the rest of the series. It needs 0 < a < 1, an integer
// b with 2 <= b <= 4096, and x.M <= MaxM. The number b^k x is reduced
// modulo 2 exactly, in integers, so the terms keep their accuracy for
// large k.
func Weierstrass(a float64, b int64, x Dyadic, tol float64) (sum, tail float64, err error) {
	if !(a > 0 && a < 1) || b < 2 || b > 4096 || x.M > MaxM || !(tol > 0) {
		return 0, 0, ErrDomain
	}
	// region terms
	n := int64(1) << (x.M + 1) // b^k x = r / 2^M modulo 2
	r := mod(x.J, n)
	ak := 1.0
	tail = 1 / (1 - a)
	for tail > tol {
		sum += ak * math.Cos(math.Pi*math.Ldexp(float64(r), -int(x.M)))
		ak *= a
		tail = ak / (1 - a)
		r = mod(r*b, n)
	}
	// endregion
	return sum, tail, nil
}

// Takagi returns Takagi's function T(x), the sum of s(2^k x) / 2^k over
// k >= 0, where s(t) is the distance from t to the nearest integer. For
// x = J / 2^M the terms with k >= M vanish, and each other term is an
// integer over 2^M, so the result is exact when the sum is below 2^53.
func Takagi(x Dyadic) (float64, error) {
	if x.M > MaxM {
		return 0, ErrDomain
	}
	var s int64
	for k := uint(0); k < x.M; k++ {
		q := int64(1) << (x.M - k) // 2^k x = J / q
		r := mod(x.J, q)
		s += min(r, q-r)
	}
	return math.Ldexp(float64(s), -int(x.M)), nil
}

// Func is a function of a dyadic point. It returns the value and a bound on
// its error.
type Func func(x Dyadic) (v, e float64, err error)

// WeierstrassFunc returns Weierstrass's function with the constants a and b,
// computed with the tail bound tol.
func WeierstrassFunc(a float64, b int64, tol float64) Func {
	return func(x Dyadic) (float64, float64, error) {
		return Weierstrass(a, b, x, tol)
	}
}

// TakagiFunc returns Takagi's function, computed exactly.
func TakagiFunc() Func {
	return func(x Dyadic) (float64, float64, error) {
		v, err := Takagi(x)
		return v, 0, err
	}
}

// MaxQuotient returns the largest of |f(x + h) - f(x)| / h and
// |f(x - h) - f(x)| / h over the steps h = i / 2^(k+4) with i = 8, ..., 16,
// so that 2^-(k+1) <= h <= 2^-k, and a bound on the error of that largest
// quotient that comes from the errors of the values of f.
func MaxQuotient(f Func, x Dyadic, k uint) (q, e float64, err error) {
	if k+4 > MaxM {
		return 0, 0, ErrDomain
	}
	fx, ex, err := f(x)
	if err != nil {
		return 0, 0, err
	}
	// region quotients
	for i := int64(8); i <= 16; i++ {
		h := Dyadic{i, k + 4}
		for _, y := range []Dyadic{x.Add(h), x.Add(h.Neg())} {
			fy, ey, err := f(y)
			if err != nil {
				return 0, 0, err
			}
			hf := h.Float()
			if d := math.Abs(fy-fx) / hf; d > q {
				q = d
			}
			e = max(e, (ex+ey)/hf)
		}
	}
	// endregion
	return q, e, nil
}

// Quotients returns MaxQuotient for k = k0, ..., k1, with the error bounds.
func Quotients(f Func, x Dyadic, k0, k1 uint) (qs, es []float64, err error) {
	for k := k0; k <= k1; k++ {
		q, e, err := MaxQuotient(f, x, k)
		if err != nil {
			return nil, nil, err
		}
		qs = append(qs, q)
		es = append(es, e)
	}
	return qs, es, nil
}

// Slope returns the slope of the least squares line through the points
// (k, log2 q_k) for k = k0, k0 + 1, ...: the rate at which the quotients
// grow, in powers of 2 per halving of the scale.
func Slope(qs []float64, k0 uint) float64 {
	var sx, sy, sxx, sxy float64
	n := float64(len(qs))
	for i, q := range qs {
		x := float64(k0) + float64(i)
		y := math.Log2(q)
		sx += x
		sy += y
		sxx += x * x
		sxy += x * y
	}
	return (n*sxy - sx*sy) / (n*sxx - sx*sx)
}
