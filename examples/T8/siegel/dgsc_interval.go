package siegel

import "math/big"

const prec = 300 // bits of all endpoints

// Interval is a closed interval that contains the exact value of a number.
type Interval struct{ Lo, Hi *big.Float }

func down() *big.Float { return new(big.Float).SetPrec(prec).SetMode(big.ToNegativeInf) }
func up() *big.Float   { return new(big.Float).SetPrec(prec).SetMode(big.ToPositiveInf) }

// Frac returns an interval that contains p/q.
func Frac(p, q int64) Interval {
	r := big.NewRat(p, q)
	return Interval{down().SetRat(r), up().SetRat(r)}
}

func (x Interval) Add(y Interval) Interval {
	return Interval{down().Add(x.Lo, y.Lo), up().Add(x.Hi, y.Hi)}
}

func (x Interval) Sub(y Interval) Interval {
	return Interval{down().Sub(x.Lo, y.Hi), up().Sub(x.Hi, y.Lo)}
}

func (x Interval) Mul(y Interval) Interval {
	lo, hi := down().Mul(x.Lo, y.Lo), up().Mul(x.Lo, y.Lo)
	for _, p := range [][2]*big.Float{{x.Lo, y.Hi}, {x.Hi, y.Lo}, {x.Hi, y.Hi}} {
		if l := down().Mul(p[0], p[1]); l.Cmp(lo) < 0 {
			lo = l
		}
		if h := up().Mul(p[0], p[1]); h.Cmp(hi) > 0 {
			hi = h
		}
	}
	return Interval{lo, hi}
}

// Quo returns x/y. The interval y must not contain 0.
func (x Interval) Quo(y Interval) Interval {
	one := big.NewFloat(1)
	return x.Mul(Interval{down().Quo(one, y.Hi), up().Quo(one, y.Lo)})
}

// Sign returns 1 or -1 if all numbers of x have this sign, and 0 otherwise.
func (x Interval) Sign() int {
	if x.Lo.Sign() == x.Hi.Sign() {
		return x.Lo.Sign()
	}
	return 0
}

// Digits returns the first n decimals of x without rounding. It is empty if the
// interval is too wide for them.
func (x Interval) Digits(n int) string {
	cut := func(f *big.Float) string {
		s := f.Text('f', n+20)
		return s[:len(s)-20]
	}
	if s := cut(x.Lo); s == cut(x.Hi) {
		return s
	}
	return ""
}

// widen adds the numbers from -e to e to x.
func (x Interval) widen(e *big.Float) Interval {
	return Interval{down().Sub(x.Lo, e), up().Add(x.Hi, e)}
}

// Sqrt returns the square root of the integer n. It checks the endpoints by
// squaring, so the result does not depend on the rounding of the library.
func Sqrt(n int64) Interval {
	e := new(big.Float).SetMantExp(big.NewFloat(1), 40-prec)
	r := new(big.Float).SetPrec(prec).Sqrt(big.NewFloat(float64(n)))
	x := Interval{r, r}.widen(e)
	sq := x.Mul(x)
	if v := big.NewFloat(float64(n)); sq.Lo.Cmp(v) > 0 || sq.Hi.Cmp(v) < 0 {
		panic("siegel: the interval does not contain the root")
	}
	return x
}

// Exp returns e^x for |x| < 1000. For |y| <= 1/2 the terms y^k/k! with k >= n
// have a sum of at most 2|y|^n/n!.
func Exp(x Interval) Interval {
	const halvings, terms = 11, 80
	y := x.Mul(Frac(1, 1<<halvings))
	sum, term := Frac(0, 1), Frac(1, 1)
	for k := range int64(terms) {
		sum = sum.Add(term)
		term = term.Mul(y).Mul(Frac(1, k+1))
	}
	// 80! > 2^390, so the rest is less than 2^(-300).
	sum = sum.widen(new(big.Float).SetMantExp(big.NewFloat(1), -300))
	for range halvings {
		sum = sum.Mul(sum)
	}
	return sum
}

// oddSeries returns the sum of s^k u^(2k+1)/(2k+1) for k >= 0 with s = 1 or -1
// and |u| <= 1/2. The terms with k >= 160 have a sum below 2^(-320).
func oddSeries(u Interval, s int64) Interval {
	sum, power := Frac(0, 1), u
	sq := u.Mul(u).Mul(Frac(s, 1))
	for k := range int64(160) {
		sum = sum.Add(power.Mul(Frac(1, 2*k+1)))
		power = power.Mul(sq)
	}
	return sum.widen(new(big.Float).SetMantExp(big.NewFloat(1), -320))
}

// Log returns log(p/q) for 1/3 <= p/q <= 3, as 2 artanh((p-q)/(p+q)).
func Log(p, q int64) Interval {
	return oddSeries(Frac(p-q, p+q), 1).Mul(Frac(2, 1))
}

// Arctan returns arctan(p/q) for |p/q| <= 1/2.
func Arctan(p, q int64) Interval { return oddSeries(Frac(p, q), -1) }

// Pi returns pi = 16 arctan(1/5) - 4 arctan(1/239), the formula of Machin.
func Pi() Interval {
	return Arctan(1, 5).Mul(Frac(16, 1)).Sub(Arctan(1, 239).Mul(Frac(4, 1)))
}

// Det returns the determinant of a square matrix, with the expansion along the
// first row.
func Det(m [][]Interval) Interval {
	if len(m) == 0 {
		return Frac(1, 1)
	}
	sum := Frac(0, 1)
	for j := range m {
		var minor [][]Interval
		for _, row := range m[1:] {
			minor = append(minor, append(append([]Interval{}, row[:j]...), row[j+1:]...))
		}
		term := m[0][j].Mul(Det(minor))
		if j%2 == 1 {
			term = Frac(0, 1).Sub(term)
		}
		sum = sum.Add(term)
	}
	return sum
}

// FourPoints returns the determinant of the values of 1, x, 2^x, x 2^x at the
// four points zp for p = 0, 1, sqrt 2, 1 + sqrt 2.
func FourPoints(z Interval) Interval {
	root, one := Sqrt(2), Frac(1, 1)
	points := []Interval{Frac(0, 1), one, root, one.Add(root)}
	m := make([][]Interval, 4)
	for _, p := range points {
		x := z.Mul(p)
		y := Exp(x.Mul(Log(2, 1)))
		for i, v := range []Interval{one, x, y, x.Mul(y)} {
			m[i] = append(m[i], v)
		}
	}
	return Det(m)
}
