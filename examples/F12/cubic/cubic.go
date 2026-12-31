// Package cubic holds the computations of F12, Chapter 7. It lists the thirteen compound types of the
// cubic in Chapters XI to XXIII of the Ars magna, applies Cardano's rule for a cube and things equal to
// a number, depresses a cubic with exact rationals, and redoes the root of Fibonacci's Flos cubic in
// sexagesimal digits. It also computes the discriminant of the irreducible case, Bombelli's cube roots
// of complex numbers, Viete's trigonometric roots and Ferrari's resolvent cubic for the problem of
// Colla, together with the value printed on fol. 74r of the Ars magna.
package cubic

import (
	"math"
	"math/big"
	"math/cmplx"
	"strings"
)

// Side tells where a term of a cubic type stands: with the cube, on the other side, or nowhere.
type Side int

// The three places of a term.
const (
	Absent Side = iota
	WithCube
	Opposite
)

// Type is a cubic type with positive coefficients. The cube always stands on the left side; Squares,
// Things and Number tell where the other three terms stand.
type Type struct {
	Squares, Things, Number Side
}

func (t Type) String() string {
	left, right := []string{"cube"}, []string{}
	for _, term := range []struct {
		s    Side
		name string
	}{{t.Squares, "squares"}, {t.Things, "things"}, {t.Number, "number"}} {
		switch term.s {
		case WithCube:
			left = append(left, term.name)
		case Opposite:
			right = append(right, term.name)
		}
	}
	return strings.Join(left, " and ") + " = " + strings.Join(right, " and ")
}

// CompoundTypes lists the cubic types that have a number and at least three terms, so that neither a
// division by x nor a cube root alone solves them. The right side must not be empty.
func CompoundTypes() []Type {
	var out []Type
	for _, n := range []Side{WithCube, Opposite} {
		for s := Absent; s <= Opposite; s++ {
			for th := Absent; th <= Opposite; th++ {
				t := Type{Squares: s, Things: th, Number: n}
				if s == Absent && th == Absent {
					continue // cube = number, or no right side
				}
				if n == WithCube && s != Opposite && th != Opposite {
					continue // the right side is empty
				}
				out = append(out, t)
			}
		}
	}
	return out
}

// Cardano returns the positive root of x^3 + px = q for p, q > 0 by the rule of Chapter XI: cube a
// third of the things, add the square of half the number, take the square root, and form the binomium
// and the apotome. The root is the difference of their cube roots.
func Cardano(p, q float64) float64 {
	// region cardano
	d := math.Sqrt(q*q/4 + p*p*p/27) // square root of (q/2)^2 + (p/3)^3
	u := math.Cbrt(d + q/2)          // cube root of the binomium
	v := math.Cbrt(d - q/2)          // cube root of the apotome
	return u - v                     // u^3 - v^3 = q and uv = p/3
	// endregion
}

// RealRoot returns the real root of y^3 + py + q = 0 when (q/2)^2 + (p/3)^3 >= 0, by Cardano's formula
// with real cube roots.
func RealRoot(p, q float64) float64 {
	d := math.Sqrt(q*q/4 + p*p*p/27)
	return math.Cbrt(-q/2+d) + math.Cbrt(-q/2-d)
}

// Depress returns p and q with y^3 + py + q = 0 for the cubic x^3 + ax^2 + bx + c = 0 and x = y - a/3.
// The arithmetic is exact.
func Depress(a, b, c *big.Rat) (p, q *big.Rat) {
	// region depress
	s := new(big.Rat).Quo(a, big.NewRat(3, 1)) // s = a/3, and x = y - s
	s2 := new(big.Rat).Mul(s, s)
	p = new(big.Rat).Sub(b, new(big.Rat).Mul(big.NewRat(3, 1), s2)) // p = b - 3s^2
	q = new(big.Rat).Mul(big.NewRat(2, 1), new(big.Rat).Mul(s2, s)) // 2s^3
	q.Sub(q, new(big.Rat).Mul(b, s))                                // - bs
	q.Add(q, c)                                                     // + c
	return p, q
	// endregion
}

// Disc returns (q/2)^2 + (p/3)^3, the number under the square root in Cardano's formula for
// y^3 + py + q = 0.
func Disc(p, q *big.Rat) *big.Rat {
	h := new(big.Rat).Quo(q, big.NewRat(2, 1))
	t := new(big.Rat).Quo(p, big.NewRat(3, 1))
	d := new(big.Rat).Mul(h, h)
	return d.Add(d, new(big.Rat).Mul(t, new(big.Rat).Mul(t, t)))
}

// Discriminant returns -4p^3 - 27q^2, the discriminant of y^3 + py + q. It equals -108 Disc(p, q).
func Discriminant(p, q *big.Rat) *big.Rat {
	a := new(big.Rat).Mul(p, new(big.Rat).Mul(p, p))
	a.Mul(a, big.NewRat(-4, 1))
	b := new(big.Rat).Mul(q, q)
	return a.Sub(a, b.Mul(b, big.NewRat(27, 1)))
}

// Candidates returns the rational root candidates of a monic cubic with integer coefficients and a
// nonzero constant term c: the divisors of c with both signs.
func Candidates(c int64) []int64 {
	if c < 0 {
		c = -c
	}
	var out []int64
	for d := int64(1); d <= c; d++ {
		if c%d == 0 {
			out = append(out, d, -d)
		}
	}
	return out
}

// Eval returns x^3 + ax^2 + bx + c for integers.
func Eval(a, b, c, x int64) int64 { return ((x+a)*x+b)*x + c }

// Newton returns the root of x^3 + ax^2 + bx + c near x0 after n steps of Newton's method, with
// numbers of prec bits.
func Newton(a, b, c, x0 float64, n int, prec uint) *big.Float {
	nf := func(v float64) *big.Float { return new(big.Float).SetPrec(prec).SetFloat64(v) }
	A, B, C := nf(a), nf(b), nf(c)
	x := nf(x0)
	for i := 0; i < n; i++ {
		f := nf(0).Add(nf(0).Mul(nf(0).Add(nf(0).Mul(nf(0).Add(x, A), x), B), x), C) // ((x+a)x+b)x+c
		d := nf(0).Mul(nf(3), nf(0).Mul(x, x))                                       // 3x^2
		d.Add(d, nf(0).Mul(nf(0).Mul(nf(2), A), x))                                  // + 2ax
		d.Add(d, B)                                                                  // + b
		x.Sub(x, nf(0).Quo(f, d))
	}
	return x
}

// FromSexagesimal returns the exact value of d[0];d[1],d[2],... = d[0] + d[1]/60 + d[2]/60^2 + ...
func FromSexagesimal(d []int64) *big.Rat {
	r := new(big.Rat)
	den := big.NewInt(1)
	for _, v := range d {
		r.Add(r, new(big.Rat).SetFrac(big.NewInt(v), new(big.Int).Set(den)))
		den.Mul(den, big.NewInt(60))
	}
	return r
}

// Sexagesimal returns the integer part of x > 0 and its first n sexagesimal places, each rounded down.
func Sexagesimal(x *big.Float, n int) []int64 {
	y := new(big.Float).SetPrec(x.Prec()).Set(x)
	out := make([]int64, 0, n+1)
	for i := 0; i <= n; i++ {
		k, _ := y.Int64()
		out = append(out, k)
		y.Sub(y, new(big.Float).SetInt64(k))
		y.Mul(y, new(big.Float).SetInt64(60))
	}
	return out
}

// Rabbits returns the number of pairs at the end of each of the first n months of the Liber abaci
// problem: one pair at the start, each pair bears a new pair every month from its second month on.
func Rabbits(n int) []int {
	out := make([]int, n)
	prev, cur := 1, 1 // the pairs before the first month and at its start
	for i := range out {
		prev, cur = cur, cur+prev
		out[i] = cur
	}
	return out
}

// CubeGauss returns (a + bi)^3 = a^3 - 3ab^2 + (3a^2 b - b^3) i for integers a and b.
func CubeGauss(a, b int64) (re, im int64) {
	// region bombelli
	re = a*a*a - 3*a*b*b // the real part: a^3 - 3ab^2
	im = 3*a*a*b - b*b*b // the part with i: 3a^2 b - b^3
	return re, im
	// endregion
}

// CardanoComplex applies Cardano's rule to x^3 = px + q with complex numbers. It returns u + v with u
// the principal cube root of q/2 + sqrt((q/2)^2 - (p/3)^3) and v = p/(3u), so that uv = p/3.
func CardanoComplex(p, q float64) complex128 {
	d := cmplx.Sqrt(complex(q*q/4-p*p*p/27, 0))
	u := cmplx.Pow(complex(q/2, 0)+d, 1.0/3)
	return u + complex(p/3, 0)/u
}

// Viete returns the three real roots of x^3 = px + q when p > 0 and |q| <= 2(p/3)^(3/2), in the order
// k = 0, 1, 2 of 2 sqrt(p/3) cos((theta - 2 pi k)/3) with cos(theta) = (q/2)(3/p)^(3/2).
func Viete(p, q float64) [3]float64 {
	// region viete
	m := math.Sqrt(p / 3)                   // the half side: x = 2m cos(phi)
	theta := math.Acos(q / (2 * m * m * m)) // cos(3 phi) = q/(2 m^3)
	var r [3]float64
	for k := 0; k < 3; k++ {
		r[k] = 2 * m * math.Cos((theta-2*math.Pi*float64(k))/3)
	}
	return r
	// endregion
}

// Resolvent returns the coefficients (8, -4p, -8r, 4pr - q^2) of the cubic in y whose roots make
// (2y - p)x^2 - qx + y^2 - r a square in x, for the quartic x^4 + px^2 + qx + r = 0.
func Resolvent(p, q, r float64) [4]float64 {
	return [4]float64{8, -4 * p, -8 * r, 4*p*r - q*q}
}

// Ferrari returns a root y of the resolvent with 2y > p and the real roots of x^4 + px^2 + qx + r = 0,
// with q != 0. It writes (x^2 + y)^2 = (mx - q/(2m))^2 with m = sqrt(2y - p) and solves the two
// quadratics x^2 + y = +-(mx - q/(2m)).
func Ferrari(p, q, r float64) (y float64, roots []float64) {
	c := Resolvent(p, q, r)
	a1, a2, a3 := c[1]/c[0], c[2]/c[0], c[3]/c[0]
	P := a2 - a1*a1/3 // depress the resolvent: y = t - a1/3
	Q := 2*a1*a1*a1/27 - a1*a2/3 + a3
	if Q*Q/4+P*P*P/27 >= 0 {
		y = RealRoot(P, Q) - a1/3
	} else {
		y = Viete(-P, -Q)[0] - a1/3 // the largest real root
	}
	// region ferrari
	m := math.Sqrt(2*y - p) // (x^2 + y)^2 = (m x - q/(2m))^2
	k := q / (2 * m)
	for _, s := range []float64{1, -1} { // x^2 + y = s (m x - k)
		b, c := -s*m, y+s*k // x^2 + bx + c = 0
		if d := b*b - 4*c; d >= 0 {
			roots = append(roots, (-b+math.Sqrt(d))/2, (-b-math.Sqrt(d))/2)
		}
	}
	// endregion
	return y, roots
}

// Fol74r returns the value R v: cubica a p: R b, p: R v: cubica a m: R b, m: 5 as printed on fol. 74r
// of the Ars magna, with a = 287 1/2 and b = 80449 1/4.
func Fol74r() float64 {
	a, b := 287.5, 80449.25
	return math.Cbrt(a+math.Sqrt(b)) + math.Cbrt(a-math.Sqrt(b)) - 5
}

// CollaResolvent returns y^3 + 15y^2 + 36y - 450, the resolvent in Cardano's unknown for the problem
// of Colla.
func CollaResolvent(y float64) float64 { return ((y+15)*y+36)*y - 450 }
