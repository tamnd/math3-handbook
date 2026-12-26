package roth

import "math/big"

// Poly is a polynomial in m variables with rational coefficients and degree at
// most D[h] in x_h. The coefficient of x_1^j_1 ... x_m^j_m is C[k], where
// k = j_1 + (D[0]+1)(j_2 + (D[1]+1)(j_3 + ...)).
type Poly struct {
	D []int
	C []*big.Rat
}

// NewPoly returns the zero polynomial with the degree bounds d.
func NewPoly(d []int) *Poly {
	n := 1
	for _, x := range d {
		n *= x + 1
	}
	p := &Poly{D: append([]int(nil), d...), C: make([]*big.Rat, n)}
	for k := range p.C {
		p.C[k] = new(big.Rat)
	}
	return p
}

// At returns the coefficient of the monomial with the exponents j.
func (p *Poly) At(j ...int) *big.Rat { return p.C[p.pos(j)] }

func (p *Poly) pos(j []int) int {
	k := 0
	for h := len(p.D) - 1; h >= 0; h-- {
		k = k*(p.D[h]+1) + j[h]
	}
	return k
}

// exps returns the exponents of the monomial at the place k.
func (p *Poly) exps(k int) []int {
	j := make([]int, len(p.D))
	for h, x := range p.D {
		j[h] = k % (x + 1)
		k /= x + 1
	}
	return j
}

// Shift returns the polynomial Q with Q(y) = P(r + y). Its coefficients are
// the divided derivatives of P at r, by Taylor's formula.
func (p *Poly) Shift(r []*big.Rat) *Poly {
	q := NewPoly(p.D)
	for k, c := range p.C {
		q.C[k].Set(c)
	}
	stride := 1
	t := new(big.Rat)
	for h, x := range p.D {
		for k := range q.C {
			if (k/stride)%(x+1) != 0 {
				continue // k is the start of a line in the direction h
			}
			for i := 0; i < x; i++ {
				for j := x - 1; j >= i; j-- {
					a, b := q.C[k+j*stride], q.C[k+(j+1)*stride]
					a.Add(a, t.Mul(r[h], b))
				}
			}
		}
		stride *= x + 1
	}
	return q
}

// Index returns the index of P at r with the weights 1/d_1, ..., 1/d_m: the
// least sum j_1/d_1 + ... + j_m/d_m over the nonzero divided derivatives at r.
// It returns nil for P = 0.
func (p *Poly) Index(r []*big.Rat, d []int) *big.Rat {
	var best *big.Rat
	for k, c := range p.Shift(r).C {
		if c.Sign() == 0 {
			continue
		}
		w := new(big.Rat)
		for h, j := range p.exps(k) {
			w.Add(w, big.NewRat(int64(j), int64(d[h])))
		}
		if best == nil || w.Cmp(best) < 0 {
			best = w
		}
	}
	return best
}

// Mul returns the product of p and q; the degree bounds add.
func (p *Poly) Mul(q *Poly) *Poly {
	d := make([]int, len(p.D))
	for h := range d {
		d[h] = p.D[h] + q.D[h]
	}
	s := NewPoly(d)
	t := new(big.Rat)
	for k, a := range p.C {
		if a.Sign() == 0 {
			continue
		}
		ja := p.exps(k)
		for l, b := range q.C {
			if b.Sign() == 0 {
				continue
			}
			jb := q.exps(l)
			j := make([]int, len(d))
			for h := range j {
				j[h] = ja[h] + jb[h]
			}
			c := s.At(j...)
			c.Add(c, t.Mul(a, b))
		}
	}
	return s
}

// Linear returns the polynomial a + b x_h in m variables.
func Linear(m, h int, a, b *big.Rat) *Poly {
	d := make([]int, m)
	d[h] = 1
	p := NewPoly(d)
	p.C[0].Set(a)
	p.C[p.pos(d)].Set(b)
	return p
}
