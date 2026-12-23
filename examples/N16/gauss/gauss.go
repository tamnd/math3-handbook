// Package gauss computes the examples of N16 Chapter 6: the digits of
// continued fractions that an interval of numbers has in common, their
// statistics, and the law of the iterates of the Gauss map.
package gauss

import (
	"math"
	"math/big"
)

// region digits

// Digits returns the digits that all irrational x with a/d < x < (a+1)/d have
// in common, for 0 <= a < d.
func Digits(a, d *big.Int) []int64 {
	one := big.NewInt(1)
	u, v := new(big.Int).Set(a), new(big.Int).Set(d) // lower end u/v
	w, z := new(big.Int).Add(a, one), new(big.Int).Set(d)
	var out []int64
	for u.Sign() > 0 {
		k := new(big.Int).Div(z, w)
		l := new(big.Int).Sub(v, one)
		if l.Div(l, u); k.Cmp(l) != 0 {
			break
		}
		out = append(out, k.Int64())
		z.Sub(z, new(big.Int).Mul(k, w)) // 1/(w/z) - k = z/w
		v.Sub(v, new(big.Int).Mul(k, u)) // 1/(u/v) - k = v/u
		u, v, w, z = z, w, v, u
	}
	return out
}

// endregion

// Pow10 returns 10^n.
func Pow10(n int) *big.Int {
	return new(big.Int).Exp(big.NewInt(10), big.NewInt(int64(n)), nil)
}

// arccot returns one * arctan(1/k), rounded down in each term.
func arccot(k int64, one *big.Int) *big.Int {
	t := new(big.Int).Div(one, big.NewInt(k))
	sum := new(big.Int).Set(t)
	k2 := big.NewInt(k * k)
	for n := int64(3); t.Sign() > 0; n += 2 {
		t.Div(t, k2)
		s := new(big.Int).Div(t, big.NewInt(n))
		if n%4 == 3 {
			sum.Sub(sum, s)
		} else {
			sum.Add(sum, s)
		}
	}
	return sum
}

// PiFraction returns the first n decimals of pi after the point as an integer.
// It uses Machin's formula with 20 more decimals.
func PiFraction(n int) *big.Int {
	one := Pow10(n + 20)
	p := arccot(5, one)
	p.Mul(p, big.NewInt(4))
	p.Sub(p, arccot(239, one))
	p.Mul(p, big.NewInt(4))
	p.Sub(p, new(big.Int).Mul(big.NewInt(3), one))
	return p.Div(p, Pow10(20))
}

// CubeRootFraction returns the first n decimals of the cube root of 2 after
// the point as an integer.
func CubeRootFraction(n int) *big.Int {
	a := new(big.Int).Mul(big.NewInt(2), Pow10(3*n))
	x := new(big.Int).Mul(big.NewInt(2), Pow10(n))
	for {
		// Newton's method from above for x^3 = a in integers
		y := new(big.Int).Div(a, new(big.Int).Mul(x, x))
		y.Add(y, x)
		y.Add(y, x)
		y.Div(y, big.NewInt(3))
		if y.Cmp(x) >= 0 {
			return x.Sub(x, Pow10(n))
		}
		x = y
	}
}

// EDigits returns the first n digits of the continued fraction of e - 2.
func EDigits(n int) []int64 {
	out := make([]int64, n)
	for i := range out {
		out[i] = 1
		if i%3 == 1 {
			out[i] = int64(2 * (i/3 + 1))
		}
	}
	return out
}

// Stats holds the statistics of a finite list of digits.
type Stats struct {
	Geometric, Harmonic, Arithmetic float64
	LogQ                            float64 // log(q_n) / n
	Max, Place                      int64
}

// Measure computes the means of the digits and log(q_n)/n.
func Measure(a []int64) Stats {
	var s Stats
	var logs, inv, sum, r float64
	for i, k := range a {
		x := float64(k)
		logs += math.Log(x)
		inv += 1 / x
		sum += x
		if i == 0 {
			r = x
		} else {
			r = x + 1/r // q_n / q_{n-1}
		}
		s.LogQ += math.Log(r)
		if k > s.Max {
			s.Max, s.Place = k, int64(i+1)
		}
	}
	n := float64(len(a))
	s.Geometric, s.Harmonic, s.Arithmetic = math.Exp(logs/n), n/inv, sum/n
	s.LogQ /= n
	return s
}

// Share returns the share of the digits with ok(digit).
func Share(a []int64, ok func(int64) bool) float64 {
	n := 0
	for _, k := range a {
		if ok(k) {
			n++
		}
	}
	return float64(n) / float64(len(a))
}

// Freq returns the Gauss measure of the points with the first digit k.
func Freq(k int) float64 {
	return math.Log1p(1/(float64(k)*float64(k+2))) / math.Ln2
}

// Khinchin returns Khinchin's constant from the first n-1 terms of the series
// for its logarithm and an integral for the rest.
func Khinchin(n int) float64 {
	s := 0.0
	for k := n - 1; k > 1; k-- {
		s += math.Log(float64(k)) * Freq(k)
	}
	x := float64(n) - 0.5
	return math.Exp(s + (math.Log(x)+1)/x/math.Ln2)
}

// region law

// Terms is the number of preimages that Next adds one by one.
const Terms = 200

// Next returns the values of the distribution function of Gx on an even grid
// of [0, 1], where f has the values for x on the same grid.
func Next(f []float64) []float64 {
	g := make([]float64, len(f))
	for i := range g {
		x := float64(i) / float64(len(f)-1)
		g[i] = x * at(f, 1/(Terms+0.5+x/2)) // the preimages k > Terms
		for k := 1.0; k <= Terms; k++ {
			g[i] += at(f, 1/k) - at(f, 1/(k+x))
		}
	}
	return g
}

// endregion

// at interpolates f at x with a cubic polynomial through four grid points.
func at(f []float64, x float64) float64 {
	n := len(f) - 1
	i := min(max(int(x*float64(n))-1, 0), n-3)
	t := x*float64(n) - float64(i)
	return -f[i]*(t-1)*(t-2)*(t-3)/6 + f[i+1]*t*(t-2)*(t-3)/2 -
		f[i+2]*t*(t-1)*(t-3)/2 + f[i+3]*t*(t-1)*(t-2)/6
}

// GaussErrors returns the largest differences between the distribution
// functions of G^n x, for a uniform x, and log2(1 + t), for n = 0, ..., last.
func GaussErrors(grid, last int) []float64 {
	f := make([]float64, grid+1)
	for i := range f {
		f[i] = float64(i) / float64(grid)
	}
	var out []float64
	for range last + 1 {
		e := 0.0
		for i, y := range f {
			e = max(e, math.Abs(y-math.Log2(1+float64(i)/float64(grid))))
		}
		out = append(out, e)
		f = Next(f)
	}
	return out
}
