// Package jordan computes the multiplicative Jordan decomposition g = g_s g_u of an invertible matrix over the field
// Q of the rational numbers or a prime field F_p. All arithmetic is exact. The semisimple part is found as a
// polynomial in g by Newton's method for the radical of the characteristic polynomial, so it has its entries in the
// same field as g, also when the eigenvalues lie only in an extension.
package jordan

// This file serves A11, Chapter 3, "The Jordan decomposition".

import (
	"errors"

	"github.com/tamnd/math3-handbook/examples/A11/hopf"
)

// Matrix is a square matrix, stored by rows.
type Matrix[E any] [][]E

// A polynomial is a slice of coefficients, the constant term first, without zero coefficients at the end. The zero
// polynomial is the empty slice.

func trim[E any](F hopf.Field[E], p []E) []E {
	for len(p) > 0 && F.IsZero(p[len(p)-1]) {
		p = p[:len(p)-1]
	}
	return p
}

func polySub[E any](F hopf.Field[E], a, b []E) []E {
	n := len(a)
	if len(b) > n {
		n = len(b)
	}
	out := make([]E, n)
	for i := range out {
		x, y := F.Zero(), F.Zero()
		if i < len(a) {
			x = a[i]
		}
		if i < len(b) {
			y = b[i]
		}
		out[i] = F.Sub(x, y)
	}
	return trim(F, out)
}

func polyMul[E any](F hopf.Field[E], a, b []E) []E {
	if len(a) == 0 || len(b) == 0 {
		return nil
	}
	out := make([]E, len(a)+len(b)-1)
	for i := range out {
		out[i] = F.Zero()
	}
	for i, x := range a {
		for j, y := range b {
			out[i+j] = F.Add(out[i+j], F.Mul(x, y))
		}
	}
	return trim(F, out)
}

// polyDivMod returns q and r with a = qb + r and deg r < deg b. The polynomial b is not zero.
func polyDivMod[E any](F hopf.Field[E], a, b []E) ([]E, []E) {
	r := append([]E(nil), a...)
	r = trim(F, r)
	if len(r) < len(b) {
		return nil, r
	}
	q := make([]E, len(r)-len(b)+1)
	for i := range q {
		q[i] = F.Zero()
	}
	lead := F.Inv(b[len(b)-1])
	for len(r) >= len(b) {
		d := len(r) - len(b)
		c := F.Mul(r[len(r)-1], lead)
		q[d] = c
		for i, y := range b {
			r[i+d] = F.Sub(r[i+d], F.Mul(c, y))
		}
		r = trim(F, r[:len(r)-1])
	}
	return trim(F, q), r
}

func monic[E any](F hopf.Field[E], p []E) []E {
	if len(p) == 0 {
		return p
	}
	c := F.Inv(p[len(p)-1])
	out := make([]E, len(p))
	for i, x := range p {
		out[i] = F.Mul(c, x)
	}
	return out
}

func polyGCD[E any](F hopf.Field[E], a, b []E) []E {
	a, b = trim(F, a), trim(F, b)
	for len(b) > 0 {
		_, r := polyDivMod(F, a, b)
		a, b = b, r
	}
	return monic(F, a)
}

// Deriv returns the formal derivative of p.
func Deriv[E any](F hopf.Field[E], p []E) []E {
	if len(p) <= 1 {
		return nil
	}
	out := make([]E, len(p)-1)
	for i := 1; i < len(p); i++ {
		out[i-1] = F.Mul(F.Int(int64(i)), p[i])
	}
	return trim(F, out)
}

// Radical returns the monic product of the distinct irreducible factors of a nonzero polynomial f. Over F_p a
// polynomial with the derivative 0 is h(x^p) = h(x)^p, since a^p = a for a in F_p, and it has the radical of h.
func Radical[E any](F hopf.Field[E], f []E) []E {
	f = monic(F, trim(F, f))
	if len(f) <= 1 {
		return []E{F.One()}
	}
	df := Deriv(F, f)
	if len(df) == 0 {
		p := int(F.Char())
		h := make([]E, (len(f)-1)/p+1)
		for i := range h {
			h[i] = f[i*p]
		}
		return Radical(F, h)
	}
	g := polyGCD(F, f, df)
	w, _ := polyDivMod(F, f, g)
	r := Radical(F, g)
	// The least common multiple of the squarefree polynomials w and r.
	q, _ := polyDivMod(F, polyMul(F, w, r), polyGCD(F, w, r))
	return monic(F, q)
}

// Identity returns the n x n identity matrix.
func Identity[E any](F hopf.Field[E], n int) Matrix[E] {
	out := make(Matrix[E], n)
	for i := range out {
		out[i] = make([]E, n)
		for j := range out[i] {
			out[i][j] = F.Zero()
		}
		out[i][i] = F.One()
	}
	return out
}

// Mul returns the product ab.
func Mul[E any](F hopf.Field[E], a, b Matrix[E]) Matrix[E] {
	n := len(a)
	out := make(Matrix[E], n)
	for i := range out {
		out[i] = make([]E, n)
		for j := range out[i] {
			s := F.Zero()
			for l := 0; l < n; l++ {
				s = F.Add(s, F.Mul(a[i][l], b[l][j]))
			}
			out[i][j] = s
		}
	}
	return out
}

// Sub returns a - b.
func Sub[E any](F hopf.Field[E], a, b Matrix[E]) Matrix[E] {
	out := make(Matrix[E], len(a))
	for i := range out {
		out[i] = make([]E, len(a))
		for j := range out[i] {
			out[i][j] = F.Sub(a[i][j], b[i][j])
		}
	}
	return out
}

// Transpose returns the transpose of a.
func Transpose[E any](F hopf.Field[E], a Matrix[E]) Matrix[E] {
	out := make(Matrix[E], len(a))
	for i := range out {
		out[i] = make([]E, len(a))
		for j := range out[i] {
			out[i][j] = a[j][i]
		}
	}
	return out
}

// Equal reports whether a = b.
func Equal[E any](F hopf.Field[E], a, b Matrix[E]) bool {
	for i := range a {
		for j := range a[i] {
			if !F.IsZero(F.Sub(a[i][j], b[i][j])) {
				return false
			}
		}
	}
	return true
}

// IsZero reports whether a = 0.
func IsZero[E any](F hopf.Field[E], a Matrix[E]) bool {
	for i := range a {
		for j := range a[i] {
			if !F.IsZero(a[i][j]) {
				return false
			}
		}
	}
	return true
}

// Power returns a^m for m >= 0.
func Power[E any](F hopf.Field[E], a Matrix[E], m int) Matrix[E] {
	out := Identity(F, len(a))
	b := a
	for m > 0 {
		if m&1 == 1 {
			out = Mul(F, out, b)
		}
		b = Mul(F, b, b)
		m >>= 1
	}
	return out
}

// Inverse returns the inverse of a by Gauss-Jordan elimination, and false when a is not invertible.
func Inverse[E any](F hopf.Field[E], a Matrix[E]) (Matrix[E], bool) {
	n := len(a)
	m := make(Matrix[E], n)
	id := Identity(F, n)
	for i := range m {
		m[i] = append(append([]E(nil), a[i]...), id[i]...)
	}
	for c := 0; c < n; c++ {
		piv := -1
		for r := c; r < n; r++ {
			if !F.IsZero(m[r][c]) {
				piv = r
				break
			}
		}
		if piv < 0 {
			return nil, false
		}
		m[c], m[piv] = m[piv], m[c]
		inv := F.Inv(m[c][c])
		for j := range m[c] {
			m[c][j] = F.Mul(inv, m[c][j])
		}
		for r := 0; r < n; r++ {
			if r == c || F.IsZero(m[r][c]) {
				continue
			}
			f := m[r][c]
			for j := range m[r] {
				m[r][j] = F.Sub(m[r][j], F.Mul(f, m[c][j]))
			}
		}
	}
	out := make(Matrix[E], n)
	for i := range out {
		out[i] = m[i][n:]
	}
	return out, true
}

// CharPoly returns the characteristic polynomial det(x - a), the constant term first. It uses the recursion of
// Samuelson and Berkowitz, which needs no division, so it works in each characteristic.
func CharPoly[E any](F hopf.Field[E], a Matrix[E]) []E {
	high := charHigh(F, a)
	out := make([]E, len(high))
	for i, c := range high {
		out[len(high)-1-i] = c
	}
	return out
}

// charHigh returns the coefficients of det(x - a), the leading coefficient first.
func charHigh[E any](F hopf.Field[E], a Matrix[E]) []E {
	n := len(a)
	if n == 0 {
		return []E{F.One()}
	}
	if n == 1 {
		return []E{F.One(), F.Neg(a[0][0])}
	}
	a1 := make(Matrix[E], n-1)
	for i := range a1 {
		a1[i] = a[i+1][1:]
	}
	c := charHigh(F, a1)
	v := make([]E, n+1)
	v[0], v[1] = F.One(), F.Neg(a[0][0])
	w := make([]E, n-1)
	for i := range w {
		w[i] = a[i+1][0]
	}
	for k := 2; k <= n; k++ {
		s := F.Zero()
		for i := range w {
			s = F.Add(s, F.Mul(a[0][i+1], w[i]))
		}
		v[k] = F.Neg(s)
		nw := make([]E, n-1)
		for i := range nw {
			t := F.Zero()
			for j := range w {
				t = F.Add(t, F.Mul(a1[i][j], w[j]))
			}
			nw[i] = t
		}
		w = nw
	}
	out := make([]E, n+1)
	for i := 0; i <= n; i++ {
		s := F.Zero()
		for j := 0; j < n; j++ {
			if i-j >= 0 && i-j <= n {
				s = F.Add(s, F.Mul(v[i-j], c[j]))
			}
		}
		out[i] = s
	}
	return out
}

// Eval returns p(a).
func Eval[E any](F hopf.Field[E], p []E, a Matrix[E]) Matrix[E] {
	n := len(a)
	out := make(Matrix[E], n)
	for i := range out {
		out[i] = make([]E, n)
		for j := range out[i] {
			out[i][j] = F.Zero()
		}
	}
	for d := len(p) - 1; d >= 0; d-- {
		out = Mul(F, out, a)
		for i := 0; i < n; i++ {
			out[i][i] = F.Add(out[i][i], p[d])
		}
	}
	return out
}

// IsSemisimple reports whether a is diagonalizable over an algebraic closure of the field, that is, whether the
// radical of its characteristic polynomial kills a.
func IsSemisimple[E any](F hopf.Field[E], a Matrix[E]) bool {
	return IsZero(F, Eval(F, Radical(F, CharPoly(F, a)), a))
}

// IsUnipotent reports whether (a - 1)^n = 0.
func IsUnipotent[E any](F hopf.Field[E], a Matrix[E]) bool {
	return IsZero(F, Power(F, Sub(F, a, Identity(F, len(a))), len(a)))
}

// ErrSingular is returned for a matrix that is not invertible.
var ErrSingular = errors.New("jordan: the matrix is not invertible")

// Decompose returns the semisimple part s and the unipotent part u of an invertible matrix g, with g = su = us.
// Let P be the radical of the characteristic polynomial of g. Newton's method S <- S - P(S) P'(S)^(-1), started at
// S = g, stops at a polynomial S in g with P(S) = 0 and S - g nilpotent. Over Q and F_p the polynomial P is prime
// to P', so P'(S) is invertible at each step.
func Decompose[E any](F hopf.Field[E], g Matrix[E]) (Matrix[E], Matrix[E], error) {
	n := len(g)
	if _, ok := Inverse(F, g); !ok {
		return nil, nil, ErrSingular
	}
	P := Radical(F, CharPoly(F, g))
	dP := Deriv(F, P)
	S := make(Matrix[E], n)
	for i := range S {
		S[i] = append([]E(nil), g[i]...)
	}
	for step := 0; ; step++ {
		PS := Eval(F, P, S)
		if IsZero(F, PS) {
			break
		}
		if step > 2*n+2 {
			return nil, nil, errors.New("jordan: Newton's method did not stop")
		}
		D, ok := Inverse(F, Eval(F, dP, S))
		if !ok {
			return nil, nil, errors.New("jordan: P'(S) is not invertible")
		}
		S = Sub(F, S, Mul(F, PS, D))
	}
	Si, ok := Inverse(F, S)
	if !ok {
		return nil, nil, ErrSingular
	}
	return S, Mul(F, Si, g), nil
}
