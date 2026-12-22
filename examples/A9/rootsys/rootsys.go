// Package rootsys builds root systems from their simple roots by reflections, and finds the positive roots and the
// simple roots that belong to a regular vector. All arithmetic is exact, with math/big.Rat.
package rootsys

import (
	"errors"
	"fmt"
	"math/big"
	"strings"
)

// This file serves A9, Chapter 7, "Root systems".

// Vec is a vector with rational coordinates.
type Vec []*big.Rat

var one = big.NewRat(1, 1)

// NewVec returns the vector with the coordinates xs[i]/den.
func NewVec(den int64, xs ...int64) Vec {
	v := make(Vec, len(xs))
	for i, x := range xs {
		v[i] = big.NewRat(x, den)
	}
	return v
}

func (v Vec) key() string {
	s := make([]string, len(v))
	for i, x := range v {
		s[i] = x.RatString()
	}
	return strings.Join(s, " ")
}

// plus returns v + c w.
func (v Vec) plus(w Vec, c *big.Rat) Vec {
	u := make(Vec, len(v))
	for i := range v {
		u[i] = new(big.Rat).Mul(c, w[i])
		u[i].Add(u[i], v[i])
	}
	return u
}

// Dot returns the standard inner product of v and w.
func Dot(v, w Vec) *big.Rat {
	s := new(big.Rat)
	for i := range v {
		s.Add(s, new(big.Rat).Mul(v[i], w[i]))
	}
	return s
}

// Pairing returns 2(v, a)/(a, a) for a nonzero vector a.
func Pairing(v, a Vec) *big.Rat {
	p := new(big.Rat).Quo(Dot(v, a), Dot(a, a))
	return p.Add(p, p)
}

// Reflect returns the image of v under the reflection in the hyperplane orthogonal to a.
func Reflect(v, a Vec) Vec {
	return v.plus(a, new(big.Rat).Neg(Pairing(v, a)))
}

// Closure returns the root system with the given simple roots. They must be a base of a root system: for other vectors
// the loop need not stop.
func Closure(simple []Vec) []Vec {
	found := map[string]bool{}
	var roots []Vec
	for _, a := range simple {
		found[a.key()] = true
		roots = append(roots, a)
	}
	// region closure
	for i := 0; i < len(roots); i++ {
		for _, a := range simple {
			r := Reflect(roots[i], a) // s_a applied to the root
			if !found[r.key()] {
				found[r.key()] = true
				roots = append(roots, r)
			}
		}
	}
	// endregion
	return roots
}

// ErrNotRegular is the error of Positive for a vector that is orthogonal to a root.
var ErrNotRegular = errors.New("rootsys: the vector is orthogonal to a root")

// Positive returns the roots b with (b, gamma) > 0, for a regular vector gamma.
func Positive(roots []Vec, gamma Vec) ([]Vec, error) {
	var pos []Vec
	for _, b := range roots {
		switch Dot(b, gamma).Sign() {
		case 0:
			return nil, ErrNotRegular
		case 1:
			pos = append(pos, b)
		}
	}
	return pos, nil
}

// Simple returns the elements of pos that are not a sum of two elements of pos.
func Simple(pos []Vec) (simple []Vec) {
	// region simple
	sum := map[string]bool{}
	for _, a := range pos {
		for _, b := range pos {
			sum[a.plus(b, one).key()] = true
		}
	}
	for _, b := range pos {
		if !sum[b.key()] {
			simple = append(simple, b)
		}
	}
	// endregion
	return simple
}

// HeightVector returns the vector gamma in the span of the simple roots with (gamma, a) = 1 for each simple root a. The
// inner product of a root with gamma is its height.
func HeightVector(simple []Vec) Vec {
	n := len(simple)
	m := make([]Vec, n) // the Gram matrix of the simple roots, with a last column of ones
	for i, a := range simple {
		m[i] = make(Vec, n+1)
		for j, b := range simple {
			m[i][j] = Dot(a, b)
		}
		m[i][n] = new(big.Rat).Set(one)
	}
	// A Gram matrix of independent vectors is positive definite, so no pivot is zero.
	for i := range m {
		inv := new(big.Rat).Inv(m[i][i])
		for j := range m[i] {
			m[i][j] = new(big.Rat).Mul(inv, m[i][j])
		}
		for k := range m {
			if k != i {
				m[k] = m[k].plus(m[i], new(big.Rat).Neg(m[k][i]))
			}
		}
	}
	gamma := simple[0].plus(simple[0], big.NewRat(-1, 1))
	for i, a := range simple {
		gamma = gamma.plus(a, m[i][n])
	}
	return gamma
}

// HeightCounts returns the numbers of positive roots of height 1, 2, 3, ... for the given simple roots.
func HeightCounts(simple []Vec) []int {
	gamma := HeightVector(simple)
	pos, err := Positive(Closure(simple), gamma)
	if err != nil {
		panic(fmt.Sprint("not a base: ", err))
	}
	var counts []int
	for _, b := range pos {
		h := int(Dot(b, gamma).Num().Int64())
		for len(counts) < h {
			counts = append(counts, 0)
		}
		counts[h-1]++
	}
	return counts
}

// chain returns e_1 - e_2, ..., e_(n-1) - e_n in Q^n.
func chain(n int) []Vec {
	var s []Vec
	for i := 0; i+1 < n; i++ {
		x := make([]int64, n)
		x[i], x[i+1] = 1, -1
		s = append(s, NewVec(1, x...))
	}
	return s
}

// SimpleA returns the base of A_n in Q^(n+1), for n >= 1.
func SimpleA(n int) []Vec { return chain(n + 1) }

// SimpleB returns the base of B_n in Q^n, for n >= 1.
func SimpleB(n int) []Vec {
	x := make([]int64, n)
	x[n-1] = 1
	return append(chain(n), NewVec(1, x...))
}

// SimpleC returns the base of C_n in Q^n, for n >= 1.
func SimpleC(n int) []Vec {
	x := make([]int64, n)
	x[n-1] = 2
	return append(chain(n), NewVec(1, x...))
}

// SimpleD returns the base of D_n in Q^n, for n >= 2.
func SimpleD(n int) []Vec {
	x := make([]int64, n)
	x[n-2], x[n-1] = 1, 1
	return append(chain(n), NewVec(1, x...))
}

// SimpleG2 returns the base of G_2 in Q^3 with the first simple root short.
func SimpleG2() []Vec {
	return []Vec{NewVec(1, 1, -1, 0), NewVec(1, -2, 1, 1)}
}

// SimpleF4 returns the base of F_4 in Q^4. The vectors are data here; Chapter 9 constructs this root system.
func SimpleF4() []Vec {
	return []Vec{NewVec(1, 0, 1, -1, 0), NewVec(1, 0, 0, 1, -1), NewVec(1, 0, 0, 0, 1), NewVec(2, 1, -1, -1, -1)}
}

// SimpleE returns the base of E_n in Q^8, for n = 6, 7, 8: the first n simple roots of E_8.
// The vectors are data here; Chapter 9 constructs these root systems.
func SimpleE(n int) []Vec {
	s := []Vec{NewVec(2, 1, -1, -1, -1, -1, -1, -1, 1), NewVec(1, 1, 1, 0, 0, 0, 0, 0, 0)}
	for i := 0; i < 6; i++ {
		x := make([]int64, 8)
		x[i], x[i+1] = -1, 1
		s = append(s, NewVec(1, x...))
	}
	return s[:n]
}
