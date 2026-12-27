package matchings

import "math/big"

// Element is a linear combination of matchings from n to n, with the matching
// under its key. Coefficients that are 0 are left out.
type Element map[string]Term

// Term is a coefficient with its matching.
type Term struct {
	C *big.Rat
	M Matching
}

// Of returns c·m as an element.
func Of(m Matching, c *big.Rat) Element {
	x := Element{}
	x.add(m, c)
	return x
}

func (x Element) add(m Matching, c *big.Rat) {
	k := m.Key()
	sum := new(big.Rat).Set(c)
	if t, ok := x[k]; ok {
		sum.Add(sum, t.C)
	}
	if sum.Sign() == 0 {
		delete(x, k)
		return
	}
	x[k] = Term{sum, m}
}

// Plus returns x + c·y.
func (x Element) Plus(y Element, c *big.Rat) Element {
	out := Element{}
	for _, t := range x {
		out.add(t.M, t.C)
	}
	for _, t := range y {
		out.add(t.M, new(big.Rat).Mul(c, t.C))
	}
	return out
}

// Algebra is TL_n(δ).
type Algebra struct {
	N     int
	Delta *big.Rat
}

// Mul returns the product of the factors, the last one applied first.
func (a Algebra) Mul(xs ...Element) Element {
	out := Of(One(a.N), big.NewRat(1, 1))
	for _, x := range xs {
		next := Element{}
		for _, s := range out {
			for _, t := range x {
				m, circles := Mul(s.M, t.M)
				c := new(big.Rat).Mul(s.C, t.C)
				for range circles {
					c.Mul(c, a.Delta)
				}
				next.add(m, c)
			}
		}
		out = next
	}
	return out
}

// Trace returns the trace of x.
func (a Algebra) Trace(x Element) *big.Rat {
	sum := new(big.Rat)
	for _, t := range x {
		c := new(big.Rat).Set(t.C)
		for range Loops(t.M) {
			c.Mul(c, a.Delta)
		}
		sum.Add(sum, c)
	}
	return sum
}

// Cross returns s_i = A + A^{-1} e_i.
func (a Algebra) Cross(i int, v *big.Rat) Element {
	return Of(One(a.N), v).Plus(Of(E(a.N, i), new(big.Rat).Inv(v)), big.NewRat(1, 1))
}

// CrossInverse returns A^{-1} + A e_i.
func (a Algebra) CrossInverse(i int, v *big.Rat) Element {
	return a.Cross(i, new(big.Rat).Inv(v))
}

// BraidDelta returns the value -A² - A^{-2} of the circle.
func BraidDelta(v *big.Rat) *big.Rat {
	sq := new(big.Rat).Mul(v, v)
	sum := new(big.Rat).Add(sq, new(big.Rat).Inv(sq))
	return sum.Neg(sum)
}
