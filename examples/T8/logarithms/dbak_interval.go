// Package logarithms has the programs of T8 Chapter 6: heights, Mahler
// measures, and the reduction of a first bound for linear forms in logarithms.
package logarithms

import "math/big"

// Prec is the number of binary places of the end points of an interval.
const Prec = 320

// Iv is an interval [Lo, Hi]/2^Prec that contains a real number.
type Iv struct{ Lo, Hi *big.Int }

var one = new(big.Int).Lsh(big.NewInt(1), Prec)

func floorDiv(a, b *big.Int) *big.Int {
	q, r := new(big.Int).QuoRem(a, b, new(big.Int))
	if r.Sign() != 0 && (r.Sign() < 0) != (b.Sign() < 0) {
		q.Sub(q, big.NewInt(1))
	}
	return q
}

func ceilDiv(a, b *big.Int) *big.Int {
	q := floorDiv(new(big.Int).Neg(a), b)
	return q.Neg(q)
}

// Frac is the interval of the fraction p/q with q > 0.
func Frac(p, q int64) Iv {
	n := new(big.Int).Mul(big.NewInt(p), one)
	return Iv{floorDiv(n, big.NewInt(q)), ceilDiv(n, big.NewInt(q))}
}

// Int is the interval of an integer.
func Int(n int64) Iv { return Frac(n, 1) }

// Add returns x + y.
func (x Iv) Add(y Iv) Iv {
	return Iv{new(big.Int).Add(x.Lo, y.Lo), new(big.Int).Add(x.Hi, y.Hi)}
}

// Sub returns x - y.
func (x Iv) Sub(y Iv) Iv {
	return Iv{new(big.Int).Sub(x.Lo, y.Hi), new(big.Int).Sub(x.Hi, y.Lo)}
}

func minmax(v ...*big.Int) (lo, hi *big.Int) {
	lo, hi = v[0], v[0]
	for _, x := range v[1:] {
		if x.Cmp(lo) < 0 {
			lo = x
		}
		if x.Cmp(hi) > 0 {
			hi = x
		}
	}
	return lo, hi
}

// Mul returns x * y.
func (x Iv) Mul(y Iv) Iv {
	p := func(a, b *big.Int) *big.Int { return new(big.Int).Mul(a, b) }
	lo, hi := minmax(p(x.Lo, y.Lo), p(x.Lo, y.Hi), p(x.Hi, y.Lo), p(x.Hi, y.Hi))
	return Iv{floorDiv(lo, one), ceilDiv(hi, one)}
}

// Times returns k * x for an integer k.
func (x Iv) Times(k *big.Int) Iv {
	lo, hi := minmax(new(big.Int).Mul(x.Lo, k), new(big.Int).Mul(x.Hi, k))
	return Iv{lo, hi}
}

// Div returns x / y for a positive y.
func (x Iv) Div(y Iv) Iv {
	if y.Lo.Sign() <= 0 {
		panic("logarithms: the divisor must be positive")
	}
	f := func(a, b *big.Int, g func(a, b *big.Int) *big.Int) *big.Int {
		return g(new(big.Int).Mul(a, one), b)
	}
	lo, _ := minmax(f(x.Lo, y.Lo, floorDiv), f(x.Lo, y.Hi, floorDiv))
	_, hi := minmax(f(x.Hi, y.Lo, ceilDiv), f(x.Hi, y.Hi, ceilDiv))
	return Iv{lo, hi}
}

// Sqrt returns the square root of a positive x.
func (x Iv) Sqrt() Iv {
	lo := new(big.Int).Sqrt(new(big.Int).Mul(x.Lo, one))
	hi := new(big.Int).Sqrt(new(big.Int).Mul(x.Hi, one))
	return Iv{lo, hi.Add(hi, big.NewInt(1))}
}

// atanh returns the inverse hyperbolic tangent of 0 <= t <= 1/3 by its series.
func atanh(t Iv) Iv {
	t2, pow, sum := t.Mul(t), t, t
	for k := int64(3); k <= 2*Prec; k += 2 {
		pow = pow.Mul(t2)
		sum = sum.Add(pow.Mul(Frac(1, k)))
	}
	// The tail is less than t^(2 Prec)/(1 - t^2), and this is less than 2^-Prec.
	return Iv{sum.Lo, new(big.Int).Add(sum.Hi, big.NewInt(1))}
}

var ln2 = func() Iv { a := atanh(Frac(1, 3)); return a.Add(a) }()

func logBound(x *big.Int) Iv {
	k := x.BitLen() - 1 - Prec
	y := new(big.Int).Set(x)
	v := Iv{y, y}
	if k > 0 {
		m := new(big.Int).Lsh(big.NewInt(1), uint(k))
		v = Iv{floorDiv(y, m), ceilDiv(y, m)}
	} else if k < 0 {
		z := new(big.Int).Lsh(y, uint(-k))
		v = Iv{z, z}
	}
	a := atanh(v.Sub(Int(1)).Div(v.Add(Int(1))))
	return a.Add(a).Add(ln2.Times(big.NewInt(int64(k))))
}

// Log returns the natural logarithm of a positive x.
func (x Iv) Log() Iv {
	if x.Lo.Sign() <= 0 {
		panic("logarithms: the logarithm needs a positive number")
	}
	return Iv{logBound(x.Lo).Lo, logBound(x.Hi).Hi}
}

// Positive says that every number of the interval is positive.
func (x Iv) Positive() bool { return x.Lo.Sign() > 0 }

// Less says that every number of x is less than every number of y.
func (x Iv) Less(y Iv) bool { return x.Hi.Cmp(y.Lo) < 0 }

// Float returns the middle as a float64, for printing.
func (x Iv) Float() float64 {
	m := new(big.Int).Add(x.Lo, x.Hi)
	f, _ := new(big.Rat).SetFrac(m, new(big.Int).Lsh(one, 1)).Float64()
	return f
}

// Dist returns the distance from x to the nearest integer.
func Dist(x Iv) Iv {
	two := new(big.Int).Lsh(one, 1)
	mid := new(big.Int).Add(x.Lo, x.Hi)
	k := floorDiv(new(big.Int).Add(mid, one), two) // the integer nearest to the middle
	k.Mul(k, one)
	lo, hi := new(big.Int).Sub(x.Lo, k), new(big.Int).Sub(x.Hi, k)
	if hi.Sign() <= 0 {
		return Iv{hi.Neg(hi), lo.Neg(lo)}
	}
	if lo.Sign() < 0 {
		_, hi = minmax(hi, lo.Neg(lo))
		lo = new(big.Int)
	}
	return Iv{lo, hi}
}
