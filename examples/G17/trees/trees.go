// Package trees reduces words in HNN extensions and amalgams and writes matrices of SL(2, Z) as words, for G17, Chapter 6
// (Section 6.9).
package trees

import "strings"

// Word stands for a^A[0] t^T[0] a^A[1] t^T[1] ... a^A[n] with each T[i] equal to 1 or -1. So A has one entry more than T.
type Word struct{ A, T []int }

// BS is the group of Baumslag and Solitar with the relation t a^M t^-1 = a^N. M and N are not 0.
type BS struct{ M, N int }

// Parse reads a word in the letters a and t. Capital letters are the inverses.
func Parse(s string) Word {
	w := Word{A: []int{0}}
	for _, c := range s {
		switch c {
		case 'a':
			w.A[len(w.A)-1]++
		case 'A':
			w.A[len(w.A)-1]--
		case 't', 'T':
			e := 1
			if c == 'T' {
				e = -1
			}
			w.T = append(w.T, e)
			w.A = append(w.A, 0)
		}
	}
	return w
}

// region reduce

// Reduce removes all pinches from w.
func (g BS) Reduce(w Word) Word {
	r := Word{A: []int{w.A[0]}}
	for i, e := range w.T {
		k := len(r.T)
		from, to := g.N, g.M // for t^-1 a^from t = a^to
		if e == -1 {
			from, to = g.M, g.N
		}
		if k > 0 && r.T[k-1] == -e && r.A[k]%from == 0 {
			c := r.A[k] / from * to
			r = Word{r.A[:k], r.T[:k-1]}
			r.A[k-1] += c + w.A[i+1]
			continue
		}
		r = Word{append(r.A, w.A[i+1]), append(r.T, e)}
	}
	return r
}

// endregion

// IsOne tells whether w is 1 in the group, by Britton's lemma.
func (g BS) IsOne(w Word) bool {
	r := g.Reduce(w)
	return len(r.T) == 0 && r.A[0] == 0
}

// Matrix is the matrix with the rows (A, B) and (C, D).
type Matrix struct{ A, B, C, D int }

// Mul returns the product m n.
func (m Matrix) Mul(n Matrix) Matrix {
	return Matrix{
		m.A*n.A + m.B*n.C, m.A*n.B + m.B*n.D,
		m.C*n.A + m.D*n.C, m.C*n.B + m.D*n.D,
	}
}

// The generators of order 4 and 6 of SL(2, Z).
var (
	S = Matrix{0, -1, 1, 0}
	U = Matrix{0, -1, 1, 1}
)

// Normal is a normal form in the amalgam of <S> and <U> over {I, -I}. Letters has the entries 0 for S, 1 for U and 2 for
// U^2, and the letters S alternate with the others. The element is the product of the letters times Sign.
type Normal struct {
	Letters []int
	Sign    int
}

// region amalgam

// times multiplies the normal form from the right by U^k for k = 1, ..., 5, or by S for k = 0.
func (w *Normal) times(k int) {
	n := len(w.Letters)
	switch {
	case n == 0 || (w.Letters[n-1] == 0) != (k == 0):
		w.Letters = append(w.Letters, 0)
	case k == 0: // S S = -I
		w.Letters = w.Letters[:n-1]
		w.Sign = -w.Sign
		return
	default:
		k += w.Letters[n-1]
		n--
	}
	if k%6 >= 3 { // U^3 = -I
		w.Sign = -w.Sign
	}
	w.Letters = w.Letters[:n+1]
	w.Letters[n] = k % 3
	if k > 0 && k%3 == 0 {
		w.Letters = w.Letters[:n]
	}
}

// endregion

// shift multiplies the normal form from the right by R^q, where R = S^-1 U = -S U.
func (w *Normal) shift(q int) {
	for ; q > 0; q-- {
		w.Sign = -w.Sign
		w.times(0)
		w.times(1)
	}
	for ; q < 0; q++ { // R^-1 = U^-1 S
		w.times(5)
		w.times(0)
	}
}

// Factor writes a matrix of determinant 1 as a word in S and U.
func Factor(m Matrix) Normal {
	w := Normal{Sign: 1}
	for m.C != 0 {
		q := floorDiv(m.A, m.C)
		w.shift(q)
		w.times(0)
		m = Matrix{m.C, m.D, q*m.C - m.A, q*m.D - m.B}
	}
	if m.A == -1 { // m = -R^(-B)
		w.Sign = -w.Sign
		m.B = -m.B
	}
	w.shift(m.B)
	return w
}

// floorDiv returns the largest integer that is not larger than a/c.
func floorDiv(a, c int) int {
	q := a / c
	if a%c != 0 && (a < 0) != (c < 0) {
		q--
	}
	return q
}

// Matrix multiplies the letters of w.
func (w Normal) Matrix() Matrix {
	m := Matrix{w.Sign, 0, 0, w.Sign}
	for _, k := range w.Letters {
		switch k {
		case 0:
			m = m.Mul(S)
		case 1:
			m = m.Mul(U)
		case 2:
			m = m.Mul(U).Mul(U)
		}
	}
	return m
}

// String writes the word, for example -S U S U^2.
func (w Normal) String() string {
	names := []string{"S", "U", "U^2"}
	var parts []string
	for _, k := range w.Letters {
		parts = append(parts, names[k])
	}
	if len(parts) == 0 {
		parts = []string{"I"}
	}
	s := strings.Join(parts, " ")
	if w.Sign < 0 {
		s = "-" + s
	}
	return s
}
