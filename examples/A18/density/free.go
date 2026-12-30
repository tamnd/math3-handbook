package density

import (
	"math/big"
	"strings"
)

// The free algebra k<x, y> acts on the space V with the basis e_1, e_2, e_3, ... by
//
//	x e_1 = 0,  x e_i = e_(i-1) for i >= 2,  y e_i = e_(i^2 + 1).
//
// A word in x and y is written as a string and acts from the right end: "xy" first applies y, then x. A word sends a
// basis vector to a basis vector or to 0, so it acts on the indices as a partial map.

// Act returns the index j with w e_i = e_j, or 0 when w e_i = 0.
func Act(w string, i int64) int64 {
	for k := len(w) - 1; k >= 0; k-- {
		switch w[k] {
		case 'x':
			if i <= 1 {
				return 0
			}
			i--
		case 'y':
			i = i*i + 1
		}
	}
	return i
}

// IntPoly is a polynomial with integer coefficients, constant term first.
type IntPoly []*big.Int

func (f IntPoly) key() string {
	var s strings.Builder
	for _, c := range f {
		s.WriteString(c.String())
		s.WriteByte(',')
	}
	return s.String()
}

// Eval returns f(i).
func (f IntPoly) Eval(i int64) *big.Int {
	out := new(big.Int)
	t := big.NewInt(i)
	for k := len(f) - 1; k >= 0; k-- {
		out.Mul(out, t)
		out.Add(out, f[k])
	}
	return out
}

func square(f IntPoly) IntPoly {
	h := make(IntPoly, 2*len(f)-1)
	for i := range h {
		h[i] = new(big.Int)
	}
	for i := range f {
		for j := range f {
			h[i+j].Add(h[i+j], new(big.Int).Mul(f[i], f[j]))
		}
	}
	return h
}

// IndexPoly returns the polynomial p_w with w e_i = e_(p_w(i)) for every i > len(w). The letter x is the map
// s(i) = i - 1 and the letter y is q(i) = i^2 + 1, and p_w is their composite in the order of the word. For i > len(w)
// the index before each x is at least 2, so no x meets e_1.
func IndexPoly(w string) IntPoly {
	f := IntPoly{big.NewInt(0), big.NewInt(1)} // the identity i
	for k := len(w) - 1; k >= 0; k-- {
		switch w[k] {
		case 'x':
			f[0] = new(big.Int).Sub(f[0], big.NewInt(1))
		case 'y':
			f = square(f)
			f[0] = new(big.Int).Add(f[0], big.NewInt(1))
		}
	}
	return f
}

// Words lists the words in x and y of length at most n, the empty word first.
func Words(n int) []string {
	out := []string{""}
	level := []string{""}
	for k := 1; k <= n; k++ {
		var next []string
		for _, w := range level {
			next = append(next, w+"x", w+"y")
		}
		out = append(out, next...)
		level = next
	}
	return out
}

// DistinctPolys reports whether the polynomials p_w of the words are pairwise distinct.
func DistinctPolys(ws []string) bool {
	seen := map[string]bool{}
	for _, w := range ws {
		k := IndexPoly(w).key()
		if seen[k] {
			return false
		}
		seen[k] = true
	}
	return true
}

// SeparatingIndex returns the least i > the length of every word such that the indices w e_i are pairwise distinct.
// At such an i a nonzero combination sum c_w w sends e_i to sum c_w e_(p_w(i)), which is not 0.
func SeparatingIndex(ws []string) int64 {
	n := 0
	for _, w := range ws {
		n = max(n, len(w))
	}
	for i := int64(n + 1); ; i++ {
		seen := map[string]bool{}
		ok := true
		for _, w := range ws {
			k := IndexPoly(w).Eval(i).String()
			if seen[k] {
				ok = false
				break
			}
			seen[k] = true
		}
		if ok {
			return i
		}
	}
}

// Vec is a vector of V: Vec[i] is the coefficient of e_i, with Vec[0] unused.
type Vec map[int64]*big.Rat

// ApplyWord returns w v. Indices beyond limit are not followed: the caller keeps them below it.
func ApplyWord(w string, v Vec) Vec {
	out := Vec{}
	for i, c := range v {
		if c.Sign() == 0 {
			continue
		}
		j := Act(w, i)
		if j == 0 {
			continue
		}
		if out[j] == nil {
			out[j] = new(big.Rat)
		}
		out[j].Add(out[j], c)
	}
	for j, c := range out {
		if c.Sign() == 0 {
			delete(out, j)
		}
	}
	return out
}

// ToE1 returns the word x^(n-1), where n is the largest index of v. It sends v to a_n e_1.
func ToE1(v Vec) string {
	var n int64
	for i, c := range v {
		if c.Sign() != 0 && i > n {
			n = i
		}
	}
	return strings.Repeat("x", int(n-1))
}

// FromE1 returns a word that sends e_1 to e_m: x^(t_j - m) y^j, where t_0 = 1, t_(j+1) = t_j^2 + 1 and j is the
// least index with t_j >= m.
func FromE1(m int64) string {
	t, j := int64(1), 0
	for t < m {
		t = t*t + 1
		j++
	}
	return strings.Repeat("x", int(t-m)) + strings.Repeat("y", j)
}
