// Package products builds direct and semidirect products of finite groups,
// as in Chapter 7 of A3. A factor is given by its Cayley table, with the
// identity at index 0, and an action of H on N is given by a table of
// automorphisms of N, one row for each element of H.
package products

import (
	"fmt"

	"github.com/tamnd/math3-handbook/examples/A3/cayley"
)

// Pair is the element (n, h) of a product of N and H, as indices into the
// tables of the factors.
type Pair struct{ N, H int }

// Semidirect is the semidirect product of N and H by the action Phi:
// Phi[h][n] is the image of n under the automorphism phi_h.
type Semidirect struct {
	N, H [][]int
	Phi  [][]int
}

// Mul returns the product of x and y in the semidirect product
// (alg:sdp-multiply): (n1, h1)(n2, h2) = (n1 phi_h1(n2), h1 h2).
func (s *Semidirect) Mul(x, y Pair) Pair {
	// region multiply
	n := s.N[x.N][s.Phi[x.H][y.N]] // n1 phi_h1(n2)
	h := s.H[x.H][y.H]             // h1 h2
	return Pair{n, h}
	// endregion
}

// Inv returns the inverse of x: (phi_h^-1(n^-1), h^-1).
func (s *Semidirect) Inv(x Pair) Pair {
	hi := inverse(s.H, x.H)
	return Pair{s.Phi[hi][inverse(s.N, x.N)], hi}
}

func inverse(t [][]int, a int) int {
	for b := range t {
		if t[a][b] == 0 {
			return b
		}
	}
	panic("products: no inverse")
}

// Trivial returns the action of a group of order h on a group of order n
// in which every element acts as the identity. With it, the semidirect
// product is the direct product.
func Trivial(n, h int) [][]int {
	phi := make([][]int, h)
	for i := range phi {
		phi[i] = make([]int, n)
		for x := range phi[i] {
			phi[i][x] = x
		}
	}
	return phi
}

// Direct returns the direct product of the groups with tables g and h.
func Direct(g, h [][]int) *Semidirect {
	return &Semidirect{N: g, H: h, Phi: Trivial(len(g), len(h))}
}

// Cyclic returns the table of Z/n, the residues 0, ..., n-1 under addition.
func Cyclic(n int) [][]int {
	t := make([][]int, n)
	for i := range t {
		t[i] = make([]int, n)
		for j := range t[i] {
			t[i][j] = (i + j) % n
		}
	}
	return t
}

// Power returns the action of Z/m on Z/n in which h acts as multiplication
// by a^h modulo n. It is an action by automorphisms when gcd(a, n) = 1 and
// a^m = 1 modulo n; Check tests this.
func Power(n, m, a int) [][]int {
	phi := make([][]int, m)
	c := 1 % n
	for h := range phi {
		phi[h] = make([]int, n)
		for x := range phi[h] {
			phi[h][x] = c * x % n
		}
		c = c * a % n
	}
	return phi
}

// Check reports an error unless each phi_h is an automorphism of N and
// h -> phi_h is a homomorphism, that is, phi_e is the identity and
// phi_(h1 h2) = phi_h1 phi_h2.
func (s *Semidirect) Check() error {
	n := len(s.N)
	for h, f := range s.Phi {
		seen := make([]bool, n)
		for _, y := range f {
			if seen[y] {
				return fmt.Errorf("phi_%d is not a bijection", h)
			}
			seen[y] = true
		}
		for a := 0; a < n; a++ {
			for b := 0; b < n; b++ {
				if f[s.N[a][b]] != s.N[f[a]][f[b]] {
					return fmt.Errorf("phi_%d does not keep the product of %d and %d", h, a, b)
				}
			}
		}
	}
	for x := 0; x < n; x++ {
		if s.Phi[0][x] != x {
			return fmt.Errorf("phi_e moves %d", x)
		}
	}
	for h1 := range s.Phi {
		for h2 := range s.Phi {
			for x := 0; x < n; x++ {
				if s.Phi[s.H[h1][h2]][x] != s.Phi[h1][s.Phi[h2][x]] {
					return fmt.Errorf("phi is not a homomorphism at %d, %d", h1, h2)
				}
			}
		}
	}
	return nil
}

// Group returns the product as a group in the sense of the package cayley,
// with all |N| |H| pairs as elements.
func (s *Semidirect) Group() *cayley.Group[Pair] {
	var gens []Pair
	for h := range s.H {
		for n := range s.N {
			gens = append(gens, Pair{n, h})
		}
	}
	key := func(p Pair) string { return fmt.Sprint(p.N, ",", p.H) }
	return cayley.Closure(Pair{0, 0}, gens, s.Mul, key)
}

// Associative reports whether the table t is associative. A table built by
// Mul from a valid action always is (thm:sdp-semidirect-group).
func Associative(t [][]int) bool {
	for a := range t {
		for b := range t {
			for c := range t {
				if t[t[a][b]][c] != t[a][t[b][c]] {
					return false
				}
			}
		}
	}
	return true
}

// Center returns the number of elements of the group with table t that
// commute with every element.
func Center(t [][]int) int {
	z := 0
	for a := range t {
		ok := true
		for b := range t {
			if t[a][b] != t[b][a] {
				ok = false
				break
			}
		}
		if ok {
			z++
		}
	}
	return z
}
