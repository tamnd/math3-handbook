// Package cyclic holds the programs of D5 Coding Theory, Chapter 6 (Cyclic codes). A word (c_0, ..., c_{n-1}) over a
// field is the polynomial c_0 + c_1 x + ... of type gf.Poly, lowest coefficient first, and a cyclic code is given by
// its length n and its generator polynomial g, the monic divisor of x^n - 1 that generates it.
//
// The interface:
//
//   - words: Pad, Shift, Mul (the product modulo x^n - 1)
//   - one code: Check, Dual, Encode, Syndrome, Idempotent, FromIdempotent
//   - all codes: Codes, from the unions of cyclotomic cosets
//   - binary codes: Rows (a generator matrix as bit strings), MinWeights (by a Gray code), Residue (the two quadratic
//     residue codes of length p)
//
// The text prints the parts of this file between a line "// region <name>" and the next line "// endregion".
package cyclic

import (
	"fmt"
	"math/bits"
	"slices"

	"github.com/tamnd/math3-handbook/examples/D5/gf"
)

// XnMinus1 returns x^n - 1.
func XnMinus1(f *gf.Field, n int) gf.Poly {
	a := make(gf.Poly, n+1)
	a[0], a[n] = f.Neg(1), 1
	return a
}

// Pad returns a as a word of length n. It panics if the degree of a is n or more.
func Pad(a gf.Poly, n int) []int {
	if a.Deg() >= n {
		panic("cyclic: the word is too long")
	}
	w := make([]int, n)
	copy(w, a[:a.Deg()+1])
	return w
}

// Shift returns the word c moved by one position to the right, with the last letter first.
func Shift(c []int) []int {
	n := len(c)
	return append([]int{c[n-1]}, c[:n-1]...)
}

// Mul returns ab modulo x^n - 1.
func Mul(f *gf.Field, a, b gf.Poly, n int) gf.Poly {
	s := make(gf.Poly, n)
	for i, u := range a {
		for j, v := range b {
			s[(i+j)%n] = f.Add(s[(i+j)%n], f.Mul(u, v))
		}
	}
	return s[:s.Deg()+1]
}

// Check returns the check polynomial (x^n - 1)/g. It panics if g does not divide x^n - 1.
func Check(f *gf.Field, g gf.Poly, n int) gf.Poly {
	h, r := f.PolyDivMod(XnMinus1(f, n), g)
	if r.Deg() >= 0 {
		panic("cyclic: g does not divide x^n - 1")
	}
	return h
}

// Dual returns the generator polynomial of the dual code, the reversed check polynomial divided by h(0).
func Dual(f *gf.Field, g gf.Poly, n int) gf.Poly {
	h := slices.Clone(Check(f, g, n))
	slices.Reverse(h)
	return f.PolyMonic(h)
}

// Encode returns the codeword of length r + len(m), r = deg g, whose last len(m) letters are the message m. g is monic
// of degree at least 1.
func Encode(f *gf.Field, g gf.Poly, m []int) []int {
	r := g.Deg()
	// region encode
	s := make([]int, r) // the register
	for i := len(m) - 1; i >= 0; i-- {
		t := f.Add(m[i], s[r-1])
		for j := r - 1; j > 0; j-- {
			s[j] = f.Sub(s[j-1], f.Mul(t, g[j]))
		}
		s[0] = f.Neg(f.Mul(t, g[0]))
	}
	// endregion
	for j := range s {
		s[j] = f.Neg(s[j])
	}
	return append(s, m...)
}

// Syndrome returns the remainder of the word y modulo g, as a list of deg g letters.
func Syndrome(f *gf.Field, g gf.Poly, y []int) []int {
	return Pad(f.PolyMod(y, g), g.Deg())
}

// Code is a cyclic code: its defining set for the element Root(n) of the field with q^m elements, and its generator.
type Code struct {
	Zeros []int
	G     gf.Poly
}

// Codes returns the cyclic codes of length n over the field with q elements, for gcd(n, q) = 1. The coefficients are
// elements of the field with q^m elements, m the order of q modulo n; they lie in its subfield with q elements.
func Codes(q, n int) []Code {
	size := 1
	for range gf.OrderMod(q, n) {
		size *= q
	}
	f := gf.Of(size)
	// region codes
	alpha := f.Root(n) // an element of order n
	codes := []Code{{nil, gf.Poly{1}}}
	for _, k := range gf.Cosets(q, n) {
		m := f.MinPoly(f.Pow(alpha, k[0]), q)
		for _, c := range codes { // the codes found so far
			zeros := slices.Concat(c.Zeros, k)
			codes = append(codes, Code{zeros, f.PolyMul(c.G, m)})
		}
	}
	// endregion
	return codes
}

// Idempotent returns the generating idempotent of the code with the generator polynomial g, for gcd(n, q) = 1.
func Idempotent(f *gf.Field, g gf.Poly, n int) gf.Poly {
	h := Check(f, g, n)
	// region idempotent
	rows := f.Euclid(g, h)
	last := rows[len(rows)-2] // last.S*g + last.T*h = last.R
	if last.R.Deg() != 0 {
		panic("cyclic: g and h have a common factor")
	}
	a := f.PolyScale(f.Inv(last.R[0]), last.S) // a*g + b*h = 1
	return Mul(f, a, g, n)
	// endregion
}

// FromIdempotent returns the generator polynomial of the code that e generates, for any e.
func FromIdempotent(f *gf.Field, e gf.Poly, n int) gf.Poly {
	return f.PolyGCD(e, XnMinus1(f, n))
}

// Residue returns the generator polynomials of the two binary quadratic residue codes of length p, p a prime with
// remainder 1 or 7 modulo 8. The first one has the idempotent with the exponents 1, 4, 9, ..., and 0 if p leaves the
// remainder 1.
func Residue(p int) (first, second gf.Poly) {
	if fs := gf.PrimeFactors(p); len(fs) != 1 || fs[0] != p || p%8 != 1 && p%8 != 7 {
		panic(fmt.Sprintf("cyclic: no binary quadratic residue codes of length %d", p))
	}
	f := gf.Prime(2)
	// region residue
	e := make(gf.Poly, p) // the squares modulo p
	b := make(gf.Poly, p) // the other nonzero residues
	for i := 1; i < p; i++ {
		b[i] = 1
	}
	for i := 1; i < p; i++ {
		e[i*i%p], b[i*i%p] = 1, 0
	}
	if p%8 == 1 {
		e[0], b[0] = 1, 1
	}
	first = f.PolyGCD(e, XnMinus1(f, p))
	second = f.PolyGCD(b, XnMinus1(f, p))
	// endregion
	return first, second
}

// Rows returns the words g, xg, ..., x^(k-1) g of a binary code of length n <= 64; bit i is the letter of x^i.
func Rows(g gf.Poly, n int) []uint64 {
	var w uint64
	for i, c := range g {
		w |= uint64(c) << i
	}
	rows := make([]uint64, n-g.Deg())
	for i := range rows {
		rows[i] = w << i
	}
	return rows
}

// MinWeights returns the least odd weight and the least even weight greater than 0 of the binary code that the rows
// span. A value of 0 means that there is no such word.
func MinWeights(rows []uint64) (odd, even int) {
	best := [2]int{65, 65}
	word := uint64(0)
	for i := uint64(1); i < 1<<len(rows); i++ {
		word ^= rows[bits.TrailingZeros64(i)]
		w := bits.OnesCount64(word)
		best[w&1] = min(best[w&1], w)
	}
	for i := range best {
		if best[i] == 65 {
			best[i] = 0
		}
	}
	return best[1], best[0]
}
