package bounded

import "math/big"

// The operations of this part have signs in the language too. They pay as
// many steps as the methods from school: one for each digit in a sum, and the
// product of the two lengths for a product or a quotient.

func (m *Meter) add(a, b N) N {
	m.pay(a.BitLen() + b.BitLen())
	return new(big.Int).Add(a, b)
}

func (m *Meter) mul(a, b N) N {
	m.pay(a.BitLen() * b.BitLen())
	return new(big.Int).Mul(a, b)
}

func (m *Meter) quoRem(a, b N) (q, r N) {
	m.pay(a.BitLen() * b.BitLen())
	return new(big.Int).QuoRem(a, b, new(big.Int))
}

func (m *Meter) less(a, b N) bool {
	m.pay(a.BitLen() + b.BitLen())
	return a.Cmp(b) < 0
}

// pack writes numbers side by side, each with e digits. unpack reads them.
func (m *Meter) pack(e int, x ...N) N {
	m.pay(e * len(x))
	v := new(big.Int)
	for _, a := range x {
		must(a.BitLen() <= e, "%v has more than %d digits", a, e)
		v.Lsh(v, uint(e)).Or(v, a)
	}
	return v
}

func (m *Meter) unpack(e, n int, v N) []N {
	m.pay(e * n)
	x, base := make([]N, n), new(big.Int).Lsh(big.NewInt(1), uint(e))
	for i := n - 1; i >= 0; i-- {
		var last big.Int
		v, _ = new(big.Int).DivMod(v, base, &last)
		x[i] = &last
	}
	return x
}

var three = Comp(Succ, Comp(Double, Comp(Succ, Zero(1))))

// region root

// rootStep is the step g(x, (a, b)) of the text. Here a is the root of x/2
// and b is the root of x/4.
var rootStep = Fn{2, func(m *Meter, in []N) N {
	x, n := in[0], in[0].BitLen()
	v := m.unpack(n-1, 2, in[1])
	a, b := v[0], v[1]
	even := m.add(b, b)
	odd := m.add(even, big.NewInt(1))
	if m.less(x, m.mul(odd, odd)) {
		return m.pack(n, even, a)
	}
	return m.pack(n, odd, a)
}}

// Roots gives the roots of x and of x/2, side by side with |x| digits each.
var Roots = Rec(Zero(0), rootStep, Comp(Smash, Proj(0, 1), three))

// endregion

// Root gives the largest a with a*a <= x, and the root of x/2.
func Root(m *Meter, x N) (a, b N) {
	v := m.unpack(x.BitLen(), 2, Roots.At(m, x))
	return v[0], v[1]
}

// region euclid

// euclid has the numbers r, s, p, q, p1, q1 with a = p*r + q*s and
// b = p1*r + q1*s, and does one division.
var euclid = Fn{4, func(m *Meter, in []N) N {
	e := width(m, in[0], in[1])
	v := m.unpack(e, 6, in[3])
	r, s, p, q, p1, q1 := v[0], v[1], v[2], v[3], v[4], v[5]
	if s.Sign() == 0 {
		return in[3]
	}
	k, rest := m.quoRem(r, s)
	return m.pack(e, s, rest, m.add(m.mul(p, k), q), p, m.add(m.mul(p1, k), q1), p1)
}}

// endregion

// width is the length of a + b + 1, the bound for the six numbers.
func width(m *Meter, a, b N) int {
	return m.add(m.add(a, b), big.NewInt(1)).BitLen()
}

var pairs = Rec(
	Fn{2, func(m *Meter, in []N) N {
		one, zero := big.NewInt(1), new(big.Int)
		return m.pack(width(m, in[0], in[1]), in[0], in[1], one, zero, zero, one)
	}},
	euclid,
	Fn{3, func(m *Meter, in []N) N { // 2^(6e), the bound (a+b+1)#63
		return Smash.At(m, m.add(m.add(in[0], in[1]), big.NewInt(1)), big.NewInt(63))
	}},
)

// Divisor is the witness of the text for a >= b: a = P*G, b = P1*G, and
// Q1*a and Q*b differ by G.
type Divisor struct{ G, P, Q, P1, Q1 N }

// GCD finds the greatest common divisor of a and b with its witness. The
// recursion goes through the digits of w, and w = a*b is enough.
func GCD(m *Meter, a, b N) Divisor {
	v := Pairs(m, a, b, m.mul(a, b))
	must(v[1].Sign() == 0, "the recursion ended too early")
	return Divisor{v[0], v[2], v[3], v[4], v[5]}
}

// Pairs gives r, s, p, q, p1, q1 after |w| rounds.
func Pairs(m *Meter, a, b, w N) []N {
	must(a.Cmp(b) >= 0, "%v is less than %v", a, b)
	return m.unpack(width(m, a, b), 6, pairs.At(m, a, b, w))
}
