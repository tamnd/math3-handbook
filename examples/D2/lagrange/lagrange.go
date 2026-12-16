// Package lagrange holds the programs of Chapter 12 of D2: the coefficients
// of the series T with T = x phi(T) by the Lagrange inversion formula and by
// iteration, the number of labelled trees with given degrees, Łukasiewicz
// words of plane trees, and uniform random plane trees by the cycle lemma.
package lagrange

import (
	"math/big"
	"math/rand/v2"

	"github.com/tamnd/math3-handbook/examples/D2/involution"
	"github.com/tamnd/math3-handbook/examples/D2/series"
)

// pad returns a copy of a with the length n, cut or filled with zeros.
func pad(a series.Series, n int) series.Series {
	s := series.Zero(n)
	for i := 0; i < n && i < len(a); i++ {
		s[i].Set(a[i])
	}
	return s
}

// Coeffs returns the series T modulo x^n, where T = x phi(T), by the
// Lagrange inversion formula t_m = (1/m) [w^(m-1)] phi(w)^m (alg:lgi-lagrange).
func Coeffs(phi series.Series, n int) series.Series {
	return Powers(phi, 1, n)
}

// Powers returns T^k modulo x^n, for k >= 1, by the formula
// [x^m] T^k = (k/m) [w^(m-k)] phi(w)^m for m >= k (thm:lgi-lagrange-powers).
func Powers(phi series.Series, k, n int) series.Series {
	ph := pad(phi, n)
	t := series.Zero(n)
	// region formula
	p := series.One(n) // p = phi^m, known modulo w^n
	for m := 1; m < n; m++ {
		p = series.Mul(p, ph)
		if m >= k {
			t[m].Mul(p[m-k], big.NewRat(int64(k), int64(m)))
		}
	}
	// endregion
	return t
}

// Iterate returns the series T_0 = 0, T_1, ..., T_steps modulo x^n, where
// T_(j+1) = x phi(T_j). The series T_j agrees with T up to x^j.
func Iterate(phi series.Series, n, steps int) []series.Series {
	ph := pad(phi, n)
	t := series.Zero(n)
	out := []series.Series{t}
	for j := 0; j < steps; j++ {
		c := series.Compose(ph, t)
		next := series.Zero(n)
		for i := 1; i < n; i++ {
			next[i].Set(c[i-1])
		}
		t = next
		out = append(out, t)
	}
	return out
}

// LabelledDegrees returns the number of trees on the vertices 1, ..., n in
// which the vertex i has the degree d[i-1]: (n-2)!/((d_1-1)! ... (d_n-1)!) when
// every d_i >= 1 and the sum is 2n-2, and 0 otherwise (thm:lgi-labelled-degrees).
func LabelledDegrees(d []int) *big.Int {
	n := len(d)
	sum := 0
	for _, x := range d {
		if x < 1 {
			return new(big.Int)
		}
		sum += x
	}
	if n < 2 || sum != 2*n-2 {
		return new(big.Int)
	}
	// region degrees
	a := new(big.Int).MulRange(1, int64(n-2)) // (n-2)!
	for _, x := range d {
		a.Quo(a, new(big.Int).MulRange(1, int64(x-1)))
	}
	// endregion
	return a
}

// Lukasiewicz returns the outdegrees of the nodes of the plane tree t in
// preorder: the root, then the subtrees from left to right.
func Lukasiewicz(t *involution.Tree) []int {
	var w []int
	var walk func(t *involution.Tree)
	walk = func(t *involution.Tree) {
		w = append(w, len(t.Kids))
		for _, k := range t.Kids {
			walk(k)
		}
	}
	walk(t)
	return w
}

// IsTreeWord reports whether d is the Łukasiewicz word of a plane tree: the
// number of subtrees still to be read, 1 + (d_1 - 1) + ... + (d_j - 1), stays
// positive for j < n and is 0 for j = n (prop:lgi-lukasiewicz).
func IsTreeWord(d []int) bool {
	open := 1
	for j, x := range d {
		if x < 0 || open <= 0 {
			return false
		}
		open += x - 1
		if open == 0 && j < len(d)-1 {
			return false
		}
	}
	return len(d) > 0 && open == 0
}

// Tree returns the plane tree with the Łukasiewicz word d, which must be a
// tree word.
func Tree(d []int) *involution.Tree {
	i := 0
	var read func() *involution.Tree
	read = func() *involution.Tree {
		t := &involution.Tree{}
		c := d[i]
		i++
		for range c {
			t.Kids = append(t.Kids, read())
		}
		return t
	}
	return read()
}

// RandomPlaneTree returns the Łukasiewicz word of a uniform random plane
// tree with n >= 1 nodes (alg:lgi-random-tree). It draws a uniform word of n
// numbers d_i >= 0 with the sum n - 1, as n - 1 stars and n - 1 bars, and
// turns it into the one rotation that is a tree word with the cycle lemma.
func RandomPlaneTree(n int, r *rand.Rand) []int {
	// region random-tree
	star := make([]bool, 2*n-2)
	for _, p := range r.Perm(2*n - 2)[:n-1] {
		star[p] = true
	}
	d := make([]int, n)
	i := 0
	for _, s := range star {
		if s {
			d[i]++
		} else {
			i++
		}
	}
	x := make([]int, n) // the steps 1 - d, read backwards
	for j := range x {
		x[j] = 1 - d[n-1-j]
	}
	g := involution.GoodShifts(x)[0] // exactly one good rotation, as the sum is 1
	w := make([]int, n)
	for j := range w { // rotate x by g, then read it backwards again
		w[n-1-j] = 1 - x[(g+j)%n]
	}
	// endregion
	return w
}

// Leaves returns the number of leaves of the tree with the Łukasiewicz word d.
func Leaves(d []int) int {
	k := 0
	for _, x := range d {
		if x == 0 {
			k++
		}
	}
	return k
}
