package hcobordism

import (
	"math/big"
	"slices"
)

// region slides

// Slide says that the handle H slides over the handle Over, M times with the
// sign of M. Column H becomes column H plus M times column Over.
type Slide struct {
	H, Over int
	M       *big.Int
}

func (d Matrix) do(s Slide) {
	t := new(big.Int)
	for i := range d {
		d[i][s.H].Add(d[i][s.H], t.Mul(s.M, d[i][s.Over]))
	}
}

// flip changes the orientation of the core of the last handle.
func (d Matrix) flip() {
	for i := range d {
		d[i][len(d)-1].Neg(d[i][len(d)-1])
	}
}

// Reduction is the result of Reduce.
type Reduction struct {
	D       Matrix
	Slides  []Slide
	Flip    bool // one change of orientation at the end
	Largest *big.Int
}

// endregion

// region reduce

// Reduce brings d to the unit matrix if the determinant is 1 or -1. For
// another determinant that is not 0 it ends with a triangular matrix whose
// diagonal is positive. It returns false if the determinant is 0.
func Reduce(d Matrix) (Reduction, bool) {
	r := Reduction{D: d.Copy(), Largest: d.Largest()}
	d = r.D
	slide := func(h, over int, m *big.Int) {
		if m.Sign() == 0 {
			return
		}
		r.Slides = append(r.Slides, Slide{h, over, m})
		d.do(r.Slides[len(r.Slides)-1])
		if l := d.Largest(); l.Cmp(r.Largest) > 0 {
			r.Largest = l
		}
	}
	last := len(d) - 1
	for k, row := range d {
		s := pivot(row, k)
		for s >= 0 && !divides(row, k, s) {
			for j := k; j <= last; j++ {
				if j != s {
					slide(j, s, minusQuo(row[j], row[s]))
				}
			}
			s = pivot(row, k)
		}
		if s < 0 {
			return r, false
		}
		g := new(big.Int).Abs(row[s])
		if s == k && row[k].Sign() < 0 && k < last {
			s = k + 1
			slide(s, k, minusQuo(new(big.Int).Sub(row[s], g), row[k]))
		}
		if s != k {
			slide(k, s, minusQuo(new(big.Int).Sub(row[k], g), row[s]))
		}
		for j := 0; j <= last; j++ {
			if j != k {
				q := new(big.Int).Div(row[j], row[k])
				slide(j, k, q.Neg(q))
			}
		}
	}
	if d[last][last].Sign() < 0 {
		r.Flip = true
		d.flip()
	}
	return r, true
}

// endregion

// pivot returns the place of the least absolute value among the nonzero
// entries of the row from the place k on, or -1 if there is none.
func pivot(row []*big.Int, k int) int {
	s := -1
	for j := k; j < len(row); j++ {
		if row[j].Sign() != 0 && (s < 0 || row[j].CmpAbs(row[s]) < 0) {
			s = j
		}
	}
	return s
}

// divides says whether row[s] divides all entries from the place k on.
func divides(row []*big.Int, k, s int) bool {
	return !slices.ContainsFunc(row[k:], func(x *big.Int) bool {
		return new(big.Int).Rem(x, row[s]).Sign() != 0
	})
}

// minusQuo returns -(a/b), with the quotient rounded towards 0.
func minusQuo(a, b *big.Int) *big.Int {
	q := new(big.Int).Quo(a, b)
	return q.Neg(q)
}

// region check

// Undo starts from the reduced matrix and makes all steps backwards.
func Undo(r Reduction) Matrix {
	d := r.D.Copy()
	if r.Flip {
		d.flip()
	}
	for i := len(r.Slides) - 1; i >= 0; i-- {
		s := r.Slides[i]
		d.do(Slide{s.H, s.Over, new(big.Int).Neg(s.M)})
	}
	return d
}

// Basis returns the matrix P of the new basis. Its columns are the classes
// of the handles after the slides, written in the old basis.
func Basis(r Reduction) Matrix {
	p := Identity(len(r.D))
	for _, s := range r.Slides {
		p.do(s)
	}
	if r.Flip {
		p.flip()
	}
	return p
}

// Check says whether the steps lead from d to the reduced matrix.
func Check(d Matrix, r Reduction) bool {
	return Undo(r).Equal(d) && d.Times(Basis(r)).Equal(r.D)
}

// endregion
