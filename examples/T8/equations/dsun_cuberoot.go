package equations

import "math/big"

// binomial returns the binomial coefficient of the fraction p/q and k.
func binomial(p, q int64, k int) *big.Rat {
	r := big.NewRat(1, 1)
	for i := int64(0); i < int64(k); i++ {
		r.Mul(r, big.NewRat(p-q*i, q*(i+1)))
	}
	return r
}

func neg(r *big.Rat, k int) *big.Rat {
	if k%2 == 1 {
		return r.Neg(r)
	}
	return r
}

// Pade returns the coefficients of the polynomials X_r and U_r.
func Pade(r int) (x, u []*big.Rat) {
	w := make([]*big.Rat, r+1)
	for k := range r + 1 {
		c := new(big.Rat).SetInt(new(big.Int).Binomial(int64(2*r-k), int64(r)))
		x = append(x, neg(c.Mul(c, binomial(int64(3*r+1), 3, k)), k))
		w[k] = neg(binomial(-1, 3, k), k)
	}
	for k := range r + 1 {
		s := new(big.Rat)
		for i := range k + 1 {
			s.Add(s, new(big.Rat).Mul(x[i], w[k-i]))
		}
		u = append(u, s)
	}
	return x, u
}

// Eval returns the value of a polynomial at z.
func Eval(p []*big.Rat, z *big.Rat) *big.Rat {
	s := new(big.Rat)
	for i := len(p) - 1; i >= 0; i-- {
		s.Mul(s, z).Add(s, p[i])
	}
	return s
}

// Approximant returns the integers a_r and b_r of Section 10.4 for z = 3/128.
func Approximant(r int) (a, b *big.Int) {
	x, u := Pade(r)
	n := new(big.Int).Lsh(big.NewInt(1), uint(7*r))
	for v := r / 3; v > 0; v /= 3 {
		n.Mul(n, new(big.Int).Exp(big.NewInt(3), big.NewInt(int64(v)), nil))
	}
	z := big.NewRat(3, 128)
	get := func(k int64, p []*big.Rat) *big.Int {
		v := new(big.Rat).SetInt(new(big.Int).Mul(n, big.NewInt(k)))
		if v.Mul(v, Eval(p, z)); !v.IsInt() {
			panic("equations: the approximant is not an integer")
		}
		return new(big.Int).Set(v.Num())
	}
	return get(4, x), get(5, u)
}

// CubeRootConvergents returns the convergents p/q of the cube root of 2 with
// q < 10^digits. It uses only partial quotients that two bounds share, and
// these bounds have a distance of 10^-400.
func CubeRootConvergents(digits int64) (p, q []*big.Int) {
	ten := func(n int64) *big.Int { return new(big.Int).Exp(big.NewInt(10), big.NewInt(n), nil) }
	lo, hi := ten(400), new(big.Int).Mul(ten(400), big.NewInt(2))
	want := new(big.Int).Mul(big.NewInt(2), ten(1200))
	for new(big.Int).Sub(hi, lo).Cmp(big.NewInt(1)) > 0 {
		m := new(big.Int).Add(lo, hi)
		m.Rsh(m, 1)
		if new(big.Int).Exp(m, big.NewInt(3), nil).Cmp(want) <= 0 {
			lo = m
		} else {
			hi = m
		}
	}
	n1, d1, n2, d2 := lo, ten(400), hi, ten(400)
	p0, q0, p1, q1 := big.NewInt(0), big.NewInt(1), big.NewInt(1), big.NewInt(0)
	for {
		a, r1 := new(big.Int).QuoRem(n1, d1, new(big.Int))
		b, r2 := new(big.Int).QuoRem(n2, d2, new(big.Int))
		if a.Cmp(b) != 0 || r1.Sign() == 0 || r2.Sign() == 0 {
			panic("equations: not enough digits")
		}
		p0, p1 = p1, new(big.Int).Add(new(big.Int).Mul(a, p1), p0)
		q0, q1 = q1, new(big.Int).Add(new(big.Int).Mul(a, q1), q0)
		if q1.Cmp(ten(digits)) >= 0 {
			return p, q
		}
		p, q = append(p, p1), append(q, q1)
		n1, d1, n2, d2 = d1, r1, d2, r2
	}
}
