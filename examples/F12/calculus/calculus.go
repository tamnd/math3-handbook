// Package calculus holds the computations of F12, Chapter 8. It counts the changes of sign in
// Descartes' rule and the real roots by a Sturm sequence, follows Newton's method in the form of
// De analysi (a shift of the unknown with exact fractions) and in the modern form, and sums
// Fermat's rectangles over a geometric division. It also gives Wallis's product with the bounds
// of the Arithmetica infinitorum, the letters of Newton's anagram, the division of power series
// for Gregory's tangent and secant, the binomial series, and the numbers of Leibniz's
// transmutation for the circle.
//
// A polynomial is a slice of coefficients with the lowest power first: c[i] is the coefficient
// of x^i.
package calculus

import (
	"math"
	"math/big"
	"strconv"
	"strings"
	"unicode"
)

// SignChanges counts the changes of sign in a list of coefficients. Zero coefficients are
// skipped. The count is the same for the lowest power first and for the highest power first.
func SignChanges(c []float64) int {
	// region signs
	n, last := 0, 0.0
	for _, a := range c {
		if a == 0 {
			continue // a missing term does not count
		}
		if last != 0 && (a > 0) != (last > 0) {
			n++ // + then -, or - then +
		}
		last = a
	}
	return n
	// endregion
}

// Reflect returns the coefficients of f(-x): the odd powers change sign.
func Reflect(c []float64) []float64 {
	out := make([]float64, len(c))
	for i, a := range c {
		if i%2 == 1 {
			out[i] = -a
		} else {
			out[i] = a
		}
	}
	return out
}

// Rats turns integers into exact fractions.
func Rats(c ...int64) []*big.Rat {
	out := make([]*big.Rat, len(c))
	for i, a := range c {
		out[i] = big.NewRat(a, 1)
	}
	return out
}

// trim removes zero coefficients at the top.
func trim(c []*big.Rat) []*big.Rat {
	n := len(c)
	for n > 0 && c[n-1].Sign() == 0 {
		n--
	}
	return c[:n]
}

// Derivative returns the coefficients of f'.
func Derivative(c []*big.Rat) []*big.Rat {
	if len(c) <= 1 {
		return nil
	}
	out := make([]*big.Rat, len(c)-1)
	for i := 1; i < len(c); i++ {
		out[i-1] = new(big.Rat).Mul(big.NewRat(int64(i), 1), c[i])
	}
	return out
}

// rem returns the remainder of a on division by b, with b not zero.
func rem(a, b []*big.Rat) []*big.Rat {
	r := make([]*big.Rat, len(a))
	for i := range a {
		r[i] = new(big.Rat).Set(a[i])
	}
	r = trim(r)
	b = trim(b)
	lead := b[len(b)-1]
	for len(r) >= len(b) {
		k := new(big.Rat).Quo(r[len(r)-1], lead)
		shift := len(r) - len(b)
		for i := range b {
			r[shift+i].Sub(r[shift+i], new(big.Rat).Mul(k, b[i]))
		}
		r = trim(r[:len(r)-1])
	}
	return r
}

// Eval returns f(x) with exact fractions, by Horner's rule.
func Eval(c []*big.Rat, x *big.Rat) *big.Rat {
	v := new(big.Rat)
	for i := len(c) - 1; i >= 0; i-- {
		v.Mul(v, x)
		v.Add(v, c[i])
	}
	return v
}

// Sturm returns the Sturm sequence f, f', -rem(f, f'), ... of a polynomial.
func Sturm(c []*big.Rat) [][]*big.Rat {
	seq := [][]*big.Rat{trim(c), trim(Derivative(c))}
	for len(seq[len(seq)-1]) > 0 {
		r := rem(seq[len(seq)-2], seq[len(seq)-1])
		for _, a := range r {
			a.Neg(a)
		}
		if len(r) == 0 {
			break
		}
		seq = append(seq, r)
	}
	return seq
}

// changesAt counts the changes of sign of the Sturm sequence at x.
func changesAt(seq [][]*big.Rat, x *big.Rat) int {
	var vals []float64
	for _, p := range seq {
		vals = append(vals, float64(Eval(p, x).Sign()))
	}
	return SignChanges(vals)
}

// SturmCount returns the number of distinct real roots of f in the interval (a, b], by the
// theorem of Sturm: the changes of sign of the Sturm sequence at a minus those at b.
func SturmCount(c []*big.Rat, a, b *big.Rat) int {
	seq := Sturm(c)
	return changesAt(seq, a) - changesAt(seq, b)
}

// RootBound returns 1 + max |c_i / c_n|, a number larger than every root in absolute value
// (Cauchy's bound).
func RootBound(c []*big.Rat) *big.Rat {
	c = trim(c)
	n := len(c) - 1
	m := new(big.Rat)
	for i := 0; i < n; i++ {
		q := new(big.Rat).Quo(c[i], c[n])
		q.Abs(q)
		if q.Cmp(m) > 0 {
			m = q
		}
	}
	return m.Add(m, big.NewRat(1, 1))
}

// PositiveRoots returns the number of distinct positive roots of f, by SturmCount on (0, B].
func PositiveRoots(c []*big.Rat) int {
	return SturmCount(c, new(big.Rat), RootBound(c))
}

// Floats turns exact coefficients into floats for SignChanges.
func Floats(c []*big.Rat) []float64 {
	out := make([]float64, len(c))
	for i, a := range c {
		out[i], _ = a.Float64()
	}
	return out
}

// Shift returns the coefficients of f(h + p) as a polynomial in p, by repeated synthetic
// division. The arithmetic is exact.
func Shift(c []*big.Rat, h *big.Rat) []*big.Rat {
	a := make([]*big.Rat, len(c))
	for i := range c {
		a[i] = new(big.Rat).Set(c[i])
	}
	// region shift
	n := len(a) - 1
	for i := 0; i < n; i++ {
		for j := n - 1; j >= i; j-- {
			t := new(big.Rat).Mul(h, a[j+1])
			a[j].Add(a[j], t) // a[j] = a[j] + h a[j+1]
		}
	}
	return a // a[k] is the coefficient of p^k in f(h + p)
	// endregion
}

// Truncate keeps the terms of degree at most d.
func Truncate(c []*big.Rat, d int) []*big.Rat {
	if len(c) > d+1 {
		return c[:d+1]
	}
	return c
}

// RoundSig rounds x to s significant digits.
func RoundSig(x *big.Rat, s int) *big.Rat {
	f, _ := x.Float64()
	r, _ := new(big.Rat).SetString(strconv.FormatFloat(f, 'e', s-1, 64))
	return r
}

// NewtonTable follows the table of De analysi. At stage i the polynomial is cut to degree
// keep[i] and shifted by the last guess g. The new correction is -a0/a1, rounded to sig[i]
// significant digits: Newton keeps only the linear part. It returns the corrections and the sum
// y0 + p + q + r + ... of the guesses.
func NewtonTable(c []*big.Rat, y0 *big.Rat, keep, sig []int) (polys [][]*big.Rat, corr []*big.Rat, root *big.Rat) {
	g := y0
	root = new(big.Rat).Set(y0)
	for i := range keep {
		// region newton1669
		c = Shift(Truncate(c, keep[i]), g) // put y = g + p
		d := new(big.Rat).Quo(c[0], c[1])  // the linear part a0 + a1 p = 0
		d.Neg(d)                           // gives p = -a0/a1
		d = RoundSig(d, sig[i])            // Newton keeps a few digits
		root.Add(root, d)
		g = d
		// endregion
		polys = append(polys, c)
		corr = append(corr, d)
	}
	return polys, corr, root
}

// Newton returns the iterates x, x - f(x)/f'(x), ... of the modern Newton method.
func Newton(f, df func(float64) float64, x float64, n int) []float64 {
	// region newton
	xs := []float64{x}
	for i := 0; i < n; i++ {
		x -= f(x) / df(x) // the tangent at x meets the axis here
		xs = append(xs, x)
	}
	return xs
	// endregion
}

// PowerSumRatio returns (1^k + 2^k + ... + n^k) / n^(k+1) as an exact fraction.
func PowerSumRatio(n, k int64) *big.Rat {
	s := new(big.Int)
	for i := int64(1); i <= n; i++ {
		s.Add(s, new(big.Int).Exp(big.NewInt(i), big.NewInt(k), nil))
	}
	d := new(big.Int).Exp(big.NewInt(n), big.NewInt(k+1), nil)
	return new(big.Rat).SetFrac(s, d)
}

// FermatRectangles adds the first m rectangles under y = x^k over the points a, ar, ar^2, ...
// of Fermat's geometric division of [0, a]. Each rectangle has the height of its right end.
func FermatRectangles(k, a, r float64, m int) float64 {
	// region fermat
	sum, x := 0.0, a
	for j := 0; j < m; j++ {
		w := x - r*x              // the width x - rx of the strip [rx, x]
		sum += w * math.Pow(x, k) // the height x^k at its right end
		x *= r                    // the next point to the left
	}
	return sum
	// endregion
}

// FermatSum returns the sum of all the rectangles, a^(k+1) (1 - r) / (1 - r^(k+1)), for k > -1
// and 0 < r < 1.
func FermatSum(k, a, r float64) float64 {
	return math.Pow(a, k+1) * (1 - r) / (1 - math.Pow(r, k+1))
}

// WallisPartial returns the product of (2k)^2 / ((2k - 1)(2k + 1)) for k = 1, ..., n.
func WallisPartial(n int) float64 {
	// region wallis
	p := 1.0
	for k := 1; k <= n; k++ {
		e := float64(2 * k)
		p *= e * e / ((e - 1) * (e + 1)) // (2k)^2 / ((2k - 1)(2k + 1))
	}
	return p
	// endregion
}

// WallisBounds returns Wallis's bounds of Prop. 191 for the square to the circle, 4/pi. With
// P = 3*3*5*5*...*(2n+1)*(2n+1) / (2*4*4*6*6*...*(2n)*(2n)*(2n+2)), the number 4/pi lies
// between P*sqrt(1 + 1/(2n+2)) and P*sqrt(1 + 1/(2n+1)).
func WallisBounds(n int) (lo, hi float64) {
	p := 1.0
	for k := 1; k <= n; k++ {
		o, e := float64(2*k+1), float64(2*k)
		p *= o * o / (e * (e + 2))
	}
	m := float64(2*n + 1)
	return p * math.Sqrt(1+1/(m+1)), p * math.Sqrt(1+1/m)
}

// Letters counts the letters of a Latin sentence as Newton did: u and v are one letter, j and
// i are one letter, and æ is one letter of its own. Other signs are skipped.
func Letters(s string) map[rune]int {
	// region letters
	count := map[rune]int{}
	for _, r := range strings.ToLower(s) {
		switch {
		case r == 'u':
			r = 'v' // the print has one letter for u and v
		case r == 'j':
			r = 'i'
		case r != 'æ' && !unicode.IsLetter(r):
			continue
		}
		count[r]++
	}
	return count
	// endregion
}

// ParseAnagram reads a string such as "6accdæ13eff": a number gives the count of the letter
// after it, and a letter with no number counts once.
func ParseAnagram(s string) map[rune]int {
	count := map[rune]int{}
	n := 0
	for _, r := range s {
		if unicode.IsDigit(r) {
			n = 10*n + int(r-'0')
			continue
		}
		if n == 0 {
			n = 1
		}
		count[r] += n
		n = 0
	}
	return count
}

// DivSeries returns the first n coefficients of c = a/b for power series with b[0] not zero,
// from a = b c term by term. Missing coefficients of a and b are 0.
func DivSeries(a, b []*big.Rat, n int) []*big.Rat {
	at := func(s []*big.Rat, i int) *big.Rat {
		if i < len(s) {
			return s[i]
		}
		return new(big.Rat)
	}
	c := make([]*big.Rat, n)
	for k := 0; k < n; k++ {
		// region divide
		t := new(big.Rat).Set(at(a, k)) // a_k = b_0 c_k + b_1 c_(k-1) + ... + b_k c_0
		for j := 1; j <= k; j++ {
			t.Sub(t, new(big.Rat).Mul(at(b, j), c[k-j]))
		}
		c[k] = t.Quo(t, b[0]) // c_k = (a_k - b_1 c_(k-1) - ... - b_k c_0) / b_0
		// endregion
	}
	return c
}

// SinCos returns the first n coefficients of the series of sin x and of cos x.
func SinCos(n int) (sin, cos []*big.Rat) {
	fact := big.NewInt(1)
	for k := 0; k < n; k++ {
		if k > 0 {
			fact.Mul(fact, big.NewInt(int64(k)))
		}
		v := new(big.Rat).SetFrac(big.NewInt(1), new(big.Int).Set(fact))
		z := new(big.Rat)
		if k%4 == 2 || k%4 == 3 {
			v.Neg(v)
		}
		if k%2 == 0 {
			cos, sin = append(cos, v), append(sin, z)
		} else {
			cos, sin = append(cos, z), append(sin, v)
		}
	}
	return sin, cos
}

// Binomial returns the first n coefficients of (1 + x)^alpha: alpha (alpha - 1) ... / k!.
func Binomial(alpha *big.Rat, n int) []*big.Rat {
	out := []*big.Rat{big.NewRat(1, 1)}
	for k := 1; k < n; k++ {
		t := new(big.Rat).Sub(alpha, big.NewRat(int64(k-1), 1))
		t.Mul(t, out[k-1])
		t.Quo(t, big.NewRat(int64(k), 1))
		out = append(out, t)
	}
	return out
}

// Arctan returns the partial sum x - x^3/3 + x^5/5 - ... with n terms.
func Arctan(x float64, n int) float64 {
	s, p := 0.0, x
	for k := 0; k < n; k++ {
		s += p / float64(2*k+1)
		p *= -x * x
	}
	return s
}

// NewtonEighths returns the partial sum of 1 - 1/7 + 1/9 - 1/15 + 1/17 - ..., with n pairs
// 1/(8k+1) - 1/(8k+7). Newton's letter of 1676 says that the whole sum is to 1 - 1/3 + 1/5 - ...
// as 1 + sqrt(2) is to 2.
func NewtonEighths(n int) float64 {
	s := 0.0
	for k := 0; k < n; k++ {
		s += 1/float64(8*k+1) - 1/float64(8*k+7)
	}
	return s
}

// PiMachin returns pi to prec bits from Machin's formula pi = 16 arctan(1/5) - 4 arctan(1/239).
func PiMachin(prec uint) *big.Float {
	atanInv := func(m int64) *big.Float {
		x := new(big.Float).SetPrec(prec).Quo(big.NewFloat(1).SetPrec(prec), new(big.Float).SetPrec(prec).SetInt64(m))
		x2 := new(big.Float).SetPrec(prec).Mul(x, x)
		sum := new(big.Float).SetPrec(prec)
		term := new(big.Float).SetPrec(prec).Set(x)
		eps := new(big.Float).SetPrec(prec).SetMantExp(big.NewFloat(1), -int(prec)-8)
		for k := int64(0); ; k++ {
			t := new(big.Float).SetPrec(prec).Quo(term, new(big.Float).SetPrec(prec).SetInt64(2*k+1))
			if k%2 == 0 {
				sum.Add(sum, t)
			} else {
				sum.Sub(sum, t)
			}
			if t.Cmp(eps) < 0 {
				return sum
			}
			term.Mul(term, x2)
		}
	}
	a := new(big.Float).SetPrec(prec).Mul(big.NewFloat(16).SetPrec(prec), atanInv(5))
	b := new(big.Float).SetPrec(prec).Mul(big.NewFloat(4).SetPrec(prec), atanInv(239))
	return a.Sub(a, b)
}

// Midpoint integrates f over [a, b] by the midpoint rule with n strips.
func Midpoint(f func(float64) float64, a, b float64, n int) float64 {
	h, s := (b-a)/float64(n), 0.0
	for i := 0; i < n; i++ {
		s += f(a + (float64(i)+0.5)*h)
	}
	return s * h
}

// CircleTransmutation returns the two sides of Leibniz's transmutation for the circle
// y^2 = 2x - x^2 on [0, 1]: the area under y, and 1/2 [xy] + 1/2 times the area under
// z = y - x y' = x / y. With x = 2z^2 / (1 + z^2) the second area is 1 minus the integral of
// 2z^2 / (1 + z^2) over [0, 1]; this form avoids the infinite slope at x = 0.
func CircleTransmutation(n int) (area, right float64) {
	y := func(x float64) float64 { return math.Sqrt(2*x - x*x) }
	area = Midpoint(y, 0, 1, n)
	zArea := 1 - Midpoint(func(z float64) float64 { return 2 * z * z / (1 + z*z) }, 0, 1, n)
	return area, 0.5*1*y(1) + 0.5*zArea
}

// ProductByParallel places Descartes' figure on a line: B at 0, A at -1 (so AB is the unit),
// D at -bd, and C on a ray from B at the angle theta with BC = bc. The parallel to AC through D
// meets the ray at E. It returns BE, which is bd * bc.
func ProductByParallel(bd, bc, theta float64) float64 {
	cx, cy := bc*math.Cos(theta), bc*math.Sin(theta) // C on the ray from B
	ax, dx := -1.0, -bd                              // A and D on the line
	ux, uy := cx-ax, cy                              // the direction of AC
	// Solve t C - s (C - A) = D: E = t C is on the ray and on the parallel through D.
	det := cx*(-uy) + ux*cy
	t := dx * (-uy) / det
	return math.Hypot(t*cx, t*cy)
}
