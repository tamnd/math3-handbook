package analyticsets

import "math/big"

// region eliminate

// Eliminate returns c[0] = 1, c[1], ..., c[a] such that
// T^a + c[1](x) T^(a-1) + ... + c[a](x) is the product of T - p(t) over the
// a roots t of t^a = x.
func Eliminate(a int, p Poly) []Poly {
	s := make([]Poly, a+1) // s[m] is the sum of p(t)^m over the roots t
	power := P(1)
	for m := 1; m <= a; m++ {
		power = power.Times(p)
		for i := 0; i < len(power); i += a {
			term := new(big.Rat).Mul(power[i], big.NewRat(int64(a), 1))
			s[m] = append(s[m], term) // only powers of t^a have a sum
		}
	}
	c := make([]Poly, a+1)
	c[0] = P(1)
	for m := 1; m <= a; m++ {
		for j := range m {
			c[m] = c[m].Plus(c[j].Times(s[m-j]), big.NewRat(-1, int64(m)))
		}
	}
	return c
}

// endregion

// Resultant returns the determinant of the Sylvester matrix of f and g.
// The polynomials are in T, with coefficients in x, highest power first.
func Resultant(f, g []Poly) Poly {
	m, n := len(f)-1, len(g)-1
	a := make([][]Poly, m+n)
	for i := range a {
		a[i] = make([]Poly, m+n)
		if i < n {
			copy(a[i][i:], f)
		} else {
			copy(a[i][i-n:], g)
		}
	}
	return det(a)
}

// Discriminant returns the discriminant of a monic polynomial in T.
func Discriminant(f []Poly) Poly {
	k := len(f) - 1
	d := make([]Poly, k)
	for i := range d {
		d[i] = Poly(nil).Plus(f[i], big.NewRat(int64(k-i), 1))
	}
	sign := int64(1)
	if k*(k-1)/2%2 == 1 {
		sign = -1
	}
	return Poly(nil).Plus(Resultant(f, d), big.NewRat(sign, 1))
}

// det computes a determinant without division by polynomials: the coefficients
// of the characteristic polynomial come from traces (Faddeev and LeVerrier).
func det(a [][]Poly) Poly {
	n := len(a)
	one := big.NewRat(1, 1)
	m := make([][]Poly, n) // m = a m + c 1 in each step
	for i := range m {
		m[i] = make([]Poly, n)
		m[i][i] = P(1)
	}
	var c Poly
	for k := 1; k <= n; k++ {
		am := make([][]Poly, n)
		var trace Poly
		for i := range am {
			am[i] = make([]Poly, n)
			for j := range n {
				for l := range n {
					am[i][j] = am[i][j].Plus(a[i][l].Times(m[l][j]), one)
				}
			}
			trace = trace.Plus(am[i][i], one)
		}
		c = Poly(nil).Plus(trace, big.NewRat(-1, int64(k)))
		for i := range am {
			am[i][i] = am[i][i].Plus(c, one)
		}
		m = am
	}
	if n%2 == 1 {
		c = Poly(nil).Plus(c, big.NewRat(-1, 1))
	}
	return c
}

// Term is c z^I w^J.
type Term struct {
	C    int64
	I, J int
}

// region sheets

// Sheets returns the number of sheets near 0 of the curve f = 0 in C^2 over a
// line, for the projection along the direction (u, v). It is the order of
// f(su, sv) at s = 0. The result is 0 if the direction lies in the curve.
func Sheets(f []Term, u, v int64) int {
	sum := map[int]*big.Int{}
	top := 0
	for _, t := range f {
		d := t.I + t.J
		top = max(top, d)
		if sum[d] == nil {
			sum[d] = new(big.Int)
		}
		x := new(big.Int).Exp(big.NewInt(u), big.NewInt(int64(t.I)), nil)
		y := new(big.Int).Exp(big.NewInt(v), big.NewInt(int64(t.J)), nil)
		x.Mul(x, y).Mul(x, big.NewInt(t.C))
		sum[d].Add(sum[d], x)
	}
	for d := 1; d <= top; d++ {
		if sum[d] != nil && sum[d].Sign() != 0 {
			return d
		}
	}
	return 0
}

// endregion
