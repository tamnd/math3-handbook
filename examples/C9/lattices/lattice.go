// Package lattices holds the programs of C9 Chapter 10: the Gram-Schmidt
// vectors of a lattice basis, the LLL algorithm in exact rational arithmetic
// (alg:latw-lll), Babai's nearest plane algorithm (alg:latw-babai), Regev's
// scheme (alg:latw-regev), the Gaussian sums on Z, and the lattice attack on
// ECDSA nonces with a few known bits (alg:latw-nonce-attack). All sizes are
// toys, chosen so that a reader can check each step. Nothing here is fit to
// protect real data.
package lattices

import "math/big"

// rat turns an integer into a rational number.
func rat(x int64) *big.Rat { return new(big.Rat).SetInt64(x) }

// ratVec turns an integer vector into a rational vector.
func ratVec(v []int64) []*big.Rat {
	out := make([]*big.Rat, len(v))
	for i, x := range v {
		out[i] = rat(x)
	}
	return out
}

// dot returns the inner product of two rational vectors.
func dot(u, v []*big.Rat) *big.Rat {
	sum := new(big.Rat)
	for i := range u {
		sum.Add(sum, new(big.Rat).Mul(u[i], v[i]))
	}
	return sum
}

// round returns the integer nearest to r, and r + 1/2 rounded down at a tie.
func round(r *big.Rat) int64 {
	x := new(big.Rat).Add(r, big.NewRat(1, 2))
	// For a positive divisor, Div rounds down.
	return new(big.Int).Div(x.Num(), x.Denom()).Int64()
}

// clone copies a basis, so that the functions do not change their input.
func clone(b [][]int64) [][]int64 {
	out := make([][]int64, len(b))
	for i := range b {
		out[i] = append([]int64(nil), b[i]...)
	}
	return out
}

// GramSchmidt returns the Gram-Schmidt vectors star[i] of the rows of b,
// without normalization, the coefficients mu[i][j] for j < i, and the
// squared lengths bb[i] of the vectors star[i].
func GramSchmidt(b [][]int64) (star, mu [][]*big.Rat, bb []*big.Rat) {
	n := len(b)
	star = make([][]*big.Rat, n)
	mu = make([][]*big.Rat, n)
	bb = make([]*big.Rat, n)
	for i := 0; i < n; i++ {
		bi := ratVec(b[i])
		star[i] = ratVec(b[i])
		mu[i] = make([]*big.Rat, i)
		for j := 0; j < i; j++ {
			mu[i][j] = new(big.Rat).Quo(dot(bi, star[j]), bb[j])
			for l := range star[i] {
				star[i][l].Sub(star[i][l], new(big.Rat).Mul(mu[i][j], star[j][l]))
			}
		}
		bb[i] = dot(star[i], star[i])
	}
	return star, mu, bb
}

// region lll
// LLL reduces the basis b, whose rows are linearly independent vectors of
// integers, with the parameter delta, which the text takes to be 3/4. It
// returns the reduced basis and the number of swaps.
func LLL(b [][]int64, delta *big.Rat) ([][]int64, int) {
	b = clone(b)
	n := len(b)
	_, mu, bb := GramSchmidt(b)
	half := big.NewRat(1, 2)
	swaps := 0
	for k := 1; k < n; {
		// Size reduction: make |mu[k][j]| <= 1/2 for j = k-1, ..., 0.
		for j := k - 1; j >= 0; j-- {
			if new(big.Rat).Abs(mu[k][j]).Cmp(half) <= 0 {
				continue
			}
			c := round(mu[k][j])
			for l := range b[k] {
				b[k][l] -= c * b[j][l]
			}
			mu[k][j].Sub(mu[k][j], rat(c))
			for l := 0; l < j; l++ {
				mu[k][l].Sub(mu[k][l], new(big.Rat).Mul(rat(c), mu[j][l]))
			}
		}
		// The Lovasz condition: bb[k] >= (delta - mu[k][k-1]^2) bb[k-1].
		bound := new(big.Rat).Mul(mu[k][k-1], mu[k][k-1])
		bound.Sub(delta, bound)
		bound.Mul(bound, bb[k-1])
		if bb[k].Cmp(bound) >= 0 {
			k++
			continue
		}
		b[k], b[k-1] = b[k-1], b[k]
		swaps++
		_, mu, bb = GramSchmidt(b)
		k = max(k-1, 1)
	}
	return b, swaps
}

// endregion

// region babai
// NearestPlane runs Babai's nearest plane algorithm on the basis b and the
// target t. It returns the coefficients c and the lattice point
// w = c[0] b[0] + ... + c[n-1] b[n-1].
func NearestPlane(b [][]int64, t []*big.Rat) ([]int64, []*big.Rat) {
	star, _, bb := GramSchmidt(b)
	u := make([]*big.Rat, len(t))
	for l := range t {
		u[l] = new(big.Rat).Set(t[l])
	}
	c := make([]int64, len(b))
	for i := len(b) - 1; i >= 0; i-- {
		c[i] = round(new(big.Rat).Quo(dot(u, star[i]), bb[i]))
		for l := range u {
			u[l].Sub(u[l], rat(c[i]*b[i][l]))
		}
	}
	w := make([]*big.Rat, len(t))
	for l := range t {
		w[l] = new(big.Rat).Sub(t[l], u[l])
	}
	return c, w
}

// endregion
