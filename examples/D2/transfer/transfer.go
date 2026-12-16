// Package transfer holds the programs of Chapter 6 of D2: the polynomial
// det(I - xA) by the Faddeev-LeVerrier recurrence, the coefficients of a
// rational generating function, the walks of a weighted graph, the transfer
// matrix of the domino tilings of an m by n board, and the automaton, the
// correlation polynomial and the waiting time of a pattern in words.
package transfer

import (
	"math/big"

	"github.com/tamnd/math3-handbook/examples/D2/poly"
)

// Matrix is a square matrix with integer entries; A[i][j] is the number (or
// the total weight) of the edges from state i to state j.
type Matrix [][]int64

// Power returns the entries of A^n as big integers.
func Power(A Matrix, n int) [][]*big.Int {
	m := len(A)
	P := make([][]*big.Int, m)
	for i := range P {
		P[i] = make([]*big.Int, m)
		for j := range P[i] {
			P[i][j] = new(big.Int)
		}
		P[i][i].SetInt64(1)
	}
	for ; n > 0; n-- {
		Q := make([][]*big.Int, m)
		for i := range Q {
			Q[i] = make([]*big.Int, m)
			for j := range Q[i] {
				s := new(big.Int)
				for k := range m {
					s.Add(s, new(big.Int).Mul(P[i][k], big.NewInt(A[k][j])))
				}
				Q[i][j] = s
			}
		}
		P = Q
	}
	return P
}

// DetIMinusXA returns the polynomial det(I - xA). It follows the
// Faddeev-LeVerrier recurrence over the rationals: the coefficient of x^k
// is -tr(A M_k)/k, where M_1 = I and M_{k+1} = A M_k + c_k I.
func DetIMinusXA(A Matrix) poly.Poly {
	m := len(A)
	M := make([][]*big.Rat, m)
	for i := range M {
		M[i] = make([]*big.Rat, m)
		for j := range M[i] {
			M[i][j] = new(big.Rat)
		}
		M[i][i].SetInt64(1)
	}
	c := make([]*big.Rat, m+1)
	c[0] = big.NewRat(1, 1)
	// region faddeev
	for k := 1; k <= m; k++ {
		AM := make([][]*big.Rat, m)
		tr := new(big.Rat)
		for i := range m {
			AM[i] = make([]*big.Rat, m)
			for j := range m {
				s := new(big.Rat)
				for l := range m {
					a := new(big.Rat).SetInt64(A[i][l])
					s.Add(s, a.Mul(a, M[l][j]))
				}
				AM[i][j] = s
			}
			tr.Add(tr, AM[i][i])
		}
		c[k] = tr.Neg(tr.Quo(tr, big.NewRat(int64(k), 1)))
		for i := range m {
			AM[i][i].Add(AM[i][i], c[k])
		}
		M = AM
	}
	// endregion
	p := make(poly.Poly, m+1)
	for k, r := range c {
		if !r.IsInt() {
			panic("transfer: a coefficient of det(I - xA) is not an integer")
		}
		p[k] = new(big.Int).Set(r.Num())
	}
	return poly.Add(p, poly.Poly{})
}

// Series returns the coefficients of x^0, ..., x^n in P(x)/Q(x), where the
// constant term of Q is 1.
func Series(P, Q poly.Poly, n int) []*big.Int {
	if Q.Coeff(0).Cmp(big.NewInt(1)) != 0 {
		panic("transfer: the constant term of the denominator is not 1")
	}
	a := make([]*big.Int, n+1)
	for k := range a {
		s := P.Coeff(k)
		for j := 1; j <= k && j <= Q.Deg(); j++ {
			s.Sub(s, new(big.Int).Mul(Q.Coeff(j), a[k-j]))
		}
		a[k] = s
	}
	return a
}

// WalkGF returns P and Q with sum_n (A^n)_{ij} x^n = P(x)/Q(x), where
// Q = det(I - xA). The numerator is Q times the series of the walks, cut
// at the degree m - 1, as Cramer's rule says.
func WalkGF(A Matrix, i, j int) (P, Q poly.Poly) {
	m := len(A)
	Q = DetIMinusXA(A)
	w := make(poly.Poly, m)
	for k := range m {
		w[k] = Power(A, k)[i][j]
	}
	prod := poly.Mul(Q, poly.Add(w, poly.Poly{}))
	P = make(poly.Poly, m)
	for k := range m {
		P[k] = prod.Coeff(k)
	}
	return poly.Add(P, poly.Poly{}), Q
}

// DominoMatrix returns the transfer matrix of the domino tilings of a board
// with m rows. A state is the set of cells of a column that the dominoes of
// the previous column already cover, as a bit mask; the entry (s, t) counts
// the ways to fill the column in state s that leave the next column in
// state t.
func DominoMatrix(m int) Matrix {
	T := make(Matrix, 1<<m)
	for s := range T {
		T[s] = make([]int64, 1<<m)
		// region domino
		var fill func(r, next int)
		fill = func(r, next int) {
			switch {
			case r == m:
				T[s][next]++
			case s&(1<<r) != 0: // covered from the left
				fill(r+1, next)
			default:
				// a horizontal domino reaches into the next column
				fill(r+1, next|1<<r)
				// a vertical domino covers the rows r and r + 1
				if r+1 < m && s&(1<<(r+1)) == 0 {
					fill(r+2, next)
				}
			}
		}
		fill(0, 0)
		// endregion
	}
	return T
}

// Domino returns the number of domino tilings of an m by n board, the entry
// (0, 0) of the n-th power of the transfer matrix.
func Domino(m, n int) *big.Int {
	T := DominoMatrix(m)
	v := make([]*big.Int, len(T))
	for s := range v {
		v[s] = new(big.Int)
	}
	v[0].SetInt64(1)
	for range n {
		w := make([]*big.Int, len(T))
		for t := range w {
			w[t] = new(big.Int)
		}
		for s := range T {
			for t, c := range T[s] {
				if c != 0 && v[s].Sign() != 0 {
					w[t].Add(w[t], new(big.Int).Mul(v[s], big.NewInt(c)))
				}
			}
		}
		v = w
	}
	return v[0]
}

// Automaton returns the automaton that reads words over the given alphabet
// and finds the pattern w. The state q < len(w) is the length of the longest
// suffix of the word read so far that is a prefix of w; the state len(w)
// means that w has occurred, and it is final and absorbing. The failure
// links are those of Knuth, Morris and Pratt.
func Automaton(w, alphabet string) [][]int {
	k := len(w)
	delta := make([][]int, k+1)
	// region kmp
	fail := 0 // the state of the automaton on w[1:q]
	for q := 0; q <= k; q++ {
		delta[q] = make([]int, len(alphabet))
		for a := range alphabet {
			switch {
			case q == k:
				delta[q][a] = k
			case w[q] == alphabet[a]:
				delta[q][a] = q + 1
			case q == 0:
				delta[q][a] = 0
			default:
				delta[q][a] = delta[fail][a]
			}
		}
		if q > 0 && q < k {
			fail = delta[fail][indexOf(alphabet, w[q])]
		}
	}
	// endregion
	return delta
}

func indexOf(alphabet string, b byte) int {
	for i := range alphabet {
		if alphabet[i] == b {
			return i
		}
	}
	panic("transfer: a letter of the pattern is not in the alphabet")
}

// Avoid returns the numbers of words of length 0, ..., n over the alphabet
// that do not contain w as a factor, by walks in the automaton.
func Avoid(w, alphabet string, n int) []*big.Int {
	delta := Automaton(w, alphabet)
	k := len(w)
	v := make([]*big.Int, k)
	for q := range v {
		v[q] = new(big.Int)
	}
	v[0].SetInt64(1)
	out := make([]*big.Int, n+1)
	for i := 0; ; i++ {
		s := new(big.Int)
		for _, x := range v {
			s.Add(s, x)
		}
		out[i] = s
		if i == n {
			return out
		}
		u := make([]*big.Int, k)
		for q := range u {
			u[q] = new(big.Int)
		}
		for q := range k {
			for _, r := range delta[q] {
				if r < k {
					u[r].Add(u[r], v[q])
				}
			}
		}
		v = u
	}
}

// Correlation returns the correlation polynomial of w: the coefficient of
// x^i is 1 when w shifted by i places agrees with itself on the overlap,
// that is, when w[i:] is a prefix of w.
func Correlation(w string) poly.Poly {
	c := make([]int64, len(w))
	for i := range w {
		if w[i:] == w[:len(w)-i] {
			c[i] = 1
		}
	}
	return poly.New(c...)
}

// AvoidGF returns P and Q with P/Q the generating function of the words over
// an alphabet of q letters that avoid w: P = c(x) and
// Q = x^k + (1 - qx) c(x), by the theorem of Guibas and Odlyzko.
func AvoidGF(w string, q int64) (P, Q poly.Poly) {
	c := Correlation(w)
	return c, poly.Add(poly.Monomial(1, len(w)), poly.Mul(poly.New(1, -q), c))
}

// WaitingTime returns the average number of letters, drawn at random from an
// alphabet of q letters, until w first occurs: q^k c(1/q).
func WaitingTime(w string, q int64) *big.Int {
	k := len(w)
	s := new(big.Int)
	c := Correlation(w)
	for i := range k {
		if c.Coeff(i).Sign() != 0 {
			s.Add(s, new(big.Int).Exp(big.NewInt(q), big.NewInt(int64(k-i)), nil))
		}
	}
	return s
}

// Conway returns the number sum 2^(m-1) over the m in 1, ..., k for which the
// last m letters of a are the first m letters of b, for words of length k.
func Conway(a, b string) int64 {
	var s int64
	for m := 1; m <= len(a); m++ {
		if a[len(a)-m:] == b[:m] {
			s += 1 << (m - 1)
		}
	}
	return s
}

// PenneyOdds returns the odds p : r that the pattern b occurs before the
// pattern a in fair coin flips, by Conway's rule (AA - AB) : (BB - BA).
func PenneyOdds(a, b string) (p, r int64) {
	return Conway(a, a) - Conway(a, b), Conway(b, b) - Conway(b, a)
}
