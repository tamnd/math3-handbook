// Package localize computes in rings of fractions of Z/n: the fractions a/s with s in a multiplicative set, the
// localizations of Z/n at its primes, and the fibres of Z -> Z[√d] over a prime p.
package localize

import "github.com/tamnd/math3-handbook/examples/A7/rings"

// This file serves A7, Chapter 2, "Localization".

// Frac is the fraction Num/Den of S^{-1}(Z/n), with Num and Den read modulo n.
type Frac struct{ Num, Den int }

// Ring is S^{-1}(Z/n) for a multiplicative set S of Z/n.
type Ring struct {
	N      int
	S      []bool // S[a] says that a lies in S
	Killed []bool // Killed[a] says that s a = 0 for some s in S, so that a/1 = 0
}

func mod(a, n int) int { return (a%n + n) % n }

// New returns S^{-1}(Z/n), where S is the smallest multiplicative set of Z/n that contains gens.
func New(n int, gens ...int) *Ring {
	// region fraction
	r := &Ring{N: n, S: make([]bool, n), Killed: make([]bool, n)}
	r.S[mod(1, n)] = true
	for grew := true; grew; { // close S under products with the generators
		grew = false
		for s := 0; s < n; s++ {
			for _, g := range gens {
				if t := mod(s*g, n); r.S[s] && !r.S[t] {
					r.S[t], grew = true, true
				}
			}
		}
	}
	for a := 0; a < n; a++ {
		for s := 0; s < n; s++ {
			if r.S[s] && mod(s*a, n) == 0 {
				r.Killed[a] = true // a lies in the kernel of Z/n -> S^{-1}(Z/n)
			}
		}
	}
	// endregion
	return r
}

// Equal decides x = y: a/s = b/t exactly when u(at - bs) = 0 for some u in S, that is, when at - bs is killed.
func (r *Ring) Equal(x, y Frac) bool {
	return r.Killed[mod(x.Num*y.Den-y.Num*x.Den, r.N)]
}

// Add returns a/s + b/t = (at + bs)/st.
func (r *Ring) Add(x, y Frac) Frac {
	return Frac{mod(x.Num*y.Den+y.Num*x.Den, r.N), mod(x.Den*y.Den, r.N)}
}

// Mul returns (a/s)(b/t) = ab/st.
func (r *Ring) Mul(x, y Frac) Frac {
	return Frac{mod(x.Num*y.Num, r.N), mod(x.Den*y.Den, r.N)}
}

// Elements returns one fraction from each class of S^{-1}(Z/n).
func (r *Ring) Elements() []Frac {
	var out []Frac
	for a := 0; a < r.N; a++ {
		for s := 0; s < r.N; s++ {
			if !r.S[s] {
				continue
			}
			x, seen := Frac{a, s}, false
			for _, y := range out {
				if r.Equal(x, y) {
					seen = true
					break
				}
			}
			if !seen {
				out = append(out, x)
			}
		}
	}
	return out
}

// AtPrime returns (Z/n)_(p), the ring of fractions with S the classes prime to p, for a prime p that divides n.
func AtPrime(n, p int) *Ring {
	var gens []int
	for s := 1; s < n; s++ {
		if s%p != 0 {
			gens = append(gens, s)
		}
	}
	return New(n, gens...)
}

// Local is the localization of Z/n at a prime p, which is Z/q for the power q = p^e of p in n.
type Local struct{ P, E, Q int }

// Locals returns the localizations of Z/n at its primes, in the order of the primes.
func Locals(n int) []Local {
	// region zn-local
	var out []Local
	for _, p := range rings.PrimeFactors(n) {
		e, q := 0, 1
		for m := n; m%p == 0; m /= p {
			e, q = e+1, q*p // q = p^e is the largest power of p that divides n
		}
		out = append(out, Local{p, e, q}) // the other factors of n are units at p, so (Z/n)_(p) = Z/q
	}
	return out
	// endregion
}

// Image returns the image of a in the localizations of Z/n, the residues a mod p^e.
func Image(n, a int) []int {
	var out []int
	for _, l := range Locals(n) {
		out = append(out, mod(a, l.Q))
	}
	return out
}

// Fibre is the fibre of Spec Z[√d] -> Spec Z over a prime p, the spectrum of F_p[x]/(x^2 - d).
type Fibre struct {
	Kind      string // "split" for two points, "inert" for one point with residue field F_{p^2}, "ramified" for one point with a nilpotent
	Roots     []int  // the roots of x^2 - d modulo p; the points are the primes (p, √d - r)
	Nilpotent bool   // the fibre ring has a nonzero nilpotent
}

// QuadraticFibre returns the fibre of Z -> Z[√d] over the prime p, for d not a square.
func QuadraticFibre(d, p int) Fibre {
	// region fibre-quadratic
	pts := rings.Fibre(0, -d, p) // the roots of x^2 - d in F_p, or one point -1 when there is none
	switch {
	case pts[0].Root < 0:
		return Fibre{Kind: "inert"} // x^2 - d is irreducible, the fibre ring is the field F_{p^2}
	case pts[0].Double:
		return Fibre{Kind: "ramified", Roots: []int{pts[0].Root}, Nilpotent: true} // (x - r)^2 gives x - r nilpotent
	default:
		return Fibre{Kind: "split", Roots: []int{pts[0].Root, pts[1].Root}} // F_p x F_p by the Chinese remainder theorem
	}
	// endregion
}

// Generators returns the least number of generators of M_(p), for the cokernel M of the integer matrix a, with
// one row for each generator of M and one column for each relation. By Nakayama's lemma it is dim M/pM, the number
// of rows less the rank of a modulo p.
func Generators(a [][]int, p int) int {
	m := make([][]int, len(a))
	for i := range a {
		m[i] = make([]int, len(a[i]))
		for j := range a[i] {
			m[i][j] = mod(a[i][j], p)
		}
	}
	rank := 0
	for c := 0; len(m) > 0 && c < len(m[0]) && rank < len(m); c++ {
		piv := -1
		for i := rank; i < len(m); i++ {
			if m[i][c] != 0 {
				piv = i
				break
			}
		}
		if piv < 0 {
			continue
		}
		m[rank], m[piv] = m[piv], m[rank]
		inv := 1
		for inv*m[rank][c]%p != 1 {
			inv++ // p is prime, so the inverse exists
		}
		for i := range m {
			if i != rank && m[i][c] != 0 {
				f := m[i][c] * inv % p
				for j := range m[i] {
					m[i][j] = mod(m[i][j]-f*m[rank][j], p)
				}
			}
		}
		rank++
	}
	return len(a) - rank
}
