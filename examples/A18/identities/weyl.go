package identities

import "math/big"

// The Weyl algebra A_1(Q) acts on Q[x]: x multiplies and d = d/dx differentiates. The programs below act on the
// polynomials of degree at most d, as (d+1) x (d+1) matrices over Q in the basis 1, x, ..., x^d. Multiplication by x
// sends x^d to 0 there; the products below start at 1 and apply d operators that raise the degree by one each, so
// they never reach that cut.

// RatMat is a square matrix over Q.
type RatMat [][]*big.Rat

func ratZero(s int) RatMat {
	m := make(RatMat, s)
	for i := range m {
		m[i] = make([]*big.Rat, s)
		for j := range m[i] {
			m[i][j] = new(big.Rat)
		}
	}
	return m
}

func (a RatMat) mul(b RatMat) RatMat {
	s := len(a)
	c := ratZero(s)
	t := new(big.Rat)
	for i := 0; i < s; i++ {
		for l := 0; l < s; l++ {
			if a[i][l].Sign() == 0 {
				continue
			}
			for j := 0; j < s; j++ {
				c[i][j].Add(c[i][j], t.Mul(a[i][l], b[l][j]))
			}
		}
	}
	return c
}

func (a RatMat) apply(v []*big.Rat) []*big.Rat {
	out := make([]*big.Rat, len(v))
	t := new(big.Rat)
	for i := range a {
		out[i] = new(big.Rat)
		for j := range v {
			out[i].Add(out[i], t.Mul(a[i][j], v[j]))
		}
	}
	return out
}

// mulX is multiplication by x on the polynomials of degree at most deg: x^j goes to x^(j+1), and x^deg to 0.
func mulX(deg int) RatMat {
	m := ratZero(deg + 1)
	for j := 0; j < deg; j++ {
		m[j+1][j].SetInt64(1)
	}
	return m
}

// diff is d/dx: x^j goes to j x^(j-1).
func diff(deg int) RatMat {
	m := ratZero(deg + 1)
	for j := 1; j <= deg; j++ {
		m[j-1][j].SetInt64(int64(j))
	}
	return m
}

// lagrange returns the coefficients, constant term first, of the polynomial p of degree d-1 with p(a) = 1 and
// p(t) = 0 for the other t in {1, ..., d}.
func lagrange(d, a int) []*big.Rat {
	p := []*big.Rat{big.NewRat(1, 1)}
	for t := 1; t <= d; t++ {
		if t == a {
			continue
		}
		// multiply p by (s - t) / (a - t)
		q := make([]*big.Rat, len(p)+1)
		for i := range q {
			q[i] = new(big.Rat)
		}
		den := big.NewRat(1, int64(a-t))
		for i, c := range p {
			q[i+1].Add(q[i+1], new(big.Rat).Mul(c, den))
			q[i].Sub(q[i], new(big.Rat).Mul(c, new(big.Rat).Mul(big.NewRat(int64(t), 1), den)))
		}
		p = q
	}
	return p
}

// polyOf returns p(M) for a matrix M, by Horner's rule.
func polyOf(p []*big.Rat, m RatMat) RatMat {
	s := len(m)
	out := ratZero(s)
	for k := len(p) - 1; k >= 0; k-- {
		out = out.mul(m)
		for i := 0; i < s; i++ {
			out[i][i].Add(out[i][i], p[k])
		}
	}
	return out
}

// WeylElements returns the operators u_1, ..., u_d on the polynomials of degree at most d, where u_i = p_i(E) x with
// E = x d/dx and p_i the polynomial of degree d-1 with p_i(point(i)) = 1 and p_i(t) = 0 for the other t in
// {1, ..., d}. The chapter takes point(i) = d + 1 - i.
func WeylElements(d int, point func(i int) int) []RatMat {
	x := mulX(d)
	e := x.mul(diff(d))
	us := make([]RatMat, d)
	for i := 1; i <= d; i++ {
		us[i-1] = polyOf(lagrange(d, point(i)), e).mul(x)
	}
	return us
}

// WeylSurvivors returns the orders tau of 0, ..., d-1 for which u_tau(1) ... u_tau(d) sends 1 to a nonzero
// polynomial, together with that polynomial's coefficient of x^d.
func WeylSurvivors(d int, point func(i int) int) (orders [][]int, coefs []*big.Rat) {
	us := WeylElements(d, point)
	for _, tau := range Perms(d) {
		v := make([]*big.Rat, d+1)
		for i := range v {
			v[i] = new(big.Rat)
		}
		v[0].SetInt64(1)
		for k := d - 1; k >= 0; k-- { // the rightmost factor acts first
			v = us[tau[k]].apply(v)
		}
		nonzero := false
		for _, c := range v {
			if c.Sign() != 0 {
				nonzero = true
			}
		}
		if nonzero {
			orders = append(orders, tau)
			coefs = append(coefs, v[d])
		}
	}
	return orders, coefs
}
