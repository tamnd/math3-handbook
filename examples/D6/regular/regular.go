// Package regular counts the regular graphs on labelled vertices with the
// Hall inner product, as in D6, Chapter 3.
package regular

import (
	"math/big"

	"github.com/tamnd/math3-handbook/examples/D6/symfun"
)

// G returns the parts G_0, ..., G_d of G = prod_{i<j} (1 + x_i x_j). It uses
// G = exp Phi with Phi = sum over m of (-1)^{m-1} (p_m^2 - p_{2m}) / (2m), in the
// form n G_n = sum over j of j Phi_j G_{n-j}.
func G(d int) []symfun.Func {
	phi := make([]symfun.Func, d+1)
	for m := 1; 2*m <= d; m++ {
		s := big.NewRat(1, int64(2*m))
		if m%2 == 0 {
			s.Neg(s)
		}
		phi[2*m] = symfun.P(m).Mul(symfun.P(m)).Sub(symfun.P(2 * m)).Scale(s)
	}
	g := make([]symfun.Func, d+1)
	g[0] = symfun.Const(big.NewRat(1, 1))
	for n := 1; n <= d; n++ {
		var s symfun.Func
		for j := 1; j <= n; j++ {
			s = s.Add(phi[j].Mul(g[n-j]).Scale(big.NewRat(int64(j), 1)))
		}
		g[n] = s.Scale(big.NewRat(1, int64(n)))
	}
	return g
}

// Count returns the number of graphs on the vertices 1, ..., n in which
// each vertex has the degree k, as the inner product of G_{nk} and h_k^n.
func Count(n, k int) *big.Rat {
	// region count
	g := G(n * k)[n*k]
	hk := symfun.Const(big.NewRat(1, 1))
	for i := 0; i < n; i++ {
		hk = hk.Mul(symfun.H(k))
	}
	return symfun.Inner(g, hk)
	// endregion
}

// Direct returns the same number by a count over the edges: it is the
// coefficient of x_1^k ... x_n^k in the product of the 1 + x_i x_j.
func Direct(n, k int) *big.Int {
	state := map[string]*big.Int{string(make([]byte, n)): big.NewInt(1)}
	for i := 0; i < n; i++ {
		for j := i + 1; j < n; j++ {
			next := map[string]*big.Int{}
			for s, c := range state {
				addTo(next, s, c)
				b := []byte(s)
				if int(b[i]) < k && int(b[j]) < k {
					b[i]++
					b[j]++
					addTo(next, string(b), c)
				}
			}
			state = next
		}
	}
	full := make([]byte, n)
	for i := range full {
		full[i] = byte(k)
	}
	if c, ok := state[string(full)]; ok {
		return c
	}
	return new(big.Int)
}

func addTo(m map[string]*big.Int, s string, c *big.Int) {
	if old, ok := m[s]; ok {
		m[s] = new(big.Int).Add(old, c)
	} else {
		m[s] = new(big.Int).Set(c)
	}
}
