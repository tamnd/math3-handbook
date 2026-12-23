// Package newton computes Newton polygons over Q_p and uses them to find the
// places of a number field Q[x]/(g) over a prime number p.
package newton

import "math/big"

// Side is a side of a Newton polygon. Its left end is (I, V), its slope is
// -H/E in lowest terms, and L is its length.
type Side struct{ I, V, L, H, E int }

// Valuation returns v_p(a) for a != 0.
func Valuation(a *big.Int, p int64) (v int) {
	q, r, bp := new(big.Int).Set(a), new(big.Int), big.NewInt(p)
	for {
		q.QuoRem(q, bp, r)
		if r.Sign() != 0 {
			return v
		}
		v++
	}
}

func gcd(a, b int) int {
	for b != 0 {
		a, b = b, a%b
	}
	return max(a, -a)
}

// region polygon

// Polygon returns the sides of the Newton polygon of g over Q_p, from left to
// right. The coefficient of x^i is g[i], and the first and the last are not 0.
func Polygon(g []*big.Int, p int64) []Side {
	type point struct{ i, v int }
	var hull []point
	for i, a := range g {
		if a.Sign() == 0 {
			continue
		}
		c := point{i, Valuation(a, p)}
		for len(hull) >= 2 {
			a, b := hull[len(hull)-2], hull[len(hull)-1]
			if (b.v-a.v)*(c.i-a.i) < (c.v-a.v)*(b.i-a.i) {
				break // b is below the segment from a to c
			}
			hull = hull[:len(hull)-1]
		}
		hull = append(hull, c)
	}
	var sides []Side
	for j := 1; j < len(hull); j++ {
		a, b := hull[j-1], hull[j]
		d := gcd(a.v-b.v, b.i-a.i)
		sides = append(sides, Side{a.i, a.v, b.i - a.i, (a.v - b.v) / d, (b.i - a.i) / d})
	}
	return sides
}

// endregion

// Residual returns the residual polynomial of a side modulo p.
func Residual(g []*big.Int, p int64, s Side) []int64 {
	r := make([]int64, s.L/s.E+1)
	bp := big.NewInt(p)
	for j := range r {
		// The coefficient is a / p^(V - jH) modulo p.
		w := new(big.Int).Exp(bp, big.NewInt(int64(s.V-j*s.H)), nil)
		q := new(big.Int).Quo(g[s.I+j*s.E], w)
		r[j] = new(big.Int).Mod(q, bp).Int64()
	}
	return r
}

// Shift returns g(x + c).
func Shift(g []*big.Int, c *big.Int) []*big.Int {
	h := make([]*big.Int, len(g))
	for i := range g {
		h[i] = new(big.Int).Set(g[i])
	}
	for i := range h {
		for j := len(h) - 2; j >= i; j-- {
			h[j].Add(h[j], new(big.Int).Mul(c, h[j+1]))
		}
	}
	return h
}

// Factor is a monic irreducible factor modulo p with its multiplicity.
type Factor struct {
	R []int64
	M int
}

// FactorMod factors r(y) modulo a small prime p by trial division. The leading
// coefficient must not be 0 modulo p.
func FactorMod(r []int64, p int64) (out []Factor) {
	r = append([]int64{}, r...)
	inv := new(big.Int).ModInverse(big.NewInt(r[len(r)-1]), big.NewInt(p)).Int64()
	for i := range r {
		r[i] = r[i] % p * inv % p
	}
	for d := 1; 2*d <= len(r)-1; d++ {
		count := int64(1)
		for i := 0; i < d; i++ {
			count *= p
		}
		for m := int64(0); m < count && 2*d <= len(r)-1; m++ {
			t := make([]int64, d+1)
			for i, n := 0, m; i < d; i, n = i+1, n/p {
				t[i] = n % p
			}
			t[d] = 1
			k := 0
			for q := divide(r, t, p); q != nil; q = divide(r, t, p) {
				r, k = q, k+1
			}
			if k > 0 {
				out = append(out, Factor{t, k})
			}
		}
	}
	if len(r) > 1 {
		out = append(out, Factor{r, 1})
	}
	return out
}

// divide returns r/t modulo p for a monic t, or nil if the division has a rest.
func divide(r, t []int64, p int64) []int64 {
	d := len(t) - 1
	if len(r)-1 < d {
		return nil
	}
	r = append([]int64{}, r...)
	q := make([]int64, len(r)-d)
	for i := len(q) - 1; i >= 0; i-- {
		q[i] = r[i+d]
		for j := 0; j <= d; j++ {
			r[i+j] = ((r[i+j]-q[i]*t[j])%p + p) % p
		}
	}
	for _, x := range r[:d] {
		if x != 0 {
			return nil
		}
	}
	return q
}

// Place is a place over p with the ramification index E and the residue degree F.
type Place struct{ E, F int }

// region places

// Places returns the places over p of Q[x]/(g) for a monic g without multiple
// roots. The second result is false if the method does not decide.
func Places(g []*big.Int, p int64) ([]Place, bool) {
	r := make([]int64, len(g))
	for i, a := range g {
		r[i] = new(big.Int).Mod(a, big.NewInt(p)).Int64()
	}
	var out []Place
	for _, u := range FactorMod(r, p) {
		if u.M == 1 { // Hensel's lemma: an unramified extension
			out = append(out, Place{1, len(u.R) - 1})
		} else if len(u.R) > 2 { // a multiple factor of degree 2 or more
			return nil, false
		} else if t, ok := near(g, p, big.NewInt((p-u.R[0])%p), 0); ok {
			out = append(out, t...)
		} else {
			return nil, false
		}
	}
	return out, true
}

// near returns the places that belong to the roots a with v(a - c) > n.
func near(g []*big.Int, p int64, c *big.Int, n int) (out []Place, ok bool) {
	g = Shift(g, c)
	if g[0].Sign() == 0 { // c is a root
		out, g = append(out, Place{1, 1}), g[1:]
	}
	for _, s := range Polygon(g, p) {
		if s.H <= n*s.E {
			break // the other roots are farther from c
		}
		for _, u := range FactorMod(Residual(g, p, s), p) {
			if u.M == 1 {
				out = append(out, Place{s.E, len(u.R) - 1})
			} else if s.E > 1 || len(u.R) > 2 {
				return nil, false
			} else { // a multiple root u of the residual polynomial
				w := new(big.Int).Exp(big.NewInt(p), big.NewInt(int64(s.H)), nil)
				w.Mul(w, big.NewInt(p-u.R[0]))
				t, ok := near(g, p, w, s.H)
				if !ok {
					return nil, false
				}
				out = append(out, t...)
			}
		}
	}
	return out, true
}

// endregion
