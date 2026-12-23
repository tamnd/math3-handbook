package index

import (
	"errors"
	"math/big"
)

// Poly is a polynomial in x and y. The key {i, j} holds the coefficient of
// x^i y^j.
type Poly map[[2]int]int64

// Box is the rectangle x0 <= x <= x1, y0 <= y <= y1.
type Box struct{ X0, Y0, X1, Y1 *big.Rat }

// ErrZero says that the field has a zero on the boundary, or a point so close
// to a zero that MaxDepth halvings do not separate them.
var ErrZero = errors.New("index: a zero on the boundary of the box")

// MaxDepth bounds the number of halvings of one side.
const MaxDepth = 60

// region planar
// Winding returns the winding number of the field (p, q) along the boundary
// of the box, counterclockwise. If the field has finitely many zeros in the
// box and none on its boundary, this is the sum of their indices.
func Winding(p, q Poly, b Box) (int, error) {
	corners := [5][2]*big.Rat{{b.X0, b.Y0}, {b.X1, b.Y0}, {b.X1, b.Y1}, {b.X0, b.Y1}, {b.X0, b.Y0}}
	sum := 0
	for i := 0; i < 4; i++ {
		n := max(p.degree(), q.degree())
		s, err := halfTurns(p.side(corners[i], corners[i+1], n), q.side(corners[i], corners[i+1], n), 0)
		if err != nil {
			return 0, err
		}
		sum += s
	}
	return sum / 2, nil
}

// halfTurns adds the changes of the sign of q over the parts of a segment on
// which p is positive. The arguments are Bernstein coefficients.
func halfTurns(p, q []*big.Rat, depth int) (int, error) {
	if s := oneSign(p); s > 0 {
		return q[len(q)-1].Sign() - q[0].Sign(), nil
	} else if s < 0 || oneSign(q) != 0 {
		return 0, nil
	}
	if depth == MaxDepth {
		return 0, ErrZero
	}
	p0, p1 := halves(p)
	q0, q1 := halves(q)
	s0, err := halfTurns(p0, q0, depth+1)
	if err != nil {
		return 0, err
	}
	s1, err := halfTurns(p1, q1, depth+1)
	return s0 + s1, err
}

// oneSign returns 1 or -1 if all coefficients have this sign, and else 0.
func oneSign(c []*big.Rat) int {
	s := c[0].Sign()
	for _, x := range c {
		if x.Sign() != s {
			return 0
		}
	}
	return s
}

// halves is the algorithm of de Casteljau for the parameter 1/2.
func halves(c []*big.Rat) (left, right []*big.Rat) {
	n := len(c)
	row := append([]*big.Rat{}, c...)
	left, right = make([]*big.Rat, n), make([]*big.Rat, n)
	half := big.NewRat(1, 2)
	for k := 0; k < n; k++ {
		left[k], right[n-1-k] = row[0], row[n-1-k]
		for i := 0; i < n-1-k; i++ {
			m := new(big.Rat).Add(row[i], row[i+1])
			row[i] = m.Mul(m, half)
		}
	}
	return left, right
}

// endregion

func (p Poly) degree() int {
	d := 0
	for k := range p {
		d = max(d, k[0]+k[1])
	}
	return d
}

// side returns the Bernstein coefficients of degree n of the polynomial on
// the segment from a to b.
func (p Poly) side(a, b [2]*big.Rat, n int) []*big.Rat {
	// Power coefficients in t of the sum of c (a0 + t u)^i (a1 + t v)^j.
	pow := make([]*big.Rat, n+1)
	for i := range pow {
		pow[i] = new(big.Rat)
	}
	u, v := new(big.Rat).Sub(b[0], a[0]), new(big.Rat).Sub(b[1], a[1])
	for k, c := range p {
		term := []*big.Rat{big.NewRat(c, 1)}
		for i := 0; i < k[0]; i++ {
			term = timesLinear(term, a[0], u)
		}
		for i := 0; i < k[1]; i++ {
			term = timesLinear(term, a[1], v)
		}
		for i, x := range term {
			pow[i].Add(pow[i], x)
		}
	}
	// b_i is the sum over k <= i of pow_k C(i, k) / C(n, k).
	out := make([]*big.Rat, n+1)
	for i := range out {
		out[i] = new(big.Rat)
		for k := 0; k <= i; k++ {
			w := new(big.Rat).SetFrac(new(big.Int).Binomial(int64(i), int64(k)), new(big.Int).Binomial(int64(n), int64(k)))
			out[i].Add(out[i], w.Mul(w, pow[k]))
		}
	}
	return out
}

// timesLinear multiplies the polynomial c by a + t u.
func timesLinear(c []*big.Rat, a, u *big.Rat) []*big.Rat {
	out := make([]*big.Rat, len(c)+1)
	for i := range out {
		out[i] = new(big.Rat)
	}
	for i, x := range c {
		out[i].Add(out[i], new(big.Rat).Mul(x, a))
		out[i+1].Add(out[i+1], new(big.Rat).Mul(x, u))
	}
	return out
}
