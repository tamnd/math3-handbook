// Package characters computes multiplicities, dimensions and characters of irreducible modules of finite dimension.
package characters

// This file serves A9, Chapter 12, "The Weyl character formula".

import (
	"fmt"
	"math/big"

	"github.com/tamnd/math3-handbook/examples/A9/algebras"
	"github.com/tamnd/math3-handbook/examples/A9/weights"
	"github.com/tamnd/math3-handbook/examples/A9/weyl"
)

// A weight is given by its values p[j] on the coroots of the simple roots, and a sum of roots by its coefficients a[j] on
// the simple roots. The simple root i is the row c[i] as a weight. The diagram of c is connected.

// system holds the positive roots in both forms and the squared lengths of the simple roots.
type system struct {
	c        algebras.Cartan
	positive [][]int // coefficients on the simple roots
	asWeight [][]int // the same roots as weights
	lengths  []int   // (alpha_j, alpha_j)/2, scaled so that the smallest is 1
}

func newSystem(c algebras.Cartan) system {
	s := system{c: c, positive: c.PositiveRoots()}
	for _, d := range c.SquaredLengths() {
		s.lengths = append(s.lengths, int(d.Num().Int64())) // 1, 2 or 3
	}
	for _, a := range s.positive {
		p := make([]int, len(c))
		for i, k := range a {
			for j := range p {
				p[j] += k * c[i][j]
			}
		}
		s.asWeight = append(s.asWeight, p)
	}
	return s
}

// form returns (p, a) for a weight p and a sum of roots a. In this scale (omega_j, alpha_j) = lengths[j].
func (s system) form(p, a []int) int {
	sum := 0
	for j := range p {
		sum += p[j] * a[j] * s.lengths[j]
	}
	return sum
}

func plus(p, q []int) []int {
	r := make([]int, len(p))
	for i := range p {
		r[i] = p[i] + q[i]
	}
	return r
}

// top returns the dominant weight in the orbit of p.
func top(c algebras.Cartan, p []int) []int {
	for i := 0; i < len(p); {
		if p[i] < 0 {
			p, i = weyl.Reflect(c, p, i), 0
		} else {
			i++
		}
	}
	return p
}

// step is a dominant weight mu, with the coefficients of lambda - mu on the simple roots.
type step struct{ mu, gamma []int }

// below returns the dominant weights mu <= lambda, by increasing height of lambda - mu. It walks through all weights of
// L(lambda), one simple root at a time.
func below(c algebras.Cartan, lambda []int) []step {
	var dominant []step
	list, found := []step{{lambda, make([]int, len(lambda))}}, map[string]bool{fmt.Sprint(lambda): true}
	for n := 0; n < len(list); n++ {
		isDominant := true
		for j, a := range list[n].mu {
			isDominant = isDominant && a >= 0
			if a <= 0 {
				continue
			}
			mu, gamma := make([]int, len(lambda)), append([]int(nil), list[n].gamma...)
			for k := range mu {
				mu[k] = list[n].mu[k] - c[j][k]
			}
			gamma[j]++
			if !found[fmt.Sprint(mu)] {
				found[fmt.Sprint(mu)] = true
				list = append(list, step{mu, gamma})
			}
		}
		if isDominant {
			dominant = append(dominant, list[n])
		}
	}
	return dominant
}

// Freudenthal returns the multiplicities of the dominant weights of L(lambda), with the keys printed by fmt.Sprint.
func Freudenthal(c algebras.Cartan, lambda []int) map[string]int {
	s, dominant := newSystem(c), below(c, lambda)
	// region freudenthal
	m := map[string]int{fmt.Sprint(lambda): 1}
	for _, x := range dominant[1:] { // from the top down
		sum := 0
		for k, alpha := range s.positive {
			nu := plus(x.mu, s.asWeight[k])
			for m[fmt.Sprint(top(c, nu))] > 0 { // nu is a weight
				sum += 2 * s.form(nu, alpha) * m[fmt.Sprint(top(c, nu))]
				nu = plus(nu, s.asWeight[k])
			}
		}
		factor := 0 // (lambda + mu + 2 rho, lambda - mu)
		for j, g := range x.gamma {
			factor += (lambda[j] + x.mu[j] + 2) * g * s.lengths[j]
		}
		m[fmt.Sprint(x.mu)] = sum / factor
	}
	return m
	// endregion
}

// Dimension returns the dimension of L(lambda) by Weyl's formula.
func Dimension(c algebras.Cartan, lambda []int) *big.Rat {
	s := newSystem(c)
	// region dimension
	d := big.NewRat(1, 1)
	for _, alpha := range s.positive {
		numerator, denominator := 0, 0
		for j, a := range alpha {
			numerator += (lambda[j] + 1) * a * s.lengths[j] // (lambda + rho, alpha)
			denominator += a * s.lengths[j]                 // (rho, alpha)
		}
		d.Mul(d, big.NewRat(int64(numerator), int64(denominator)))
	}
	return d
	// endregion
}

// Character returns the character of L(lambda) as a table of all weights, from Freudenthal's formula and the orbits.
func Character(c algebras.Cartan, lambda []int) map[string]int {
	character := map[string]int{}
	m := Freudenthal(c, lambda)
	for _, x := range below(c, lambda) {
		for _, nu := range weights.Orbit(c, x.mu) {
			character[fmt.Sprint(nu)] = m[fmt.Sprint(x.mu)]
		}
	}
	return character
}
